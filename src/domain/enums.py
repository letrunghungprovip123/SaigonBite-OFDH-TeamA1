"""
Domain Enumerations for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)
Matches State Machines (Figures 2.5, 2.8, 2.11, 2.14) and Integrated DCD (Section 4.1).
"""

from enum import Enum


class CustomerTypeEnum(str, Enum):
    LOCAL = "LOCAL"
    TOURIST = "TOURIST"


class HubStatusEnum(str, Enum):
    ACTIVE = "Active"
    BUSY = "Busy"
    INACTIVE = "Inactive"
    ARCHIVED = "Archived"


class OrderStatusEnum(str, Enum):
    QUOTED = "Quoted"
    PENDING_PAYMENT = "PendingPayment"
    PENDING_KITCHEN = "PendingKitchen"
    PREPARING = "Preparing"
    READY_FOR_PICKUP = "ReadyForPickup"
    DISPATCHED = "Dispatched"
    DELIVERED = "Delivered"
    REJECTED = "Rejected"
    CANCELLED = "Cancelled"
    DELIVERY_FAILED = "DeliveryFailed"
    ARCHIVED = "Archived"


class PaymentMethodEnum(str, Enum):
    COD = "COD"
    ONLINE = "ONLINE"


class PaymentChannelEnum(str, Enum):
    CASH = "CASH"
    VNPAY = "VNPAY"
    MOMO = "MOMO"
    VISA = "VISA"
    MASTERCARD = "MASTERCARD"


class PaymentStatusEnum(str, Enum):
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    FAILED = "Failed"
    REFUND_PENDING = "RefundPending"


class ReportStateEnum(str, Enum):
    FILTER_SELECTION = "FilterSelection"
    VALIDATING_CRITERIA = "ValidatingCriteria"
    AGGREGATING_METRICS = "AggregatingMetrics"
    RENDERED = "Rendered"
    EMPTY_DATASET = "EmptyDataset"
    EXPORTED = "Exported"


class ReportTypeEnum(str, Enum):
    COMPREHENSIVE = "COMPREHENSIVE"
    SALES_SUMMARY = "SALES_SUMMARY"
    HUB_WORKLOAD = "HUB_WORKLOAD"
    DELIVERY_PERFORMANCE = "DELIVERY_PERFORMANCE"


# Allowed payment channels per customer type (Case Study & A-02/A-03)
ALLOWED_CHANNELS_BY_CUSTOMER: dict[CustomerTypeEnum, set[PaymentChannelEnum]] = {
    CustomerTypeEnum.LOCAL: {
        PaymentChannelEnum.CASH,
        PaymentChannelEnum.VNPAY,
        PaymentChannelEnum.MOMO,
    },
    CustomerTypeEnum.TOURIST: {
        PaymentChannelEnum.CASH,
        PaymentChannelEnum.VISA,
        PaymentChannelEnum.MASTERCARD,
    },
}

# Terminal order statuses eligible for archiving in UC3
ARCHIVABLE_ORDER_STATUSES: set[OrderStatusEnum] = {
    OrderStatusEnum.DELIVERED,
    OrderStatusEnum.REJECTED,
    OrderStatusEnum.CANCELLED,
    OrderStatusEnum.DELIVERY_FAILED,
}
