"""
UC1 Order Controller for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Orchestrates Use Case 1 (Place an Order):
- Radial Haversine hub eligibility & alternative quiet hub suggestions (FR-02, FR-03, DR-03)
- Exact Decimal quotation with Quiet-Kitchen 5% incentive & ceil km rounding (FR-04, DR-06, NFR-05)
- Single-voucher validation and application (FR-05)
- Local vs. Tourist payment channel restrictions (DR-02)
- Two-phase DR-01 ONLINE payment persistence (`PendingPayment` -> gateway -> `PendingKitchen`/`PendingPayment`)
- 10-minute online payment retry & timeout cancellation (`PendingPayment` -> `Cancelled`)
"""

from __future__ import annotations

import time
from datetime import datetime
from typing import Optional

from src.dao.db import DatabaseManager, default_db
from src.dao.order_dao import OrderDAO
from src.dao.payment_dao import PaymentDAO
from src.dao.voucher_dao import VoucherDAO
from src.domain.entities import (
    Hub,
    Order,
    OrderLine,
    PaymentTransaction,
)
from src.domain.enums import (
    CustomerTypeEnum,
    OrderStatusEnum,
    PaymentChannelEnum,
    PaymentMethodEnum,
    PaymentStatusEnum,
)
from src.domain.exceptions import BusinessRuleError, NotFoundError
from src.dto.schemas import (
    HubDTO,
    MenuItemDTO,
    OrderConfirmationDTO,
    QuoteDTO,
    QuotedLineDTO,
    QuoteRequestDTO,
    RetryPaymentRequestDTO,
    SubmitOrderRequestDTO,
)


class OrderController:
    """Application controller for UC1 — Place an Order."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db
        self.order_dao = OrderDAO(db)
        self.voucher_dao = VoucherDAO(db)
        self.payment_dao = PaymentDAO(db)

    # ------------------------------------------------------------------
    # Mapping helpers
    # ------------------------------------------------------------------
    @staticmethod
    def _hub_to_dto(hub: Hub, distance_km: Optional[float] = None) -> HubDTO:
        return HubDTO(
            hub_id=hub.hub_id,
            hub_name=hub.hub_name,
            district=hub.district,
            address=hub.address,
            latitude=hub.latitude,
            longitude=hub.longitude,
            max_radius_km=hub.max_radius_km,
            operating_status=hub.operating_status,
            is_archived=hub.is_archived,
            max_concurrent_orders=hub.capacity.max_concurrent_orders,
            busy_threshold=hub.capacity.busy_threshold,
            active_orders_count=hub.capacity.active_orders_count,
            quiet_incentive_rate=hub.capacity.quiet_incentive_rate,
            is_quiet_kitchen=hub.capacity.is_quiet_kitchen(),
            utilization_pct=round(hub.get_utilization_ratio() * 100.0, 2),
            distance_km=distance_km,
        )

    @staticmethod
    def _order_to_quote_dto(
        order: Order,
        hub: Hub,
        eligible: bool,
        error_code: Optional[str] = None,
        error_reason: Optional[str] = None,
        alternative_quiet_hubs: Optional[list[HubDTO]] = None,
        response_time_ms: Optional[float] = None,
    ) -> QuoteDTO:
        lines = [
            QuotedLineDTO(
                menu_item_id=line.menu_item_id,
                item_name=line.item_name,
                quantity=line.quantity,
                unit_price=line.unit_price,
                line_total=line.line_total,
                item_notes=line.item_notes,
            )
            for line in order.order_lines
        ]
        return QuoteDTO(
            eligible=eligible,
            order_id=order.order_id if order.order_id > 0 else None,
            hub_id=hub.hub_id,
            hub_name=hub.hub_name,
            distance_km=order.distance_km,
            max_radius_km=hub.max_radius_km,
            is_quiet_kitchen=hub.capacity.is_quiet_kitchen(),
            quiet_incentive_rate=hub.capacity.quiet_incentive_rate,
            subtotal_amount=order.subtotal_amount,
            delivery_fee=order.delivery_fee,
            quiet_discount=order.quiet_discount,
            voucher_code=order.voucher_code,
            voucher_discount=order.voucher_discount,
            discount_amount=order.discount_amount,
            final_total=order.final_total,
            lines=lines,
            error_code=error_code,
            error_reason=error_reason,
            alternative_quiet_hubs=alternative_quiet_hubs or [],
            response_time_ms=response_time_ms,
        )

    @staticmethod
    def _build_confirmation_dto(
        order: Order,
        hub_name: str,
        tx: Optional[PaymentTransaction],
        message: str,
    ) -> OrderConfirmationDTO:
        return OrderConfirmationDTO(
            order_id=order.order_id,
            hub_id=order.hub_id,
            hub_name=hub_name,
            order_status=order.order_status,
            payment_method=order.payment_method,
            payment_channel=order.payment_channel,
            payment_status=order.payment_status,
            is_address_locked=order.is_address_locked,
            collect_cash_on_delivery=(order.payment_method == PaymentMethodEnum.COD),
            final_total=order.final_total,
            transaction_id=tx.transaction_id if tx else None,
            gateway_ref=tx.gateway_ref if tx else None,
            retry_deadline=tx.retry_deadline if tx else None,
            message=message,
        )

    @staticmethod
    def _eligibility_error_reason(
        error_code: str, hub: Hub, distance_km: float
    ) -> str:
        reasons = {
            "HUB_ARCHIVED": f"{hub.hub_name} has been archived and cannot accept orders.",
            "HUB_INACTIVE": f"{hub.hub_name} is currently inactive/suspended.",
            "OUT_OF_RADIUS": (
                f"Delivery distance ({distance_km:.2f} km) exceeds "
                f"{hub.hub_name} service radius ({hub.max_radius_km:.1f} km)."
            ),
            "HUB_OVERLOADED": (
                f"{hub.hub_name} is currently Busy "
                f"({hub.capacity.active_orders_count}/{hub.capacity.max_concurrent_orders} active orders; "
                f"threshold {hub.capacity.busy_threshold})."
            ),
        }
        return reasons.get(error_code, f"Hub {hub.hub_name} is ineligible ({error_code}).")

    @staticmethod
    def _voucher_error_reason(error_code: str, voucher_code: str, min_val: Optional[str] = None) -> str:
        reasons = {
            "MAX_ONE_VOUCHER_ALLOWED": "Maximum of one promotional voucher is allowed per order (FR-05).",
            "VOUCHER_ARCHIVED": f"Voucher '{voucher_code}' has been archived and is no longer valid.",
            "VOUCHER_EXPIRED": f"Voucher '{voucher_code}' has expired.",
            "BELOW_MIN_ORDER_VALUE": (
                f"Order subtotal is below the minimum order value"
                + (f" ({min_val} VND)" if min_val else "")
                + f" required for voucher '{voucher_code}'."
            ),
        }
        return reasons.get(error_code, f"Voucher '{voucher_code}' cannot be applied ({error_code}).")

    # ------------------------------------------------------------------
    # Reference catalogue helpers
    # ------------------------------------------------------------------
    def get_hub_menu(self, hub_id: int) -> list[MenuItemDTO]:
        return self.order_dao.get_hub_menu(hub_id)

    def list_vouchers(self) -> list[dict]:
        return self.voucher_dao.list_all_vouchers()

    # ------------------------------------------------------------------
    # UC1 Step 1: Request Quotation
    # ------------------------------------------------------------------
    def request_quotation(self, req: QuoteRequestDTO) -> QuoteDTO:
        """Validate hub eligibility & stock, compute exact quotation, and persist Quoted draft."""
        t0 = time.perf_counter()

        hub = self.order_dao.find_hub_by_id(req.hub_id)
        if hub is None:
            elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            return QuoteDTO(
                eligible=False,
                order_id=None,
                hub_id=req.hub_id,
                hub_name="Unknown Hub",
                distance_km=0.0,
                max_radius_km=0.0,
                error_code="HUB_NOT_FOUND",
                error_reason=f"Hub #{req.hub_id} was not found.",
                response_time_ms=elapsed_ms,
            )

        eligible, distance_km, err_code = hub.check_eligibility(
            req.delivery_lat, req.delivery_lng
        )
        if not eligible:
            alt_pairs = self.order_dao.find_alternative_quiet_hubs(
                req.delivery_lat, req.delivery_lng, exclude_hub_id=hub.hub_id
            )
            alt_dtos = [self._hub_to_dto(alt_hub, dist) for alt_hub, dist in alt_pairs]
            elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            return QuoteDTO(
                eligible=False,
                order_id=None,
                hub_id=hub.hub_id,
                hub_name=hub.hub_name,
                distance_km=distance_km,
                max_radius_km=hub.max_radius_km,
                is_quiet_kitchen=hub.capacity.is_quiet_kitchen(),
                quiet_incentive_rate=hub.capacity.quiet_incentive_rate,
                error_code=err_code,
                error_reason=self._eligibility_error_reason(
                    err_code or "HUB_INELIGIBLE", hub, distance_km
                ),
                alternative_quiet_hubs=alt_dtos,
                response_time_ms=elapsed_ms,
            )

        # Verify item existence & per-hub availability
        requested_ids = [item.menu_item_id for item in req.items]
        menu_map = self.order_dao.get_menu_items_for_hub(hub.hub_id, requested_ids)
        unavailable_labels: list[str] = []
        for req_item in req.items:
            menu_item = menu_map.get(req_item.menu_item_id)
            if menu_item is None:
                unavailable_labels.append(f"Item #{req_item.menu_item_id} (not found)")
            elif not menu_item.is_available:
                label = (
                    menu_item.item_name_en
                    if req.customer_type == CustomerTypeEnum.TOURIST
                    else menu_item.item_name_vi
                )
                unavailable_labels.append(f"{label} (#{menu_item.menu_item_id})")

        if unavailable_labels:
            elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            return QuoteDTO(
                eligible=False,
                order_id=None,
                hub_id=hub.hub_id,
                hub_name=hub.hub_name,
                distance_km=distance_km,
                max_radius_km=hub.max_radius_km,
                is_quiet_kitchen=hub.capacity.is_quiet_kitchen(),
                quiet_incentive_rate=hub.capacity.quiet_incentive_rate,
                error_code="ITEM_UNAVAILABLE_AT_HUB",
                error_reason=(
                    f"Unavailable item(s) at {hub.hub_name}: "
                    + ", ".join(unavailable_labels)
                ),
                response_time_ms=elapsed_ms,
            )

        # Construct Order aggregate and compute exact Decimal quotation
        order = Order(
            customer_id=req.customer_id,
            customer_type=req.customer_type,
            customer_name=req.customer_name.strip(),
            customer_phone=req.customer_phone,
            customer_passport=req.customer_passport,
            hotel_name=req.hotel_name,
            room_number=req.room_number,
            hub_id=hub.hub_id,
            delivery_address=req.delivery_address.strip(),
            delivery_district=req.delivery_district.strip(),
            delivery_lat=req.delivery_lat,
            delivery_lng=req.delivery_lng,
            payment_method=PaymentMethodEnum.COD,
            payment_channel=PaymentChannelEnum.CASH,
            payment_status=PaymentStatusEnum.PENDING,
            order_status=OrderStatusEnum.QUOTED,
        )
        for req_item in req.items:
            menu_item = menu_map[req_item.menu_item_id]
            display_name = (
                menu_item.item_name_en
                if req.customer_type == CustomerTypeEnum.TOURIST
                else menu_item.item_name_vi
            )
            order.add_order_line(
                OrderLine(
                    menu_item_id=menu_item.menu_item_id,
                    item_name=display_name,
                    quantity=req_item.quantity,
                    unit_price=menu_item.unit_price,
                    item_notes=req_item.item_notes,
                )
            )

        order.calculate_quotation(
            distance_km=distance_km,
            is_quiet_kitchen=hub.capacity.is_quiet_kitchen(),
            incentive_rate=hub.capacity.quiet_incentive_rate,
        )

        # Persist Quoted draft atomically so order_id is available for apply_voucher & submit_order
        with self.db.transaction() as conn:
            order_id = self.order_dao.insert_order(order, conn=conn)
            self.order_dao.insert_order_lines(order_id, order.order_lines, conn=conn)

        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        return self._order_to_quote_dto(
            order=order,
            hub=hub,
            eligible=True,
            response_time_ms=elapsed_ms,
        )

    # ------------------------------------------------------------------
    # UC1 Step 2: Apply Promotional Voucher (Optional, max 1)
    # ------------------------------------------------------------------
    def apply_voucher(self, order_id: int, voucher_code: str) -> QuoteDTO:
        """Validate and apply at most one promotional voucher to a Quoted order."""
        t0 = time.perf_counter()

        order = self.order_dao.find_order_by_id(order_id)
        if order is None:
            raise LookupError(f"ORDER_NOT_FOUND: Order #{order_id} was not found.")

        hub = self.order_dao.find_hub_by_id(order.hub_id)
        if hub is None:
            raise LookupError(f"HUB_NOT_FOUND: Hub #{order.hub_id} was not found.")

        if order.order_status != OrderStatusEnum.QUOTED:
            raise ValueError(
                f"INVALID_ORDER_STATE: Order #{order_id} is in state "
                f"'{order.order_status.value}'; voucher can only be applied in 'Quoted' state."
            )

        normalized_code = voucher_code.strip().upper()
        voucher = self.voucher_dao.find_by_code(normalized_code)
        if voucher is None:
            elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            return self._order_to_quote_dto(
                order=order,
                hub=hub,
                eligible=False,
                error_code="VOUCHER_NOT_FOUND",
                error_reason=f"Voucher code '{normalized_code}' was not found.",
                response_time_ms=elapsed_ms,
            )

        applied, error_code = order.apply_discount(voucher)
        if not applied:
            elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            return self._order_to_quote_dto(
                order=order,
                hub=hub,
                eligible=False,
                error_code=error_code,
                error_reason=self._voucher_error_reason(
                    error_code or "VOUCHER_INVALID",
                    voucher.voucher_code,
                    min_val=f"{voucher.min_order_value:,.2f}",
                ),
                response_time_ms=elapsed_ms,
            )

        self.order_dao.update_order_voucher(order)
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        return self._order_to_quote_dto(
            order=order,
            hub=hub,
            eligible=True,
            response_time_ms=elapsed_ms,
        )

    # ------------------------------------------------------------------
    # UC1 Step 3: Submit Order (COD or DR-01 Two-Phase ONLINE Payment)
    # ------------------------------------------------------------------
    def submit_order(
        self, order_id: int, req: SubmitOrderRequestDTO
    ) -> OrderConfirmationDTO:
        """
        Lock delivery address, re-verify live Hub eligibility atomically (TOCTOU guard),
        validate Local/Tourist payment channel, and submit order.
        For ONLINE payments (DR-01), persists `PendingPayment` + `PaymentTransaction`
        BEFORE invoking gateway authorization so declined orders remain retryable.
        """
        with self.db.transaction() as conn:
            order = self.order_dao.find_order_by_id(order_id, conn=conn)
            if order is None:
                raise NotFoundError(
                    code="ORDER_NOT_FOUND",
                    message=f"Order #{order_id} was not found.",
                )

            if order.order_status != OrderStatusEnum.QUOTED:
                raise BusinessRuleError(
                    code="INVALID_ORDER_STATE",
                    message=(
                        f"Order #{order_id} is in state "
                        f"'{order.order_status.value}', expected 'Quoted'."
                    ),
                )

            hub = self.order_dao.find_hub_by_id(order.hub_id, conn=conn)
            if hub is None:
                raise NotFoundError(
                    code="HUB_NOT_FOUND",
                    message=f"Hub #{order.hub_id} was not found.",
                )

            eligible, distance_km, err_code = hub.check_eligibility(
                order.delivery_lat, order.delivery_lng
            )
            if not eligible:
                raise BusinessRuleError(
                    code="HUB_NO_LONGER_ELIGIBLE",
                    message=self._eligibility_error_reason(
                        err_code or "HUB_INELIGIBLE", hub, distance_km
                    ),
                )

            if not order.validate_payment_channel(req.payment_method, req.payment_channel):
                raise BusinessRuleError(
                    code="INVALID_PAYMENT_CHANNEL_FOR_CUSTOMER_TYPE",
                    message=(
                        f"Payment channel '{req.payment_channel.value}' ({req.payment_method.value}) "
                        f"is not permitted for customer type '{order.customer_type.value}'."
                    ),
                )

            order.lock_delivery_address()
            order.payment_method = req.payment_method
            order.payment_channel = req.payment_channel

            if req.payment_method == PaymentMethodEnum.COD:
                order.change_status(OrderStatusEnum.PENDING_KITCHEN)
                order.payment_status = PaymentStatusEnum.PENDING
                tx = PaymentTransaction(
                    order_id=order.order_id,
                    payment_method=PaymentMethodEnum.COD,
                    payment_channel=PaymentChannelEnum.CASH,
                    amount=order.final_total,
                    payment_status=PaymentStatusEnum.PENDING,
                )
                self.order_dao.update_order_submission(order, conn=conn)
                self.payment_dao.insert_transaction(tx, conn=conn)

                return self._build_confirmation_dto(
                    order=order,
                    hub_name=hub.hub_name,
                    tx=tx,
                    message="Order submitted with Cash on Delivery and routed to Kitchen Queue.",
                )

            # ONLINE Payment — DR-01 Phase 1: Persist PendingPayment BEFORE gateway call
            order.change_status(OrderStatusEnum.PENDING_PAYMENT)
            order.payment_status = PaymentStatusEnum.PENDING
            tx = PaymentTransaction(
                order_id=order.order_id,
                payment_method=PaymentMethodEnum.ONLINE,
                payment_channel=req.payment_channel,
                amount=order.final_total,
                payment_status=PaymentStatusEnum.PENDING,
            )
            self.order_dao.update_order_submission(order, conn=conn)
            self.payment_dao.insert_transaction(tx, conn=conn)

        # DR-01 Phase 2: Simulate Payment Gateway authorization
        approved = req.simulate_gateway_result == "APPROVED"
        gateway_ref = (
            f"GW-{req.payment_channel.value}-{order.order_id}"
            if approved
            else f"GW-DECLINED-{order.order_id}"
        )
        order.confirm_online_payment(approved)
        if approved:
            tx.mark_confirmed(gateway_ref)
            msg = "Online payment authorized. Order routed to Kitchen Queue."
        else:
            tx.mark_failed(gateway_ref)
            msg = (
                "Online payment declined by gateway. Order held in PendingPayment "
                "for 10-minute retry."
            )

        with self.db.transaction() as conn:
            self.order_dao.update_order_status(
                order.order_id,
                order.order_status.value,
                order.payment_status.value,
                conn=conn,
            )
            self.payment_dao.update_transaction(tx, conn=conn)

        return self._build_confirmation_dto(
            order=order,
            hub_name=hub.hub_name,
            tx=tx,
            message=msg,
        )

    # ------------------------------------------------------------------
    # UC1 Step 4: Retry Online Payment (10-minute window / Timeout Cancel)
    # ------------------------------------------------------------------
    def retry_online_payment(
        self, order_id: int, req: RetryPaymentRequestDTO
    ) -> OrderConfirmationDTO:
        """Retry an ONLINE payment held in PendingPayment, or cancel on expiry."""
        order = self.order_dao.find_order_by_id(order_id)
        if order is None:
            raise LookupError(f"ORDER_NOT_FOUND: Order #{order_id} was not found.")

        if order.order_status != OrderStatusEnum.PENDING_PAYMENT:
            raise ValueError(
                f"INVALID_ORDER_STATE: Order #{order_id} is in state "
                f"'{order.order_status.value}', expected 'PendingPayment'."
            )

        hub = self.order_dao.find_hub_by_id(order.hub_id)
        if hub is None:
            raise LookupError(f"HUB_NOT_FOUND: Hub #{order.hub_id} was not found.")

        if req.payment_channel is not None:
            if not order.validate_payment_channel(
                PaymentMethodEnum.ONLINE, req.payment_channel
            ):
                raise ValueError("INVALID_PAYMENT_CHANNEL_FOR_CUSTOMER_TYPE")
            order.payment_channel = req.payment_channel

        tx = self.payment_dao.find_latest_by_order_id(order_id)
        is_new_tx = tx is None
        if tx is None:
            tx = PaymentTransaction(
                order_id=order.order_id,
                payment_method=PaymentMethodEnum.ONLINE,
                payment_channel=order.payment_channel,
                amount=order.final_total,
                payment_status=PaymentStatusEnum.PENDING,
            )
        else:
            tx.payment_channel = order.payment_channel

        is_expired = req.simulate_gateway_result == "EXPIRED" or (
            tx.retry_deadline is not None and datetime.now() > tx.retry_deadline
        )

        if is_expired:
            order.change_status(OrderStatusEnum.CANCELLED)
            order.payment_status = PaymentStatusEnum.FAILED
            tx.payment_status = PaymentStatusEnum.FAILED
            tx.gateway_ref = f"GW-EXPIRED-{order.order_id}"
            tx.updated_at = datetime.now()
            msg = "Payment retry window expired. Order has been cancelled."
        elif req.simulate_gateway_result == "APPROVED":
            gateway_ref = f"GW-{order.payment_channel.value}-{order.order_id}-RETRY"
            order.confirm_online_payment(True)
            tx.mark_confirmed(gateway_ref)
            msg = "Retry payment authorized. Order routed to Kitchen Queue."
        else:
            gateway_ref = f"GW-DECLINED-{order.order_id}-RETRY"
            order.confirm_online_payment(False)
            tx.mark_failed(gateway_ref)
            msg = (
                "Retry payment declined by gateway. Order remains in PendingPayment "
                "for 10-minute retry."
            )

        with self.db.transaction() as conn:
            self.order_dao.update_order_submission(order, conn=conn)
            if is_new_tx:
                self.payment_dao.insert_transaction(tx, conn=conn)
            else:
                self.payment_dao.update_transaction(tx, conn=conn)

        return self._build_confirmation_dto(
            order=order,
            hub_name=hub.hub_name,
            tx=tx,
            message=msg,
        )

    # ------------------------------------------------------------------
    # UC1 Helper: List PendingPayment Orders
    # ------------------------------------------------------------------
    def get_pending_payment_orders(self) -> list[OrderConfirmationDTO]:
        """List all orders currently held in PendingPayment for the retry UI."""
        rows = self.order_dao.find_pending_payment_orders()
        return [
            self._build_confirmation_dto(
                order=order,
                hub_name=hub_name,
                tx=tx,
                message="Order awaiting online payment retry.",
            )
            for order, tx, hub_name in rows
        ]
