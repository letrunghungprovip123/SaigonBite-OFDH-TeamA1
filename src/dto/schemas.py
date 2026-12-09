"""
Pydantic v2 DTO Schemas for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)
Shared API & Controller Data Transfer Objects for Wave 2 parallel orchestration.
"""

from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field

from src.domain.enums import (
    CustomerTypeEnum,
    HubStatusEnum,
    OrderStatusEnum,
    PaymentChannelEnum,
    PaymentMethodEnum,
    PaymentStatusEnum,
    ReportStateEnum,
    ReportTypeEnum,
)


# ============================================================================
# SHARED / CATALOGUE DTOs
# ============================================================================
class HubDTO(BaseModel):
    hub_id: int
    hub_name: str
    district: str
    address: str
    latitude: float
    longitude: float
    max_radius_km: float
    operating_status: HubStatusEnum
    is_archived: bool
    max_concurrent_orders: int
    busy_threshold: int
    active_orders_count: int
    quiet_incentive_rate: float
    is_quiet_kitchen: bool
    utilization_pct: float
    distance_km: Optional[float] = None


class MenuItemDTO(BaseModel):
    menu_item_id: int
    brand_id: int
    brand_name_vi: str
    brand_name_en: str
    cuisine_tag: str
    item_name_vi: str
    item_name_en: str
    description_vi: str
    description_en: str
    unit_price: Decimal
    is_available: bool


# ============================================================================
# UC1 — PLACE AN ORDER DTOs
# ============================================================================
class OrderLineDTO(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    menu_item_id: int
    quantity: int = Field(..., gt=0)
    item_notes: str = ""


class QuoteRequestDTO(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    customer_id: int = 9001
    customer_type: CustomerTypeEnum = CustomerTypeEnum.LOCAL
    customer_name: str = Field(..., min_length=1)
    customer_phone: Optional[str] = None
    customer_passport: Optional[str] = None
    hotel_name: Optional[str] = None
    room_number: Optional[str] = None
    hub_id: int
    items: List[OrderLineDTO] = Field(..., min_length=1)
    delivery_address: str = Field(..., min_length=3)
    delivery_district: str = Field(default="District 1", min_length=1)
    delivery_lat: float = Field(..., ge=-90.0, le=90.0)
    delivery_lng: float = Field(..., ge=-180.0, le=180.0)


class QuotedLineDTO(BaseModel):
    menu_item_id: int
    item_name: str
    quantity: int
    unit_price: Decimal
    line_total: Decimal
    item_notes: str = ""


class QuoteDTO(BaseModel):
    eligible: bool
    order_id: Optional[int] = None
    hub_id: int
    hub_name: str
    distance_km: float
    max_radius_km: float
    is_quiet_kitchen: bool = False
    quiet_incentive_rate: float = 0.0
    subtotal_amount: Decimal = Decimal("0.00")
    delivery_fee: Decimal = Decimal("0.00")
    quiet_discount: Decimal = Decimal("0.00")
    voucher_code: Optional[str] = None
    voucher_discount: Decimal = Decimal("0.00")
    discount_amount: Decimal = Decimal("0.00")
    final_total: Decimal = Decimal("0.00")
    lines: List[QuotedLineDTO] = Field(default_factory=list)
    error_code: Optional[str] = None
    error_reason: Optional[str] = None
    alternative_quiet_hubs: List[HubDTO] = Field(default_factory=list)
    response_time_ms: Optional[float] = None


class ApplyVoucherRequestDTO(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    voucher_code: str = Field(..., min_length=1)


class SubmitOrderRequestDTO(BaseModel):
    payment_method: PaymentMethodEnum
    payment_channel: PaymentChannelEnum
    simulate_gateway_result: str = Field(
        default="APPROVED", pattern="^(APPROVED|DECLINED)$"
    )


class RetryPaymentRequestDTO(BaseModel):
    payment_channel: Optional[PaymentChannelEnum] = None
    simulate_gateway_result: str = Field(
        default="APPROVED", pattern="^(APPROVED|DECLINED|EXPIRED)$"
    )


class OrderConfirmationDTO(BaseModel):
    order_id: int
    hub_id: int
    hub_name: str
    order_status: OrderStatusEnum
    payment_method: PaymentMethodEnum
    payment_channel: PaymentChannelEnum
    payment_status: PaymentStatusEnum
    is_address_locked: bool
    collect_cash_on_delivery: bool
    final_total: Decimal
    transaction_id: Optional[int] = None
    gateway_ref: Optional[str] = None
    retry_deadline: Optional[datetime] = None
    message: str


# ============================================================================
# UC2 — MANAGE HUBS AND KITCHEN CAPACITY DTOs
# ============================================================================
class HubInputDTO(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    hub_name: str = Field(..., min_length=2, max_length=120)
    district: str = Field(..., min_length=2, max_length=80)
    address: str = Field(..., min_length=5, max_length=255)
    latitude: float = Field(..., ge=-90.0, le=90.0)
    longitude: float = Field(..., ge=-180.0, le=180.0)
    max_radius_km: float = Field(default=10.0, gt=0.0, le=50.0)


class CapacityInputDTO(BaseModel):
    max_concurrent_orders: int = Field(default=20, gt=0, le=500)
    busy_threshold: int = Field(default=16, gt=0, le=500)
    quiet_incentive_rate: float = Field(default=0.05, ge=0.0, le=0.50)


class CreateHubRequestDTO(BaseModel):
    hub: HubInputDTO
    capacity: CapacityInputDTO


class UpdateHubRequestDTO(BaseModel):
    hub: HubInputDTO
    capacity: CapacityInputDTO


class ArchiveHubRequestDTO(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    archive_reason: str = Field(..., min_length=1)


class SuspendHubRequestDTO(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    reason: str = Field(..., min_length=1)


class HubSummaryDTO(HubDTO):
    archive_reason: Optional[str] = None
    updated_at: datetime


class HubResponseDTO(BaseModel):
    success: bool
    hub: Optional[HubSummaryDTO] = None
    error_code: Optional[str] = None
    message: str


class AdminAuditLogDTO(BaseModel):
    audit_id: int
    hub_id: int
    action: str
    actor_id: str
    details: str
    created_at: datetime


# ============================================================================
# UC3 — CONFIRM OR REJECT AN INCOMING ORDER DTOs (STRICT PII MASKING NFR-04)
# ============================================================================
class KitchenOrderDTO(BaseModel):
    """Queue summary card — never contains raw phone, passport, or street address."""

    order_id: int
    hub_id: int
    customer_type: CustomerTypeEnum
    order_status: OrderStatusEnum
    payment_method: PaymentMethodEnum
    payment_status: PaymentStatusEnum
    item_count: int
    final_total: Decimal
    created_at: datetime
    waiting_minutes: float
    sla_alert: bool
    rejection_reason: Optional[str] = None
    is_archived: bool = False


class KitchenOrderDetailDTO(BaseModel):
    """Masked preparation view strictly enforcing NFR-04."""

    order_id: int
    hub_id: int
    customer_type: CustomerTypeEnum
    masked_customer_name: str
    masked_phone: Optional[str] = None
    masked_passport: Optional[str] = None
    masked_location: str
    order_status: OrderStatusEnum
    payment_method: PaymentMethodEnum
    payment_status: PaymentStatusEnum
    preparation_lines: List[str]
    created_at: datetime
    waiting_minutes: float
    sla_alert: bool
    rejection_reason: Optional[str] = None


class RejectOrderRequestDTO(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    rejection_reason: str


class OrderDecisionDTO(BaseModel):
    success: bool
    order_id: int
    order_status: OrderStatusEnum
    payment_status: PaymentStatusEnum
    hub_id: int
    updated_hub_load: int
    hub_status: HubStatusEnum
    confirmed_at: Optional[datetime] = None
    rejected_at: Optional[datetime] = None
    rejection_reason: Optional[str] = None
    error_code: Optional[str] = None
    message: str


# ============================================================================
# UC4 — PRODUCE MANAGEMENT REPORTS DTOs
# ============================================================================
class ReportFilterInitDTO(BaseModel):
    hubs: List[HubDTO]
    report_types: List[str]


class ReportCriteriaDTO(BaseModel):
    report_type: ReportTypeEnum = ReportTypeEnum.COMPREHENSIVE
    start_date: date
    end_date: date
    hub_filter_id: Optional[int] = None


class HubBreakdownDTO(BaseModel):
    hub_id: int
    hub_name: str
    district: str
    operating_status: str
    delivered_orders: int
    rejected_orders: int
    net_sales_amount: Decimal
    utilization_pct: float


class ManagementReportDTO(BaseModel):
    report_id: str
    report_type: str
    start_date: date
    end_date: date
    hub_filter_id: Optional[int] = None
    report_state: ReportStateEnum
    total_orders_in_period: int
    total_delivered_orders: int
    total_confirmed_orders: int
    total_rejected_orders: int
    total_failed_deliveries: int
    gross_sales_amount: Decimal
    total_discount_amount: Decimal
    net_sales_amount: Decimal
    acceptance_rate_pct: float
    peak_utilization_pct: float
    delivery_success_rate_pct: float
    avg_fulfilment_minutes: float
    reconciliation_delta: Decimal
    hub_breakdown: List[HubBreakdownDTO] = Field(default_factory=list)
    status_counts: dict[str, int] = Field(default_factory=dict)
    query_latency_ms: float = 0.0
    generated_at: datetime
    notice: Optional[str] = None


class ReportAuditLogDTO(BaseModel):
    report_id: str
    report_type: str
    start_date: str
    end_date: str
    hub_filter_id: Optional[int]
    report_state: str
    total_delivered_orders: int
    net_sales_amount: Decimal
    generated_at: str
