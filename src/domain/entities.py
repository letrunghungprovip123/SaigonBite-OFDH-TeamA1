"""
Unified Domain Entities for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Single Source of Truth merging UC1–UC4 DCDs + Part 3 Design Refinements:
- Exact Decimal arithmetic quantized to 0.01 VND (NFR-05).
- Haversine radial distance calculation (km).
- Unified Hub / KitchenCapacity / Order / OrderLine / Voucher / PaymentTransaction / ManagementReport.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from typing import List, Optional

from src.domain.enums import (
    ALLOWED_CHANNELS_BY_CUSTOMER,
    ARCHIVABLE_ORDER_STATUSES,
    CustomerTypeEnum,
    HubStatusEnum,
    OrderStatusEnum,
    PaymentChannelEnum,
    PaymentMethodEnum,
    PaymentStatusEnum,
    ReportStateEnum,
)

TWO_DP = Decimal("0.01")
BASE_DELIVERY_FEE = Decimal("15000.00")
EXTRA_KM_FEE = Decimal("5000.00")
BASE_DELIVERY_RADIUS_KM = 3.0
QUIET_LOAD_RATIO_THRESHOLD = 0.30
ONLINE_RETRY_WINDOW_MINUTES = 10
KITCHEN_SLA_ALERT_MINUTES = 5


def to_money(value: Decimal | int | float | str) -> Decimal:
    """Convert any numeric input to an exact 2-decimal-place VND Decimal (NFR-05)."""
    return Decimal(str(value)).quantize(TWO_DP, rounding=ROUND_HALF_UP)


def haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    """Calculate great-circle radial distance in kilometres between two GPS coordinates."""
    earth_radius_km = 6371.0
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lng2 - lng1)
    a = (
        math.sin(d_phi / 2.0) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2.0) ** 2
    )
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return round(earth_radius_km * c, 2)


def mask_phone(phone: Optional[str]) -> Optional[str]:
    """Mask Vietnamese mobile number for Kitchen Queue privacy (NFR-04)."""
    if not phone:
        return None
    cleaned = phone.strip()
    if len(cleaned) <= 5:
        return "***"
    return f"{cleaned[:3]}****{cleaned[-3:]}"


def mask_passport(passport: Optional[str]) -> Optional[str]:
    """Mask Foreign Tourist passport ID for Kitchen Queue privacy (NFR-04)."""
    if not passport:
        return None
    cleaned = passport.strip()
    if len(cleaned) <= 3:
        return "***"
    return f"{cleaned[:2]}****{cleaned[-2:]}"


def mask_address(district: str) -> str:
    """Return district-only location for Kitchen Queue privacy (NFR-04)."""
    return f"[Masked Street] — {district}"


@dataclass
class KitchenCapacity:
    """1:1 Composition owned by Hub (UC1, UC2, UC3, UC4)."""

    capacity_id: int = 0
    hub_id: int = 0
    max_concurrent_orders: int = 20
    busy_threshold: int = 16
    active_orders_count: int = 0
    quiet_incentive_rate: float = 0.05

    def validate_thresholds(self) -> bool:
        """Rule: 0 < busyThreshold <= maxConcurrentOrders, maxConcurrentOrders >= activeOrdersCount, and 0 <= quietIncentiveRate <= 0.5."""
        return (
            self.max_concurrent_orders > 0
            and 0 < self.busy_threshold <= self.max_concurrent_orders
            and self.max_concurrent_orders >= self.active_orders_count
            and 0.0 <= self.quiet_incentive_rate <= 0.50
            and self.active_orders_count >= 0
        )

    def update_thresholds(
        self, max_orders: int, busy_limit: int, incentive: float
    ) -> bool:
        """Validate and apply updated capacity configuration (UC2)."""
        candidate = KitchenCapacity(
            capacity_id=self.capacity_id,
            hub_id=self.hub_id,
            max_concurrent_orders=max_orders,
            busy_threshold=busy_limit,
            active_orders_count=self.active_orders_count,
            quiet_incentive_rate=incentive,
        )
        if not candidate.validate_thresholds():
            return False
        self.max_concurrent_orders = max_orders
        self.busy_threshold = busy_limit
        self.quiet_incentive_rate = incentive
        return True

    def is_accepting_orders(self) -> bool:
        """True when current active load is strictly below busyThreshold (UC1)."""
        return self.active_orders_count < self.busy_threshold

    def can_accept_order(self) -> bool:
        """True when kitchen can confirm another order without exceeding max capacity (UC3)."""
        return self.active_orders_count < self.max_concurrent_orders

    def is_quiet_kitchen(self) -> bool:
        """True when active load ratio <= 30% of maxConcurrentOrders (A-01)."""
        if self.max_concurrent_orders <= 0:
            return False
        return (self.active_orders_count / self.max_concurrent_orders) <= QUIET_LOAD_RATIO_THRESHOLD

    def get_active_orders_count(self) -> int:
        return self.active_orders_count

    def get_max_concurrent_orders(self) -> int:
        return self.max_concurrent_orders

    def get_utilization_ratio(self) -> float:
        if self.max_concurrent_orders <= 0:
            return 0.0
        return round(self.active_orders_count / self.max_concurrent_orders, 4)

    def increment_load(self) -> int:
        """Unified signature across UC2 & UC3: increments activeOrdersCount and returns new count."""
        self.active_orders_count += 1
        return self.active_orders_count

    def decrement_load(self) -> int:
        """Decrements activeOrdersCount down to a floor of zero and returns new count."""
        self.active_orders_count = max(0, self.active_orders_count - 1)
        return self.active_orders_count


@dataclass
class Hub:
    """Cloud-kitchen Hub entity (UC1, UC2, UC3, UC4)."""

    hub_id: int = 0
    hub_name: str = ""
    district: str = ""
    address: str = ""
    latitude: float = 10.7725
    longitude: float = 106.6980
    max_radius_km: float = 10.0
    operating_status: HubStatusEnum = HubStatusEnum.ACTIVE
    is_archived: bool = False
    archive_reason: Optional[str] = None
    updated_at: datetime = field(default_factory=datetime.now)
    capacity: KitchenCapacity = field(default_factory=KitchenCapacity)

    def calculate_distance_km(self, delivery_lat: float, delivery_lng: float) -> float:
        """Compute Haversine radial distance (km) from this Hub to customer coordinates."""
        return haversine_km(self.latitude, self.longitude, delivery_lat, delivery_lng)

    def check_eligibility(self, delivery_lat: float, delivery_lng: float) -> tuple[bool, float, Optional[str]]:
        """Check hub status, capacity threshold, and maxRadiusKm (FR-02, FR-03)."""
        distance_km = self.calculate_distance_km(delivery_lat, delivery_lng)
        if self.is_archived or self.operating_status == HubStatusEnum.ARCHIVED:
            return False, distance_km, "HUB_ARCHIVED"
        if self.operating_status == HubStatusEnum.INACTIVE:
            return False, distance_km, "HUB_INACTIVE"
        if distance_km > self.max_radius_km:
            return False, distance_km, "OUT_OF_RADIUS"
        if self.operating_status == HubStatusEnum.BUSY or not self.capacity.is_accepting_orders():
            return False, distance_km, "HUB_OVERLOADED"
        return True, distance_km, None

    def update_profile(
        self,
        hub_name: str,
        district: str,
        address: str,
        latitude: float,
        longitude: float,
        max_radius_km: float,
    ) -> None:
        self.hub_name = hub_name.strip()
        self.district = district.strip()
        self.address = address.strip()
        self.latitude = latitude
        self.longitude = longitude
        self.max_radius_km = max_radius_km
        self.updated_at = datetime.now()

    def evaluate_operating_status(self) -> HubStatusEnum:
        """Recalculate Hub operating status based on active load vs busyThreshold (UC2, UC3)."""
        if self.is_archived or self.operating_status == HubStatusEnum.ARCHIVED:
            self.operating_status = HubStatusEnum.ARCHIVED
        elif self.operating_status == HubStatusEnum.INACTIVE:
            # Remains Inactive until explicitly activated via activate_hub()
            pass
        elif self.capacity.active_orders_count >= self.capacity.busy_threshold:
            self.operating_status = HubStatusEnum.BUSY
        else:
            self.operating_status = HubStatusEnum.ACTIVE
        self.updated_at = datetime.now()
        return self.operating_status

    def can_be_archived(self) -> bool:
        """FR-09: Hub may be archived only when activeOrdersCount == 0."""
        return not self.is_archived and self.capacity.get_active_orders_count() == 0

    def mark_as_archived(self, reason: str) -> None:
        if not reason or not reason.strip():
            raise ValueError("Archive reason must not be empty.")
        if not self.can_be_archived():
            raise ValueError("Cannot archive Hub while active orders exist or already archived.")
        self.is_archived = True
        self.operating_status = HubStatusEnum.ARCHIVED
        self.archive_reason = reason.strip()
        self.updated_at = datetime.now()

    def suspend_hub(self, reason: str) -> None:
        """Transition Active -> Inactive when activeOrdersCount == 0 (Figure 2.8)."""
        if not reason or not reason.strip():
            raise ValueError("Suspension reason must not be empty.")
        if self.is_archived:
            raise ValueError("Cannot suspend an archived Hub.")
        if self.capacity.get_active_orders_count() > 0:
            raise ValueError("Cannot suspend Hub while active orders are in progress.")
        self.operating_status = HubStatusEnum.INACTIVE
        self.archive_reason = reason.strip()
        self.updated_at = datetime.now()

    def activate_hub(self) -> None:
        """Transition Inactive -> Active after verifying capacity rules (Figure 2.8)."""
        if self.is_archived:
            raise ValueError("Cannot activate an archived Hub.")
        if not self.capacity.validate_thresholds():
            raise ValueError("Capacity thresholds must be valid before activation.")
        self.operating_status = (
            HubStatusEnum.BUSY
            if self.capacity.active_orders_count >= self.capacity.busy_threshold
            else HubStatusEnum.ACTIVE
        )
        self.updated_at = datetime.now()

    def get_utilization_ratio(self) -> float:
        return self.capacity.get_utilization_ratio()


@dataclass
class VirtualBrand:
    brand_id: int
    brand_name_vi: str
    brand_name_en: str
    cuisine_tag: str


@dataclass
class MenuItem:
    menu_item_id: int
    brand_id: int
    item_name_vi: str
    item_name_en: str
    description_vi: str
    description_en: str
    unit_price: Decimal
    is_available: bool = True


@dataclass
class Voucher:
    """Promotional voucher entity (FR-05; max 1 voucher per order)."""

    voucher_code: str
    discount_amount: Decimal
    min_order_value: Decimal
    expiry_date: date
    is_archived: bool = False

    def validate_eligibility(
        self, subtotal: Decimal, today: Optional[date] = None
    ) -> tuple[bool, Optional[str]]:
        check_date = today or date.today()
        if self.is_archived:
            return False, "VOUCHER_ARCHIVED"
        if self.expiry_date < check_date:
            return False, "VOUCHER_EXPIRED"
        if subtotal < self.min_order_value:
            return False, "BELOW_MIN_ORDER_VALUE"
        return True, None


@dataclass
class OrderLine:
    """Association class between Order and MenuItem."""

    order_line_id: int = 0
    order_id: int = 0
    menu_item_id: int = 0
    item_name: str = ""
    quantity: int = 1
    unit_price: Decimal = Decimal("0.00")
    line_total: Decimal = Decimal("0.00")
    item_notes: str = ""

    def calculate_line_total(self) -> Decimal:
        self.unit_price = to_money(self.unit_price)
        self.line_total = to_money(self.unit_price * Decimal(self.quantity))
        return self.line_total

    def update_quantity(self, new_qty: int) -> None:
        if new_qty <= 0:
            raise ValueError("Quantity must be greater than zero.")
        self.quantity = new_qty
        self.calculate_line_total()

    def get_preparation_summary(self) -> str:
        note_suffix = f" [Note: {self.item_notes}]" if self.item_notes.strip() else ""
        return f"{self.quantity}x {self.item_name}{note_suffix}"


@dataclass
class PaymentTransaction:
    """Persisted payment transaction owned by Order (closes Part 2 Section 2.3.5 gap)."""

    transaction_id: int = 0
    order_id: int = 0
    payment_method: PaymentMethodEnum = PaymentMethodEnum.COD
    payment_channel: PaymentChannelEnum = PaymentChannelEnum.CASH
    amount: Decimal = Decimal("0.00")
    gateway_ref: Optional[str] = None
    payment_status: PaymentStatusEnum = PaymentStatusEnum.PENDING
    retry_deadline: Optional[datetime] = None
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def mark_confirmed(self, gateway_ref: Optional[str] = None) -> None:
        self.payment_status = PaymentStatusEnum.CONFIRMED
        if gateway_ref:
            self.gateway_ref = gateway_ref
        self.retry_deadline = None
        self.updated_at = datetime.now()

    def mark_failed(self, gateway_ref: Optional[str] = None) -> None:
        self.payment_status = PaymentStatusEnum.FAILED
        if gateway_ref:
            self.gateway_ref = gateway_ref
        self.retry_deadline = datetime.now() + timedelta(minutes=ONLINE_RETRY_WINDOW_MINUTES)
        self.updated_at = datetime.now()

    def mark_refund_pending(self) -> None:
        self.payment_status = PaymentStatusEnum.REFUND_PENDING
        self.updated_at = datetime.now()


@dataclass
class Order:
    """Unified Order aggregate across UC1, UC3, and UC4."""

    order_id: int = 0
    customer_id: int = 0
    customer_type: CustomerTypeEnum = CustomerTypeEnum.LOCAL
    customer_name: str = ""
    customer_phone: Optional[str] = None
    customer_passport: Optional[str] = None
    hotel_name: Optional[str] = None
    room_number: Optional[str] = None
    hub_id: int = 0
    delivery_address: str = ""
    delivery_district: str = "District 1"
    delivery_lat: float = 10.7725
    delivery_lng: float = 106.6980
    is_address_locked: bool = False
    distance_km: float = 0.0
    subtotal_amount: Decimal = Decimal("0.00")
    delivery_fee: Decimal = Decimal("0.00")
    quiet_discount: Decimal = Decimal("0.00")
    voucher_code: Optional[str] = None
    voucher_discount: Decimal = Decimal("0.00")
    discount_amount: Decimal = Decimal("0.00")
    final_total: Decimal = Decimal("0.00")
    payment_method: PaymentMethodEnum = PaymentMethodEnum.COD
    payment_channel: PaymentChannelEnum = PaymentChannelEnum.CASH
    payment_status: PaymentStatusEnum = PaymentStatusEnum.PENDING
    order_status: OrderStatusEnum = OrderStatusEnum.QUOTED
    rejection_reason: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.now)
    confirmed_at: Optional[datetime] = None
    rejected_at: Optional[datetime] = None
    delivered_at: Optional[datetime] = None
    is_archived: bool = False
    order_lines: List[OrderLine] = field(default_factory=list)

    def add_order_line(self, line: OrderLine) -> None:
        line.calculate_line_total()
        self.order_lines.append(line)

    def calculate_quotation(
        self, distance_km: float, is_quiet_kitchen: bool, incentive_rate: float
    ) -> Decimal:
        """
        Compute itemized quotation using exact Decimal math (FR-04, A-01, A-02, NFR-05):
        - Delivery fee: 15,000 VND for <= 3.0 km + ceil(distance - 3.0) * 5,000 VND.
        - Quiet-kitchen incentive: subtotal * incentive_rate when active load <= 30%.
        - Stacking rule (D3): Quiet discount applied first, then voucher; floor at 0.00 VND.
        """
        self.distance_km = round(distance_km, 2)
        self.subtotal_amount = to_money(
            sum((line.calculate_line_total() for line in self.order_lines), Decimal("0.00"))
        )
        if self.distance_km <= BASE_DELIVERY_RADIUS_KM:
            self.delivery_fee = BASE_DELIVERY_FEE
        else:
            extra_km = math.ceil(self.distance_km - BASE_DELIVERY_RADIUS_KM)
            self.delivery_fee = to_money(BASE_DELIVERY_FEE + Decimal(extra_km) * EXTRA_KM_FEE)

        if is_quiet_kitchen and incentive_rate > 0:
            self.quiet_discount = to_money(
                self.subtotal_amount * Decimal(str(incentive_rate))
            )
        else:
            self.quiet_discount = Decimal("0.00")

        self.discount_amount = to_money(self.quiet_discount + self.voucher_discount)
        raw_total = self.subtotal_amount + self.delivery_fee - self.discount_amount
        self.final_total = to_money(max(Decimal("0.00"), raw_total))
        return self.final_total

    def apply_discount(self, voucher: Voucher, today: Optional[date] = None) -> tuple[bool, Optional[str]]:
        """Apply at most one eligible voucher (FR-05)."""
        if self.voucher_code is not None:
            return False, "MAX_ONE_VOUCHER_ALLOWED"
        eligible, error_code = voucher.validate_eligibility(self.subtotal_amount, today)
        if not eligible:
            return False, error_code
        self.voucher_code = voucher.voucher_code
        self.voucher_discount = to_money(voucher.discount_amount)
        self.discount_amount = to_money(self.quiet_discount + self.voucher_discount)
        raw_total = self.subtotal_amount + self.delivery_fee - self.discount_amount
        self.final_total = to_money(max(Decimal("0.00"), raw_total))
        return True, None

    def validate_payment_channel(
        self, method: PaymentMethodEnum, channel: PaymentChannelEnum
    ) -> bool:
        """Ensure Local vs. Tourist payment channel restrictions are enforced."""
        if method == PaymentMethodEnum.COD:
            return channel == PaymentChannelEnum.CASH
        allowed = ALLOWED_CHANNELS_BY_CUSTOMER.get(self.customer_type, set())
        return channel in allowed and channel != PaymentChannelEnum.CASH

    def lock_delivery_address(self) -> None:
        self.is_address_locked = True

    def change_status(self, new_status: OrderStatusEnum) -> None:
        self.order_status = new_status

    def confirm_online_payment(self, gateway_authorized: bool) -> bool:
        if gateway_authorized:
            self.payment_status = PaymentStatusEnum.CONFIRMED
            self.order_status = OrderStatusEnum.PENDING_KITCHEN
            return True
        self.payment_status = PaymentStatusEnum.FAILED
        self.order_status = OrderStatusEnum.PENDING_PAYMENT
        return False

    # --- UC3 Kitchen Fulfilment methods ---
    def is_pending_kitchen(self) -> bool:
        return self.order_status == OrderStatusEnum.PENDING_KITCHEN and not self.is_archived

    def is_sla_alert_triggered(self, now: Optional[datetime] = None) -> bool:
        """Assumption A-06: Alert only after 5 minutes in PendingKitchen; never auto-rejects."""
        if self.order_status != OrderStatusEnum.PENDING_KITCHEN:
            return False
        ref_time = now or datetime.now()
        return (ref_time - self.created_at) >= timedelta(minutes=KITCHEN_SLA_ALERT_MINUTES)

    def confirm_by_kitchen(self) -> None:
        if not self.is_pending_kitchen():
            raise ValueError("Order must be in PendingKitchen state to confirm.")
        self.order_status = OrderStatusEnum.PREPARING
        self.confirmed_at = datetime.now()

    def requires_refund(self) -> bool:
        return (
            self.payment_method == PaymentMethodEnum.ONLINE
            and self.payment_status == PaymentStatusEnum.CONFIRMED
        )

    def reject_by_kitchen(self, reason: str) -> None:
        if not self.is_pending_kitchen():
            raise ValueError("Order must be in PendingKitchen state to reject.")
        if not reason or not reason.strip():
            raise ValueError("Rejection reason must not be empty (FR-12).")
        self.order_status = OrderStatusEnum.REJECTED
        self.rejection_reason = reason.strip()
        self.rejected_at = datetime.now()
        if self.requires_refund():
            self.payment_status = PaymentStatusEnum.REFUND_PENDING

    def mark_order_ready(self) -> None:
        if self.order_status != OrderStatusEnum.PREPARING:
            raise ValueError("Only Preparing orders can be marked ReadyForPickup.")
        self.order_status = OrderStatusEnum.READY_FOR_PICKUP

    def archive_rejected_order(self) -> None:
        """
        Soft-archive an eligible terminal order from the UC3 active queue.
        Strictly preserves terminal `order_status` (`Rejected`/`Delivered`/`Cancelled`/
        `DeliveryFailed`) so UC4 financial and rejection KPIs remain intact.
        """
        if self.order_status not in ARCHIVABLE_ORDER_STATUSES:
            raise ValueError(
                f"Order in state {self.order_status.value} is not eligible for archiving."
            )
        self.is_archived = True

    # --- UC4 Analytics helper methods ---
    def is_delivered(self) -> bool:
        return self.order_status == OrderStatusEnum.DELIVERED

    def is_rejected(self) -> bool:
        return self.order_status == OrderStatusEnum.REJECTED

    def get_fulfilment_duration_minutes(self) -> Optional[float]:
        if self.created_at and self.delivered_at:
            delta = (self.delivered_at - self.created_at).total_seconds() / 60.0
            return round(max(0.0, delta), 2)
        return None


@dataclass
class ManagementReport:
    """Aggregated management report entity for UC4 (Sales, Hub Workload, Delivery KPIs)."""

    report_id: str
    report_type: str
    start_date: date
    end_date: date
    hub_filter_id: Optional[int] = None
    report_state: ReportStateEnum = ReportStateEnum.FILTER_SELECTION
    total_orders_in_period: int = 0
    total_delivered_orders: int = 0
    total_confirmed_orders: int = 0
    total_rejected_orders: int = 0
    total_failed_deliveries: int = 0
    gross_sales_amount: Decimal = Decimal("0.00")
    total_discount_amount: Decimal = Decimal("0.00")
    net_sales_amount: Decimal = Decimal("0.00")
    acceptance_rate_pct: float = 0.0
    peak_utilization_pct: float = 0.0
    delivery_success_rate_pct: float = 0.0
    avg_fulfilment_minutes: float = 0.0
    reconciliation_delta: Decimal = Decimal("0.00")
    generated_at: datetime = field(default_factory=datetime.now)

    @staticmethod
    def validate_criteria(
        start_date: date, end_date: date, today: Optional[date] = None
    ) -> tuple[bool, Optional[str]]:
        """Validate startDate <= endDate and endDate <= currentDate (UC4 SSD & State Machine)."""
        current = today or date.today()
        if start_date > end_date:
            return False, "START_AFTER_END"
        if end_date > current:
            return False, "END_IN_FUTURE"
        return True, None

    def compute_sales_kpis(
        self, orders: Optional[List[Order]] = None, *, agg: Optional[dict] = None
    ) -> None:
        """Compute sales strictly from Delivered orders using exact Decimal math (A-05, NFR-05)."""
        if agg is not None:
            self.total_orders_in_period = int(agg["total_orders_in_period"])
            self.total_delivered_orders = int(agg["total_delivered_orders"])
            self.gross_sales_amount = to_money(agg["gross_sales_amount"])
            self.total_discount_amount = to_money(agg["total_discount_amount"])
            self.net_sales_amount = to_money(agg["net_sales_amount"])
            expected_net = to_money(self.gross_sales_amount - self.total_discount_amount)
            self.reconciliation_delta = to_money(abs(self.net_sales_amount - expected_net))
            return

        order_list = orders or []
        delivered = [o for o in order_list if o.is_delivered()]
        self.total_orders_in_period = len(order_list)
        self.total_delivered_orders = len(delivered)
        self.gross_sales_amount = to_money(
            sum((o.subtotal_amount + o.delivery_fee for o in delivered), Decimal("0.00"))
        )
        self.total_discount_amount = to_money(
            sum((o.discount_amount for o in delivered), Decimal("0.00"))
        )
        self.net_sales_amount = to_money(
            sum((o.final_total for o in delivered), Decimal("0.00"))
        )
        expected_net = to_money(self.gross_sales_amount - self.total_discount_amount)
        self.reconciliation_delta = to_money(abs(self.net_sales_amount - expected_net))

    def compute_workload_kpis(
        self,
        hubs: List[Hub],
        orders: Optional[List[Order]] = None,
        *,
        agg: Optional[dict] = None,
    ) -> None:
        """Compute kitchen acceptance rate, rejected count, and peak hub utilization."""
        if agg is not None:
            self.total_confirmed_orders = int(agg["total_confirmed_orders"])
            self.total_rejected_orders = int(agg["total_rejected_orders"])
        else:
            order_list = orders or []
            confirmed = [o for o in order_list if o.confirmed_at is not None]
            rejected = [o for o in order_list if o.is_rejected()]
            self.total_confirmed_orders = len(confirmed)
            self.total_rejected_orders = len(rejected)
        decided = self.total_confirmed_orders + self.total_rejected_orders
        self.acceptance_rate_pct = (
            round((self.total_confirmed_orders / decided) * 100.0, 2) if decided > 0 else 0.0
        )
        if hubs:
            self.peak_utilization_pct = round(
                max((h.get_utilization_ratio() * 100.0 for h in hubs), default=0.0), 2
            )
        else:
            self.peak_utilization_pct = 0.0

    def compute_delivery_kpis(
        self, orders: Optional[List[Order]] = None, *, agg: Optional[dict] = None
    ) -> None:
        """Compute delivery success rate and average fulfilment duration (minutes)."""
        if agg is not None:
            delivered_cnt = int(agg["total_delivered_orders"])
            self.total_failed_deliveries = int(agg["total_failed_deliveries"])
            total_delivery_attempts = delivered_cnt + self.total_failed_deliveries
            self.delivery_success_rate_pct = (
                round((delivered_cnt / total_delivery_attempts) * 100.0, 2)
                if total_delivery_attempts > 0
                else 0.0
            )
            self.avg_fulfilment_minutes = float(agg["avg_fulfilment_minutes"])
            return

        order_list = orders or []
        delivered = [o for o in order_list if o.is_delivered()]
        failed = [o for o in order_list if o.order_status == OrderStatusEnum.DELIVERY_FAILED]
        self.total_failed_deliveries = len(failed)
        total_delivery_attempts = len(delivered) + len(failed)
        self.delivery_success_rate_pct = (
            round((len(delivered) / total_delivery_attempts) * 100.0, 2)
            if total_delivery_attempts > 0
            else 0.0
        )
        durations = [
            d
            for o in delivered
            if (d := o.get_fulfilment_duration_minutes()) is not None
        ]
        self.avg_fulfilment_minutes = (
            round(sum(durations) / len(durations), 2) if durations else 0.0
        )

    def mark_empty_dataset(self) -> None:
        """Zero out all metrics safely when no orders match (prevents division-by-zero)."""
        self.report_state = ReportStateEnum.EMPTY_DATASET
        self.total_orders_in_period = 0
        self.total_delivered_orders = 0
        self.total_confirmed_orders = 0
        self.total_rejected_orders = 0
        self.total_failed_deliveries = 0
        self.gross_sales_amount = Decimal("0.00")
        self.total_discount_amount = Decimal("0.00")
        self.net_sales_amount = Decimal("0.00")
        self.acceptance_rate_pct = 0.0
        self.peak_utilization_pct = 0.0
        self.delivery_success_rate_pct = 0.0
        self.avg_fulfilment_minutes = 0.0
        self.reconciliation_delta = Decimal("0.00")
