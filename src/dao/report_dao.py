"""
UC4 Data Access Object (ReportDAO) for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Responsibilities:
- High-performance indexed range queries over historical orders (NFR-02: 50,000 orders < 3.0s).
- Exact integer-scaled (xu = 1/100 VND) SQL aggregation converted back to Decimal (NFR-05: VND 0.00 delta).
- Full hub & kitchen capacity snapshots including Archived hubs for historical integrity.
- Persistence and retrieval of UC4 report_audit_logs.
"""

from __future__ import annotations

import sqlite3
from datetime import date, datetime, timedelta
from decimal import Decimal
from typing import Any, Optional

from src.dao.db import DatabaseManager, default_db
from src.domain.entities import Hub, KitchenCapacity, ManagementReport, Order, to_money
from src.domain.enums import (
    CustomerTypeEnum,
    HubStatusEnum,
    OrderStatusEnum,
    PaymentChannelEnum,
    PaymentMethodEnum,
    PaymentStatusEnum,
)
from src.dto.schemas import ReportAuditLogDTO

HUNDRED = Decimal("100")


def _parse_datetime(raw: Optional[str]) -> Optional[datetime]:
    """Parse an ISO-8601 datetime string from SQLite into a datetime object."""
    if not raw:
        return None
    try:
        return datetime.fromisoformat(raw)
    except ValueError:
        return datetime.strptime(raw[:19], "%Y-%m-%d %H:%M:%S")


def _xu_to_money(xu_value: Optional[int | float]) -> Decimal:
    """Convert exact integer xu (1/100 VND) from SQLite back to exact 2-dp Decimal."""
    if xu_value is None:
        return Decimal("0.00")
    return to_money(Decimal(int(xu_value)) / HUNDRED)


def _row_to_hub(row: sqlite3.Row) -> Hub:
    """Hydrate a Hub entity with its 1:1 KitchenCapacity composition."""
    capacity = KitchenCapacity(
        capacity_id=int(row["capacity_id"]) if row["capacity_id"] is not None else 0,
        hub_id=int(row["hub_id"]),
        max_concurrent_orders=(
            int(row["max_concurrent_orders"])
            if row["max_concurrent_orders"] is not None
            else 20
        ),
        busy_threshold=(
            int(row["busy_threshold"]) if row["busy_threshold"] is not None else 16
        ),
        active_orders_count=(
            int(row["active_orders_count"])
            if row["active_orders_count"] is not None
            else 0
        ),
        quiet_incentive_rate=(
            float(row["quiet_incentive_rate"])
            if row["quiet_incentive_rate"] is not None
            else 0.05
        ),
    )
    return Hub(
        hub_id=int(row["hub_id"]),
        hub_name=str(row["hub_name"]),
        district=str(row["district"]),
        address=str(row["address"]),
        latitude=float(row["latitude"]),
        longitude=float(row["longitude"]),
        max_radius_km=float(row["max_radius_km"]),
        operating_status=HubStatusEnum(row["operating_status"]),
        is_archived=bool(row["is_archived"]),
        archive_reason=row["archive_reason"],
        updated_at=_parse_datetime(row["updated_at"]) or datetime.now(),
        capacity=capacity,
    )


def _row_to_order(row: sqlite3.Row) -> Order:
    """Hydrate an Order entity with exact Decimal monetary columns."""
    return Order(
        order_id=int(row["order_id"]),
        customer_id=int(row["customer_id"]),
        customer_type=CustomerTypeEnum(row["customer_type"]),
        customer_name=str(row["customer_name"]),
        customer_phone=row["customer_phone"],
        customer_passport=row["customer_passport"],
        hotel_name=row["hotel_name"],
        room_number=row["room_number"],
        hub_id=int(row["hub_id"]),
        delivery_address=str(row["delivery_address"]),
        delivery_district=str(row["delivery_district"]),
        delivery_lat=float(row["delivery_lat"]),
        delivery_lng=float(row["delivery_lng"]),
        is_address_locked=bool(row["is_address_locked"]),
        distance_km=float(row["distance_km"]),
        subtotal_amount=to_money(row["subtotal_amount"]),
        delivery_fee=to_money(row["delivery_fee"]),
        quiet_discount=to_money(row["quiet_discount"]),
        voucher_code=row["voucher_code"],
        voucher_discount=to_money(row["voucher_discount"]),
        discount_amount=to_money(row["discount_amount"]),
        final_total=to_money(row["final_total"]),
        payment_method=PaymentMethodEnum(row["payment_method"]),
        payment_channel=PaymentChannelEnum(row["payment_channel"]),
        payment_status=PaymentStatusEnum(row["payment_status"]),
        order_status=OrderStatusEnum(row["order_status"]),
        rejection_reason=row["rejection_reason"],
        created_at=_parse_datetime(row["created_at"]) or datetime.now(),
        confirmed_at=_parse_datetime(row["confirmed_at"]),
        rejected_at=_parse_datetime(row["rejected_at"]),
        delivered_at=_parse_datetime(row["delivered_at"]),
        is_archived=bool(row["is_archived"]),
    )


class ReportDAO:
    """Data Access Object for UC4 Management Reporting & Analytics."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db

    @staticmethod
    def _date_bounds(start_date: date, end_date: date) -> tuple[str, str]:
        """
        Compute index-friendly half-open ISO range bounds [start, end + 1 day).
        Ensures SQLite uses idx_orders_created_hub_status without function wrappers.
        """
        start_bound = start_date.isoformat()
        end_bound = (end_date + timedelta(days=1)).isoformat()
        return start_bound, end_bound

    def query_orders_by_criteria(
        self,
        start_date: date,
        end_date: date,
        hub_id: Optional[int] = None,
    ) -> list[Order]:
        """Fetch raw Order entities within [start_date, end_date] using indexed range predicates."""
        start_bound, end_bound = self._date_bounds(start_date, end_date)
        params: list[Any] = [start_bound, end_bound]
        where_clauses = ["created_at >= ?", "created_at < ?"]
        if hub_id is not None:
            where_clauses.append("hub_id = ?")
            params.append(hub_id)

        sql = (
            "SELECT * FROM orders "
            f"WHERE {' AND '.join(where_clauses)} "
            "ORDER BY created_at ASC, order_id ASC;"
        )

        conn = self.db.get_connection()
        try:
            rows = conn.execute(sql, params).fetchall()
            return [_row_to_order(row) for row in rows]
        finally:
            conn.close()

    def query_aggregated_metrics(
        self,
        start_date: date,
        end_date: date,
        hub_id: Optional[int] = None,
    ) -> dict[str, Any]:
        """
        High-performance SQL aggregation for UC4 (NFR-02 & NFR-05).

        Aggregates monetary columns in SQLite using exact 64-bit integer xu
        (CAST(ROUND(col * 100) AS INTEGER)) and converts back to exact Decimal
        (to_money(Decimal(xu) / 100)) so 50,000+ rows finish in < 0.1s with
        guaranteed VND 0.00 reconciliation precision.
        """
        start_bound, end_bound = self._date_bounds(start_date, end_date)
        params: list[Any] = [start_bound, end_bound]
        where_clauses = ["created_at >= ?", "created_at < ?"]
        if hub_id is not None:
            where_clauses.append("hub_id = ?")
            params.append(hub_id)

        sql = f"""
            SELECT
                hub_id,
                order_status,
                COUNT(*) AS order_count,
                SUM(CASE WHEN confirmed_at IS NOT NULL THEN 1 ELSE 0 END) AS confirmed_count,
                SUM(
                    CASE WHEN order_status = 'Delivered'
                    THEN CAST(ROUND(subtotal_amount * 100) AS INTEGER)
                    ELSE 0 END
                ) AS delivered_subtotal_xu,
                SUM(
                    CASE WHEN order_status = 'Delivered'
                    THEN CAST(ROUND(delivery_fee * 100) AS INTEGER)
                    ELSE 0 END
                ) AS delivered_delivery_fee_xu,
                SUM(
                    CASE WHEN order_status = 'Delivered'
                    THEN CAST(ROUND(discount_amount * 100) AS INTEGER)
                    ELSE 0 END
                ) AS delivered_discount_xu,
                SUM(
                    CASE WHEN order_status = 'Delivered'
                    THEN CAST(ROUND(final_total * 100) AS INTEGER)
                    ELSE 0 END
                ) AS delivered_final_total_xu,
                SUM(
                    CASE WHEN order_status = 'Delivered'
                         AND created_at IS NOT NULL
                         AND delivered_at IS NOT NULL
                    THEN MAX(0.0, (julianday(delivered_at) - julianday(created_at)) * 1440.0)
                    ELSE 0.0 END
                ) AS total_fulfilment_minutes,
                SUM(
                    CASE WHEN order_status = 'Delivered'
                         AND created_at IS NOT NULL
                         AND delivered_at IS NOT NULL
                    THEN 1
                    ELSE 0 END
                ) AS fulfilment_duration_count
            FROM orders
            WHERE {' AND '.join(where_clauses)}
            GROUP BY hub_id, order_status;
        """

        conn = self.db.get_connection()
        try:
            rows = conn.execute(sql, params).fetchall()
        finally:
            conn.close()

        total_orders = 0
        total_delivered = 0
        total_confirmed = 0
        total_rejected = 0
        total_failed = 0

        subtotal_xu = 0
        delivery_fee_xu = 0
        discount_xu = 0
        final_total_xu = 0

        total_fulfilment_minutes = 0.0
        fulfilment_duration_count = 0

        status_counts: dict[str, int] = {}
        per_hub: dict[int, dict[str, Any]] = {}

        for row in rows:
            h_id = int(row["hub_id"])
            status = str(row["order_status"])
            cnt = int(row["order_count"] or 0)
            confirmed_cnt = int(row["confirmed_count"] or 0)

            total_orders += cnt
            total_confirmed += confirmed_cnt
            status_counts[status] = status_counts.get(status, 0) + cnt

            hub_entry = per_hub.setdefault(
                h_id,
                {
                    "delivered_orders": 0,
                    "rejected_orders": 0,
                    "net_sales_xu": 0,
                },
            )

            if status == OrderStatusEnum.DELIVERED.value:
                total_delivered += cnt
                row_sub_xu = int(row["delivered_subtotal_xu"] or 0)
                row_fee_xu = int(row["delivered_delivery_fee_xu"] or 0)
                row_disc_xu = int(row["delivered_discount_xu"] or 0)
                row_net_xu = int(row["delivered_final_total_xu"] or 0)

                subtotal_xu += row_sub_xu
                delivery_fee_xu += row_fee_xu
                discount_xu += row_disc_xu
                final_total_xu += row_net_xu

                total_fulfilment_minutes += float(row["total_fulfilment_minutes"] or 0.0)
                fulfilment_duration_count += int(row["fulfilment_duration_count"] or 0)

                hub_entry["delivered_orders"] += cnt
                hub_entry["net_sales_xu"] += row_net_xu
            elif status == OrderStatusEnum.REJECTED.value:
                total_rejected += cnt
                hub_entry["rejected_orders"] += cnt
            elif status == OrderStatusEnum.DELIVERY_FAILED.value:
                total_failed += cnt

        gross_sales_amount = _xu_to_money(subtotal_xu + delivery_fee_xu)
        total_discount_amount = _xu_to_money(discount_xu)
        net_sales_amount = _xu_to_money(final_total_xu)
        expected_net = to_money(gross_sales_amount - total_discount_amount)
        reconciliation_delta = to_money(abs(net_sales_amount - expected_net))

        avg_fulfilment_minutes = (
            round(total_fulfilment_minutes / fulfilment_duration_count, 2)
            if fulfilment_duration_count > 0
            else 0.0
        )

        per_hub_decimal: dict[int, dict[str, Any]] = {
            h_id: {
                "delivered_orders": entry["delivered_orders"],
                "rejected_orders": entry["rejected_orders"],
                "net_sales_amount": _xu_to_money(entry["net_sales_xu"]),
            }
            for h_id, entry in per_hub.items()
        }

        return {
            "total_orders_in_period": total_orders,
            "total_delivered_orders": total_delivered,
            "total_confirmed_orders": total_confirmed,
            "total_rejected_orders": total_rejected,
            "total_failed_deliveries": total_failed,
            "gross_sales_amount": gross_sales_amount,
            "total_discount_amount": total_discount_amount,
            "net_sales_amount": net_sales_amount,
            "reconciliation_delta": reconciliation_delta,
            "avg_fulfilment_minutes": avg_fulfilment_minutes,
            "status_counts": status_counts,
            "per_hub": per_hub_decimal,
        }

    def hub_exists(self, hub_id: int) -> bool:
        """Return True if a Hub with `hub_id` exists (Active, Busy, Inactive, or Archived)."""
        conn = self.db.get_connection()
        try:
            row = conn.execute(
                "SELECT 1 FROM hubs WHERE hub_id = ? LIMIT 1;",
                (hub_id,),
            ).fetchone()
            return row is not None
        finally:
            conn.close()

    def find_all_active_and_archived_hubs(self) -> list[Hub]:
        """Return ALL hubs (including Archived) joined with kitchen_capacity for UC4."""
        return self.query_hub_workload_snapshot(hub_id=None)

    def query_hub_workload_snapshot(
        self, hub_id: Optional[int] = None
    ) -> list[Hub]:
        """Return hub workload snapshots joined with kitchen_capacity (optionally filtered)."""
        sql = """
            SELECT
                h.hub_id,
                h.hub_name,
                h.district,
                h.address,
                h.latitude,
                h.longitude,
                h.max_radius_km,
                h.operating_status,
                h.is_archived,
                h.archive_reason,
                h.updated_at,
                kc.capacity_id,
                kc.max_concurrent_orders,
                kc.busy_threshold,
                kc.active_orders_count,
                kc.quiet_incentive_rate
            FROM hubs h
            LEFT JOIN kitchen_capacity kc ON h.hub_id = kc.hub_id
        """
        params: list[Any] = []
        if hub_id is not None:
            sql += " WHERE h.hub_id = ?"
            params.append(hub_id)
        sql += " ORDER BY h.hub_id ASC;"

        conn = self.db.get_connection()
        try:
            rows = conn.execute(sql, params).fetchall()
            return [_row_to_hub(row) for row in rows]
        finally:
            conn.close()

    def save_report_audit_log(self, report: ManagementReport) -> bool:
        """Persist a Rendered or EmptyDataset report execution into report_audit_logs."""
        sql = """
            INSERT INTO report_audit_logs (
                report_id,
                report_type,
                start_date,
                end_date,
                hub_filter_id,
                report_state,
                total_delivered_orders,
                gross_sales_amount,
                net_sales_amount,
                acceptance_rate_pct,
                peak_utilization_pct,
                delivery_success_rate_pct,
                generated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        params = (
            report.report_id,
            report.report_type,
            report.start_date.isoformat(),
            report.end_date.isoformat(),
            report.hub_filter_id,
            report.report_state.value,
            int(report.total_delivered_orders),
            str(to_money(report.gross_sales_amount)),
            str(to_money(report.net_sales_amount)),
            float(report.acceptance_rate_pct),
            float(report.peak_utilization_pct),
            float(report.delivery_success_rate_pct),
            report.generated_at.isoformat(timespec="seconds"),
        )
        with self.db.transaction() as conn:
            cursor = conn.execute(sql, params)
            return cursor.rowcount == 1

    def update_report_state(self, report_id: str, new_state: str) -> bool:
        """Update report_state in report_audit_logs (e.g., Rendered -> Exported)."""
        sql = "UPDATE report_audit_logs SET report_state = ? WHERE report_id = ?;"
        with self.db.transaction() as conn:
            cursor = conn.execute(sql, (new_state, report_id))
            return cursor.rowcount > 0

    def get_report_audit_logs(self, limit: int = 30) -> list[ReportAuditLogDTO]:
        """Return recent UC4 report audit logs ordered newest first."""
        sql = """
            SELECT
                report_id,
                report_type,
                start_date,
                end_date,
                hub_filter_id,
                report_state,
                total_delivered_orders,
                net_sales_amount,
                generated_at
            FROM report_audit_logs
            ORDER BY generated_at DESC, rowid DESC
            LIMIT ?;
        """
        conn = self.db.get_connection()
        try:
            rows = conn.execute(sql, (limit,)).fetchall()
            return [
                ReportAuditLogDTO(
                    report_id=str(row["report_id"]),
                    report_type=str(row["report_type"]),
                    start_date=str(row["start_date"]),
                    end_date=str(row["end_date"]),
                    hub_filter_id=(
                        int(row["hub_filter_id"])
                        if row["hub_filter_id"] is not None
                        else None
                    ),
                    report_state=str(row["report_state"]),
                    total_delivered_orders=int(row["total_delivered_orders"]),
                    net_sales_amount=to_money(row["net_sales_amount"]),
                    generated_at=str(row["generated_at"]),
                )
                for row in rows
            ]
        finally:
            conn.close()

    def get_report_audit_by_id(self, report_id: str) -> Optional[dict[str, Any]]:
        """Retrieve a single report_audit_logs record by report_id."""
        sql = "SELECT * FROM report_audit_logs WHERE report_id = ?;"
        conn = self.db.get_connection()
        try:
            row = conn.execute(sql, (report_id,)).fetchone()
            return dict(row) if row is not None else None
        finally:
            conn.close()
