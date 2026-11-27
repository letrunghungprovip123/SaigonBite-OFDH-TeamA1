"""
Application Controller for UC3 — Confirm or Reject an Incoming Order.
SaigonBite OFDH (Team A1) — Author: Le Trung Hung (522H0032)

Enforces:
- NFR-03: Strict atomic transaction for order confirmation + hub active load update.
- NFR-04: Backend-layer PII masking (zero raw phone, passport, full name, or street address).
- FR-10, FR-11, FR-12 & Assumption A-06 (5-min SLA alert badge without auto-rejection).
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from src.dao.db import DatabaseManager, default_db
from src.dao.kitchen_dao import KitchenDAO
from src.domain.entities import (
    Order,
    mask_address,
    mask_passport,
    mask_phone,
)
from src.domain.enums import (
    ARCHIVABLE_ORDER_STATUSES,
    OrderStatusEnum,
    PaymentMethodEnum,
    PaymentStatusEnum,
)
from src.dto.schemas import (
    KitchenOrderDTO,
    KitchenOrderDetailDTO,
    OrderDecisionDTO,
)


def _mask_customer_name(name: str) -> str:
    """Mask customer name for Kitchen privacy (NFR-04), e.g., 'Nguyen Minh Anh' -> 'N*** A***'."""
    cleaned = (name or "").strip()
    if not cleaned:
        return "***"
    parts = cleaned.split()
    if len(parts) == 1:
        return f"{parts[0][0]}***"
    return f"{parts[0][0]}*** {parts[-1][0]}***"


def _order_display_minutes(order: Order, now: Optional[datetime] = None) -> float:
    """Compute status-aware elapsed/resolution duration (prevents runaway timers on historical terminal orders)."""
    ref = now or datetime.now()
    if order.order_status == OrderStatusEnum.PENDING_KITCHEN:
        minutes = (ref - order.created_at).total_seconds() / 60.0
    elif order.order_status in {OrderStatusEnum.PREPARING, OrderStatusEnum.READY_FOR_PICKUP}:
        start = order.confirmed_at or order.created_at
        minutes = (ref - start).total_seconds() / 60.0
    elif order.order_status == OrderStatusEnum.DELIVERED and order.delivered_at is not None:
        minutes = (order.delivered_at - order.created_at).total_seconds() / 60.0
    elif order.order_status == OrderStatusEnum.REJECTED and order.rejected_at is not None:
        minutes = (order.rejected_at - order.created_at).total_seconds() / 60.0
    elif order.confirmed_at is not None:
        minutes = (order.confirmed_at - order.created_at).total_seconds() / 60.0
    else:
        minutes = 0.0
    return round(max(0.0, minutes), 2)


class KitchenController:
    """Orchestrates UC3 Kitchen Order Queue, Masked Details, Confirm/Reject, Archive & Demo Simulators."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db
        self.dao = KitchenDAO(db)

    @staticmethod
    def _mask_customer_name(name: str) -> str:
        return _mask_customer_name(name)

    @staticmethod
    def _build_queue_dto(
        order: Order, item_count: int, now: Optional[datetime] = None
    ) -> KitchenOrderDTO:
        ref = now or datetime.now()
        return KitchenOrderDTO(
            order_id=order.order_id,
            hub_id=order.hub_id,
            customer_type=order.customer_type,
            order_status=order.order_status,
            payment_method=order.payment_method,
            payment_status=order.payment_status,
            item_count=item_count,
            final_total=order.final_total,
            created_at=order.created_at,
            waiting_minutes=_order_display_minutes(order, ref),
            sla_alert=order.is_sla_alert_triggered(ref),
            rejection_reason=order.rejection_reason,
            is_archived=order.is_archived,
        )

    def get_incoming_queue(
        self, hub_id: int, include_terminal: bool = True
    ) -> list[KitchenOrderDTO]:
        """
        Return kitchen queue cards for `hub_id`.
        Strict NFR-04: DTO contains zero raw phone, passport, customer name, or street address.
        """
        rows = self.dao.find_orders_by_hub(hub_id, include_terminal=include_terminal)
        now = datetime.now()
        return [self._build_queue_dto(order, item_count, now) for order, item_count in rows]

    def get_order_details(self, order_id: int) -> KitchenOrderDetailDTO:
        """
        Return preparation details with strict backend PII masking (NFR-04).
        Raises `KeyError` if the order does not exist.
        """
        order = self.dao.find_order_with_lines(order_id)
        if order is None:
            raise KeyError(f"Order {order_id} not found.")

        now = datetime.now()
        return KitchenOrderDetailDTO(
            order_id=order.order_id,
            hub_id=order.hub_id,
            customer_type=order.customer_type,
            masked_customer_name=self._mask_customer_name(order.customer_name),
            masked_phone=mask_phone(order.customer_phone),
            masked_passport=mask_passport(order.customer_passport),
            masked_location=mask_address(order.delivery_district),
            order_status=order.order_status,
            payment_method=order.payment_method,
            payment_status=order.payment_status,
            preparation_lines=[line.get_preparation_summary() for line in order.order_lines],
            created_at=order.created_at,
            waiting_minutes=_order_display_minutes(order, now),
            sla_alert=order.is_sla_alert_triggered(now),
            rejection_reason=order.rejection_reason,
        )

    def confirm_order(
        self, order_id: int, inject_failure_after_order_update: bool = False
    ) -> OrderDecisionDTO:
        """
        Atomically confirm a `PendingKitchen` order and increment hub active load (NFR-03).
        If `inject_failure_after_order_update=True`, raises `RuntimeError` after updating
        `orders` to trigger automatic SQLite `ROLLBACK` for NFR-03 verification.
        """
        with self.db.transaction() as conn:
            order = self.dao.find_order_with_lines(order_id, conn=conn)
            if order is None:
                raise KeyError(f"Order {order_id} not found.")

            hub = self.dao.find_hub_by_id(order.hub_id, conn=conn)
            if hub is None:
                raise KeyError(f"Hub {order.hub_id} not found.")

            if not order.is_pending_kitchen():
                return OrderDecisionDTO(
                    success=False,
                    order_id=order.order_id,
                    order_status=order.order_status,
                    payment_status=order.payment_status,
                    hub_id=hub.hub_id,
                    updated_hub_load=hub.capacity.active_orders_count,
                    hub_status=hub.operating_status,
                    confirmed_at=order.confirmed_at,
                    rejected_at=order.rejected_at,
                    rejection_reason=order.rejection_reason,
                    error_code="ORDER_NOT_ELIGIBLE",
                    message=(
                        f"Order #{order.order_id} in state '{order.order_status.value}' "
                        "cannot be confirmed by kitchen."
                    ),
                )

            if not hub.capacity.can_accept_order():
                return OrderDecisionDTO(
                    success=False,
                    order_id=order.order_id,
                    order_status=order.order_status,
                    payment_status=order.payment_status,
                    hub_id=hub.hub_id,
                    updated_hub_load=hub.capacity.active_orders_count,
                    hub_status=hub.operating_status,
                    confirmed_at=order.confirmed_at,
                    rejected_at=order.rejected_at,
                    rejection_reason=order.rejection_reason,
                    error_code="ORDER_NOT_ELIGIBLE",
                    message=(
                        f"Hub #{hub.hub_id} has reached maximum concurrent capacity "
                        f"({hub.capacity.active_orders_count}/{hub.capacity.max_concurrent_orders})."
                    ),
                )

            order.confirm_by_kitchen()
            new_load = hub.capacity.increment_load()
            new_hub_status = hub.evaluate_operating_status()

            self.dao.update_kitchen_decision(order, conn)

            if inject_failure_after_order_update:
                raise RuntimeError("SIMULATED_DB_FAILURE_FOR_NFR03")

            self.dao.update_hub_load_and_status(
                hub.hub_id,
                new_load,
                new_hub_status.value,
                hub.updated_at.isoformat(timespec="seconds"),
                conn,
            )

            return OrderDecisionDTO(
                success=True,
                order_id=order.order_id,
                order_status=order.order_status,
                payment_status=order.payment_status,
                hub_id=hub.hub_id,
                updated_hub_load=new_load,
                hub_status=new_hub_status,
                confirmed_at=order.confirmed_at,
                rejected_at=order.rejected_at,
                rejection_reason=order.rejection_reason,
                error_code=None,
                message=(
                    f"Order #{order.order_id} confirmed for preparation. "
                    f"Hub active load is now {new_load}/{hub.capacity.max_concurrent_orders} "
                    f"({new_hub_status.value})."
                ),
            )

    def reject_order(self, order_id: int, reason: str) -> OrderDecisionDTO:
        """
        Reject a `PendingKitchen` order with a mandatory reason (FR-12).
        Automatically flags `RefundPending` for pre-paid ONLINE orders and never increments hub load.
        """
        with self.db.transaction() as conn:
            order = self.dao.find_order_with_lines(order_id, conn=conn)
            if order is None:
                raise KeyError(f"Order {order_id} not found.")

            hub = self.dao.find_hub_by_id(order.hub_id, conn=conn)
            if hub is None:
                raise KeyError(f"Hub {order.hub_id} not found.")

            if not reason or not reason.strip():
                return OrderDecisionDTO(
                    success=False,
                    order_id=order.order_id,
                    order_status=order.order_status,
                    payment_status=order.payment_status,
                    hub_id=hub.hub_id,
                    updated_hub_load=hub.capacity.active_orders_count,
                    hub_status=hub.operating_status,
                    confirmed_at=order.confirmed_at,
                    rejected_at=order.rejected_at,
                    rejection_reason=order.rejection_reason,
                    error_code="MISSING_REASON",
                    message="A non-empty rejection reason is required (FR-12).",
                )

            if not order.is_pending_kitchen():
                return OrderDecisionDTO(
                    success=False,
                    order_id=order.order_id,
                    order_status=order.order_status,
                    payment_status=order.payment_status,
                    hub_id=hub.hub_id,
                    updated_hub_load=hub.capacity.active_orders_count,
                    hub_status=hub.operating_status,
                    confirmed_at=order.confirmed_at,
                    rejected_at=order.rejected_at,
                    rejection_reason=order.rejection_reason,
                    error_code="ORDER_NOT_ELIGIBLE",
                    message=(
                        f"Order #{order.order_id} in state '{order.order_status.value}' "
                        "cannot be rejected."
                    ),
                )

            order.reject_by_kitchen(reason)
            self.dao.update_kitchen_decision(order, conn)

            if order.payment_status == PaymentStatusEnum.REFUND_PENDING:
                self.dao.update_payment_refund_pending(order.order_id, conn)

            refund_note = (
                " Online payment flagged as RefundPending."
                if order.payment_status == PaymentStatusEnum.REFUND_PENDING
                else ""
            )
            return OrderDecisionDTO(
                success=True,
                order_id=order.order_id,
                order_status=order.order_status,
                payment_status=order.payment_status,
                hub_id=hub.hub_id,
                updated_hub_load=hub.capacity.active_orders_count,
                hub_status=hub.operating_status,
                confirmed_at=order.confirmed_at,
                rejected_at=order.rejected_at,
                rejection_reason=order.rejection_reason,
                error_code=None,
                message=f"Order #{order.order_id} rejected.{refund_note}",
            )

    def archive_rejected_order(self, order_id: int) -> OrderDecisionDTO:
        """
        Archive an eligible terminal order (`Delivered`, `Rejected`, `Cancelled`, `DeliveryFailed`)
        so it leaves the active shift queue while remaining intact for historical reporting (FR-12).
        """
        with self.db.transaction() as conn:
            order = self.dao.find_order_with_lines(order_id, conn=conn)
            if order is None:
                raise KeyError(f"Order {order_id} not found.")

            hub = self.dao.find_hub_by_id(order.hub_id, conn=conn)
            if hub is None:
                raise KeyError(f"Hub {order.hub_id} not found.")

            if order.is_archived or order.order_status not in ARCHIVABLE_ORDER_STATUSES:
                return OrderDecisionDTO(
                    success=False,
                    order_id=order.order_id,
                    order_status=order.order_status,
                    payment_status=order.payment_status,
                    hub_id=hub.hub_id,
                    updated_hub_load=hub.capacity.active_orders_count,
                    hub_status=hub.operating_status,
                    confirmed_at=order.confirmed_at,
                    rejected_at=order.rejected_at,
                    rejection_reason=order.rejection_reason,
                    error_code="ORDER_NOT_ARCHIVABLE",
                    message=(
                        f"Order #{order.order_id} in state '{order.order_status.value}' "
                        "is not eligible for archiving."
                    ),
                )

            order.archive_rejected_order()
            self.dao.archive_order_record(order.order_id, conn)

            return OrderDecisionDTO(
                success=True,
                order_id=order.order_id,
                order_status=order.order_status,
                payment_status=order.payment_status,
                hub_id=hub.hub_id,
                updated_hub_load=hub.capacity.active_orders_count,
                hub_status=hub.operating_status,
                confirmed_at=order.confirmed_at,
                rejected_at=order.rejected_at,
                rejection_reason=order.rejection_reason,
                error_code=None,
                message=f"Order #{order.order_id} archived from active kitchen queue.",
            )

    def simulate_sla_timeout(self, order_id: int) -> KitchenOrderDTO:
        """
        Demo helper: backdate `created_at` by 6 minutes for a `PendingKitchen` order to trigger
        Assumption A-06 SLA alert badge while strictly preserving `order_status == PendingKitchen`.
        """
        order = self.dao.find_order_with_lines(order_id)
        if order is None:
            raise KeyError(f"Order {order_id} not found.")
        if not order.is_pending_kitchen():
            raise ValueError(
                f"Order #{order_id} must be in PendingKitchen state to simulate SLA alert "
                f"(current: '{order.order_status.value}')."
            )

        now = datetime.now()
        aged_created_at = now - timedelta(minutes=6)
        self.dao.update_order_created_at(
            order.order_id, aged_created_at.isoformat(timespec="seconds")
        )
        order.created_at = aged_created_at
        item_count = sum(line.quantity for line in order.order_lines)
        return self._build_queue_dto(order, item_count, now)

    def simulate_fulfilment(
        self, order_id: int, outcome: str = "DELIVERED"
    ) -> OrderDecisionDTO:
        """
        Demo Fulfilment Simulator (DR-05): transitions a `Preparing` (or `ReadyForPickup`)
        order to `Delivered` or `DeliveryFailed`, decrements hub active load, and recalculates
        hub operating status (e.g., live `Busy -> Active` recovery).
        """
        normalized_outcome = (outcome or "").strip().upper()
        with self.db.transaction() as conn:
            order = self.dao.find_order_with_lines(order_id, conn=conn)
            if order is None:
                raise KeyError(f"Order {order_id} not found.")

            hub = self.dao.find_hub_by_id(order.hub_id, conn=conn)
            if hub is None:
                raise KeyError(f"Hub {order.hub_id} not found.")

            if normalized_outcome not in {"DELIVERED", "DELIVERY_FAILED"}:
                return OrderDecisionDTO(
                    success=False,
                    order_id=order.order_id,
                    order_status=order.order_status,
                    payment_status=order.payment_status,
                    hub_id=hub.hub_id,
                    updated_hub_load=hub.capacity.active_orders_count,
                    hub_status=hub.operating_status,
                    confirmed_at=order.confirmed_at,
                    rejected_at=order.rejected_at,
                    rejection_reason=order.rejection_reason,
                    error_code="INVALID_OUTCOME",
                    message="Outcome must be either 'DELIVERED' or 'DELIVERY_FAILED'.",
                )

            if order.is_archived or order.order_status not in {
                OrderStatusEnum.PREPARING,
                OrderStatusEnum.READY_FOR_PICKUP,
            }:
                return OrderDecisionDTO(
                    success=False,
                    order_id=order.order_id,
                    order_status=order.order_status,
                    payment_status=order.payment_status,
                    hub_id=hub.hub_id,
                    updated_hub_load=hub.capacity.active_orders_count,
                    hub_status=hub.operating_status,
                    confirmed_at=order.confirmed_at,
                    rejected_at=order.rejected_at,
                    rejection_reason=order.rejection_reason,
                    error_code="ORDER_NOT_ELIGIBLE",
                    message=(
                        f"Order #{order.order_id} in state '{order.order_status.value}' "
                        "must be Preparing or ReadyForPickup to simulate fulfilment."
                    ),
                )

            if normalized_outcome == "DELIVERED":
                new_order_status = OrderStatusEnum.DELIVERED
                delivered_at_str: Optional[str] = datetime.now().isoformat(
                    timespec="seconds"
                )
                new_payment_status = (
                    PaymentStatusEnum.CONFIRMED
                    if order.payment_method == PaymentMethodEnum.COD
                    else order.payment_status
                )
            else:
                new_order_status = OrderStatusEnum.DELIVERY_FAILED
                delivered_at_str = None
                new_payment_status = (
                    PaymentStatusEnum.FAILED
                    if order.payment_method == PaymentMethodEnum.COD
                    else order.payment_status
                )

            self.dao.update_fulfilment_outcome(
                order.order_id,
                new_order_status.value,
                new_payment_status.value,
                delivered_at_str,
                conn,
            )

            new_load = hub.capacity.decrement_load()
            new_hub_status = hub.evaluate_operating_status()
            self.dao.update_hub_load_and_status(
                hub.hub_id,
                new_load,
                new_hub_status.value,
                hub.updated_at.isoformat(timespec="seconds"),
                conn,
            )

            return OrderDecisionDTO(
                success=True,
                order_id=order.order_id,
                order_status=new_order_status,
                payment_status=new_payment_status,
                hub_id=hub.hub_id,
                updated_hub_load=new_load,
                hub_status=new_hub_status,
                confirmed_at=order.confirmed_at,
                rejected_at=order.rejected_at,
                rejection_reason=order.rejection_reason,
                error_code=None,
                message=(
                    f"Order #{order.order_id} marked '{new_order_status.value}'. "
                    f"Hub active load is now {new_load}/{hub.capacity.max_concurrent_orders} "
                    f"({new_hub_status.value})."
                ),
            )
