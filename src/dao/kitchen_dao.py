"""
Data Access Object for UC3 — Confirm or Reject an Incoming Order.
SaigonBite OFDH (Team A1) — Author: Le Trung Hung (522H0032)

All transactional writes accept an open `sqlite3.Connection` managed by
`DatabaseManager.transaction()` to strictly satisfy NFR-03 atomicity.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime
from typing import Optional

from src.dao.db import DatabaseManager, default_db
from src.domain.entities import Hub, KitchenCapacity, Order, OrderLine, to_money
from src.domain.enums import (
    CustomerTypeEnum,
    HubStatusEnum,
    OrderStatusEnum,
    PaymentChannelEnum,
    PaymentMethodEnum,
    PaymentStatusEnum,
)


def _parse_dt(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    return datetime.fromisoformat(value)


def _format_dt(value: Optional[datetime]) -> Optional[str]:
    if value is None:
        return None
    return value.isoformat(timespec="seconds")


class KitchenDAO:
    """SQLite persistence layer for Kitchen Staff operations (UC3)."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db

    @staticmethod
    def _row_to_order(row: sqlite3.Row) -> Order:
        return Order(
            order_id=int(row["order_id"]),
            customer_id=int(row["customer_id"]),
            customer_type=CustomerTypeEnum(row["customer_type"]),
            customer_name=row["customer_name"],
            customer_phone=row["customer_phone"],
            customer_passport=row["customer_passport"],
            hotel_name=row["hotel_name"],
            room_number=row["room_number"],
            hub_id=int(row["hub_id"]),
            delivery_address=row["delivery_address"],
            delivery_district=row["delivery_district"],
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
            created_at=_parse_dt(row["created_at"]) or datetime.now(),
            confirmed_at=_parse_dt(row["confirmed_at"]),
            rejected_at=_parse_dt(row["rejected_at"]),
            delivered_at=_parse_dt(row["delivered_at"]),
            is_archived=bool(row["is_archived"]),
        )

    @staticmethod
    def _row_to_order_line(row: sqlite3.Row) -> OrderLine:
        return OrderLine(
            order_line_id=int(row["order_line_id"]),
            order_id=int(row["order_id"]),
            menu_item_id=int(row["menu_item_id"]),
            item_name=row["item_name"],
            quantity=int(row["quantity"]),
            unit_price=to_money(row["unit_price"]),
            line_total=to_money(row["line_total"]),
            item_notes=row["item_notes"] or "",
        )

    @staticmethod
    def _row_to_hub(row: sqlite3.Row) -> Hub:
        capacity = KitchenCapacity(
            capacity_id=int(row["capacity_id"]),
            hub_id=int(row["hub_id"]),
            max_concurrent_orders=int(row["max_concurrent_orders"]),
            busy_threshold=int(row["busy_threshold"]),
            active_orders_count=int(row["active_orders_count"]),
            quiet_incentive_rate=float(row["quiet_incentive_rate"]),
        )
        return Hub(
            hub_id=int(row["hub_id"]),
            hub_name=row["hub_name"],
            district=row["district"],
            address=row["address"],
            latitude=float(row["latitude"]),
            longitude=float(row["longitude"]),
            max_radius_km=float(row["max_radius_km"]),
            operating_status=HubStatusEnum(row["operating_status"]),
            is_archived=bool(row["is_archived"]),
            archive_reason=row["archive_reason"],
            updated_at=_parse_dt(row["updated_at"]) or datetime.now(),
            capacity=capacity,
        )

    def find_orders_by_hub(
        self, hub_id: int, include_terminal: bool = True
    ) -> list[tuple[Order, int]]:
        """
        Return `(Order, item_count)` for a hub's active shift queue.
        Strictly excludes `Quoted`, `PendingPayment`, and archived orders (`is_archived = 1`).
        """
        if include_terminal:
            allowed_statuses = (
                OrderStatusEnum.PENDING_KITCHEN.value,
                OrderStatusEnum.PREPARING.value,
                OrderStatusEnum.READY_FOR_PICKUP.value,
                OrderStatusEnum.DISPATCHED.value,
                OrderStatusEnum.DELIVERED.value,
                OrderStatusEnum.REJECTED.value,
                OrderStatusEnum.CANCELLED.value,
                OrderStatusEnum.DELIVERY_FAILED.value,
            )
        else:
            allowed_statuses = (
                OrderStatusEnum.PENDING_KITCHEN.value,
                OrderStatusEnum.PREPARING.value,
            )

        placeholders = ", ".join("?" for _ in allowed_statuses)
        sql = f"""
            SELECT
                o.*,
                COALESCE(SUM(ol.quantity), 0) AS item_count
            FROM orders o
            LEFT JOIN order_lines ol ON ol.order_id = o.order_id
            WHERE o.hub_id = ?
              AND o.is_archived = 0
              AND o.order_status IN ({placeholders})
            GROUP BY o.order_id
            ORDER BY
                CASE o.order_status
                    WHEN 'PendingKitchen' THEN 1
                    WHEN 'Preparing' THEN 2
                    WHEN 'ReadyForPickup' THEN 3
                    WHEN 'Dispatched' THEN 4
                    WHEN 'Rejected' THEN 5
                    WHEN 'Delivered' THEN 6
                    WHEN 'DeliveryFailed' THEN 7
                    WHEN 'Cancelled' THEN 8
                    ELSE 9
                END ASC,
                o.created_at ASC
        """
        conn = self.db.get_connection()
        try:
            rows = conn.execute(sql, (hub_id, *allowed_statuses)).fetchall()
            return [(self._row_to_order(r), int(r["item_count"])) for r in rows]
        finally:
            conn.close()

    def find_order_with_lines(
        self, order_id: int, conn: Optional[sqlite3.Connection] = None
    ) -> Optional[Order]:
        """Load an `Order` together with its `OrderLine` list."""
        owns_conn = conn is None
        active_conn = conn if conn is not None else self.db.get_connection()
        try:
            row = active_conn.execute(
                "SELECT * FROM orders WHERE order_id = ?;", (order_id,)
            ).fetchone()
            if row is None:
                return None
            order = self._row_to_order(row)
            line_rows = active_conn.execute(
                "SELECT * FROM order_lines WHERE order_id = ? ORDER BY order_line_id ASC;",
                (order_id,),
            ).fetchall()
            order.order_lines = [self._row_to_order_line(lr) for lr in line_rows]
            return order
        finally:
            if owns_conn:
                active_conn.close()

    def find_hub_by_id(
        self, hub_id: int, conn: Optional[sqlite3.Connection] = None
    ) -> Optional[Hub]:
        """Load a `Hub` joined with its 1:1 `KitchenCapacity`."""
        owns_conn = conn is None
        active_conn = conn if conn is not None else self.db.get_connection()
        try:
            row = active_conn.execute(
                """
                SELECT
                    h.hub_id, h.hub_name, h.district, h.address,
                    h.latitude, h.longitude, h.max_radius_km,
                    h.operating_status, h.is_archived, h.archive_reason, h.updated_at,
                    kc.capacity_id, kc.max_concurrent_orders, kc.busy_threshold,
                    kc.active_orders_count, kc.quiet_incentive_rate
                FROM hubs h
                JOIN kitchen_capacity kc ON kc.hub_id = h.hub_id
                WHERE h.hub_id = ?;
                """,
                (hub_id,),
            ).fetchone()
            if row is None:
                return None
            return self._row_to_hub(row)
        finally:
            if owns_conn:
                active_conn.close()

    def update_kitchen_decision(
        self, order: Order, conn: sqlite3.Connection
    ) -> bool:
        """Persist kitchen confirm/reject state transition on the caller's transaction connection."""
        cur = conn.execute(
            """
            UPDATE orders
            SET order_status = ?,
                payment_status = ?,
                rejection_reason = ?,
                confirmed_at = ?,
                rejected_at = ?
            WHERE order_id = ?;
            """,
            (
                order.order_status.value,
                order.payment_status.value,
                order.rejection_reason,
                _format_dt(order.confirmed_at),
                _format_dt(order.rejected_at),
                order.order_id,
            ),
        )
        return cur.rowcount > 0

    def update_payment_refund_pending(
        self, order_id: int, conn: sqlite3.Connection
    ) -> None:
        """Flag confirmed online payment transaction as `RefundPending` upon kitchen rejection."""
        now_iso = datetime.now().isoformat(timespec="seconds")
        conn.execute(
            """
            UPDATE payment_transactions
            SET payment_status = 'RefundPending',
                updated_at = ?
            WHERE order_id = ?
              AND payment_status = 'Confirmed';
            """,
            (now_iso, order_id),
        )

    def update_hub_load_and_status(
        self,
        hub_id: int,
        active_load: int,
        operating_status: str,
        updated_at: str,
        conn: sqlite3.Connection,
    ) -> bool:
        """Atomically update `kitchen_capacity.active_orders_count` and `hubs.operating_status`."""
        cap_cur = conn.execute(
            """
            UPDATE kitchen_capacity
            SET active_orders_count = ?
            WHERE hub_id = ?;
            """,
            (active_load, hub_id),
        )
        hub_cur = conn.execute(
            """
            UPDATE hubs
            SET operating_status = ?,
                updated_at = ?
            WHERE hub_id = ?;
            """,
            (operating_status, updated_at, hub_id),
        )
        return cap_cur.rowcount > 0 and hub_cur.rowcount > 0

    def archive_order_record(
        self, order_id: int, conn: sqlite3.Connection
    ) -> bool:
        """Archive a terminal order so it leaves the active shift view while preserving history."""
        cur = conn.execute(
            """
            UPDATE orders
            SET is_archived = 1,
                order_status = 'Archived'
            WHERE order_id = ?;
            """,
            (order_id,),
        )
        return cur.rowcount > 0

    def update_order_created_at(
        self, order_id: int, new_created_at: str
    ) -> bool:
        """Demo helper: age `created_at` to trigger Assumption A-06 5-min SLA alert."""
        with self.db.transaction() as conn:
            cur = conn.execute(
                """
                UPDATE orders
                SET created_at = ?
                WHERE order_id = ?;
                """,
                (new_created_at, order_id),
            )
            return cur.rowcount > 0

    def update_fulfilment_outcome(
        self,
        order_id: int,
        new_status: str,
        payment_status: str,
        delivered_at: Optional[str],
        conn: sqlite3.Connection,
    ) -> bool:
        """Persist Fulfilment Simulator outcome (`Delivered` or `DeliveryFailed`) on `conn`."""
        cur = conn.execute(
            """
            UPDATE orders
            SET order_status = ?,
                payment_status = ?,
                delivered_at = ?
            WHERE order_id = ?;
            """,
            (new_status, payment_status, delivered_at, order_id),
        )
        now_iso = datetime.now().isoformat(timespec="seconds")
        conn.execute(
            """
            UPDATE payment_transactions
            SET payment_status = ?,
                updated_at = ?
            WHERE order_id = ?
              AND payment_method = 'COD'
              AND payment_status = 'Pending';
            """,
            (payment_status, now_iso, order_id),
        )
        return cur.rowcount > 0
