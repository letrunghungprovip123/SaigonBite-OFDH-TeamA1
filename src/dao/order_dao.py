"""
Order Data Access Object (DAO) for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Self-contained SQLite DAO supporting UC1 (Place an Order) and catalog menu lookups.
Preserves exact Decimal monetary precision (NFR-05) and supports external atomic
SQLite transactions via optional `conn` parameters.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime
from typing import Optional

from src.dao.db import DatabaseManager, default_db
from src.dao.payment_dao import PaymentDAO
from src.domain.entities import (
    Hub,
    KitchenCapacity,
    MenuItem,
    Order,
    OrderLine,
    PaymentTransaction,
    to_money,
)
from src.domain.enums import (
    CustomerTypeEnum,
    HubStatusEnum,
    OrderStatusEnum,
    PaymentChannelEnum,
    PaymentMethodEnum,
    PaymentStatusEnum,
)
from src.dto.schemas import MenuItemDTO


class OrderDAO:
    """Self-contained SQLite DAO for UC1 Order persistence and Hub/Menu reads."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db

    # ------------------------------------------------------------------
    # Row mappers
    # ------------------------------------------------------------------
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
            hub_name=str(row["hub_name"]),
            district=str(row["district"]),
            address=str(row["address"]),
            latitude=float(row["latitude"]),
            longitude=float(row["longitude"]),
            max_radius_km=float(row["max_radius_km"]),
            operating_status=HubStatusEnum(row["operating_status"]),
            is_archived=bool(row["is_archived"]),
            archive_reason=row["archive_reason"],
            updated_at=datetime.fromisoformat(row["updated_at"]),
            capacity=capacity,
        )

    @staticmethod
    def _row_to_order_line(row: sqlite3.Row) -> OrderLine:
        return OrderLine(
            order_line_id=int(row["order_line_id"]),
            order_id=int(row["order_id"]),
            menu_item_id=int(row["menu_item_id"]),
            item_name=str(row["item_name"]),
            quantity=int(row["quantity"]),
            unit_price=to_money(row["unit_price"]),
            line_total=to_money(row["line_total"]),
            item_notes=str(row["item_notes"] or ""),
        )

    @staticmethod
    def _row_to_order(row: sqlite3.Row, lines: list[OrderLine]) -> Order:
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
            created_at=datetime.fromisoformat(row["created_at"]),
            confirmed_at=(
                datetime.fromisoformat(row["confirmed_at"])
                if row["confirmed_at"]
                else None
            ),
            rejected_at=(
                datetime.fromisoformat(row["rejected_at"])
                if row["rejected_at"]
                else None
            ),
            delivered_at=(
                datetime.fromisoformat(row["delivered_at"])
                if row["delivered_at"]
                else None
            ),
            is_archived=bool(row["is_archived"]),
            order_lines=lines,
        )

    # ------------------------------------------------------------------
    # Hub & Menu reference queries (self-contained)
    # ------------------------------------------------------------------
    def find_hub_by_id(
        self, hub_id: int, conn: Optional[sqlite3.Connection] = None
    ) -> Optional[Hub]:
        """Load a Hub with its 1:1 KitchenCapacity (optionally reusing an active transaction)."""
        sql = """
            SELECT h.hub_id, h.hub_name, h.district, h.address,
                   h.latitude, h.longitude, h.max_radius_km,
                   h.operating_status, h.is_archived, h.archive_reason, h.updated_at,
                   kc.capacity_id, kc.max_concurrent_orders, kc.busy_threshold,
                   kc.active_orders_count, kc.quiet_incentive_rate
            FROM hubs h
            INNER JOIN kitchen_capacity kc ON kc.hub_id = h.hub_id
            WHERE h.hub_id = ?;
        """
        if conn is not None:
            row = conn.execute(sql, (hub_id,)).fetchone()
            return self._row_to_hub(row) if row is not None else None

        own_conn = self.db.get_connection()
        try:
            row = own_conn.execute(sql, (hub_id,)).fetchone()
            return self._row_to_hub(row) if row is not None else None
        finally:
            own_conn.close()

    def find_alternative_quiet_hubs(
        self, delivery_lat: float, delivery_lng: float, exclude_hub_id: int
    ) -> list[tuple[Hub, float]]:
        """
        Find all non-archived Active hubs (excluding `exclude_hub_id`) that are
        accepting orders and within their `max_radius_km` of the delivery coordinates.
        Sorted with quiet kitchens first, then nearest distance.
        """
        conn = self.db.get_connection()
        try:
            rows = conn.execute(
                """
                SELECT h.hub_id, h.hub_name, h.district, h.address,
                       h.latitude, h.longitude, h.max_radius_km,
                       h.operating_status, h.is_archived, h.archive_reason, h.updated_at,
                       kc.capacity_id, kc.max_concurrent_orders, kc.busy_threshold,
                       kc.active_orders_count, kc.quiet_incentive_rate
                FROM hubs h
                INNER JOIN kitchen_capacity kc ON kc.hub_id = h.hub_id
                WHERE h.is_archived = 0
                  AND h.operating_status = 'Active'
                  AND h.hub_id != ?;
                """,
                (exclude_hub_id,),
            ).fetchall()

            candidates: list[tuple[Hub, float]] = []
            for row in rows:
                hub = self._row_to_hub(row)
                if not hub.capacity.is_accepting_orders():
                    continue
                distance_km = hub.calculate_distance_km(delivery_lat, delivery_lng)
                if distance_km <= hub.max_radius_km:
                    candidates.append((hub, distance_km))

            candidates.sort(
                key=lambda pair: (not pair[0].capacity.is_quiet_kitchen(), pair[1])
            )
            return candidates
        finally:
            conn.close()

    def get_hub_menu(self, hub_id: int) -> list[MenuItemDTO]:
        """List all Virtual Brand menu items along with their availability at `hub_id`."""
        conn = self.db.get_connection()
        try:
            rows = conn.execute(
                """
                SELECT mi.menu_item_id, mi.brand_id,
                       vb.brand_name_vi, vb.brand_name_en, vb.cuisine_tag,
                       mi.item_name_vi, mi.item_name_en,
                       mi.description_vi, mi.description_en,
                       mi.unit_price,
                       COALESCE(hma.is_available, 1) AS is_available
                FROM hubs h
                CROSS JOIN menu_items mi
                INNER JOIN virtual_brands vb ON vb.brand_id = mi.brand_id
                LEFT JOIN hub_menu_availability hma
                       ON hma.hub_id = h.hub_id AND hma.menu_item_id = mi.menu_item_id
                WHERE h.hub_id = ?
                ORDER BY mi.brand_id ASC, mi.menu_item_id ASC;
                """,
                (hub_id,),
            ).fetchall()
            return [
                MenuItemDTO(
                    menu_item_id=int(row["menu_item_id"]),
                    brand_id=int(row["brand_id"]),
                    brand_name_vi=str(row["brand_name_vi"]),
                    brand_name_en=str(row["brand_name_en"]),
                    cuisine_tag=str(row["cuisine_tag"]),
                    item_name_vi=str(row["item_name_vi"]),
                    item_name_en=str(row["item_name_en"]),
                    description_vi=str(row["description_vi"] or ""),
                    description_en=str(row["description_en"] or ""),
                    unit_price=to_money(row["unit_price"]),
                    is_available=bool(row["is_available"]),
                )
                for row in rows
            ]
        finally:
            conn.close()

    def get_menu_items_for_hub(
        self, hub_id: int, item_ids: list[int]
    ) -> dict[int, MenuItem]:
        """Fetch requested MenuItems with their availability status at `hub_id`."""
        unique_ids = list(dict.fromkeys(item_ids))
        if not unique_ids:
            return {}

        placeholders = ", ".join("?" for _ in unique_ids)
        conn = self.db.get_connection()
        try:
            rows = conn.execute(
                f"""
                SELECT mi.menu_item_id, mi.brand_id,
                       mi.item_name_vi, mi.item_name_en,
                       mi.description_vi, mi.description_en,
                       mi.unit_price,
                       COALESCE(hma.is_available, 1) AS is_available
                FROM menu_items mi
                LEFT JOIN hub_menu_availability hma
                       ON hma.menu_item_id = mi.menu_item_id AND hma.hub_id = ?
                WHERE mi.menu_item_id IN ({placeholders});
                """,
                [hub_id, *unique_ids],
            ).fetchall()
            return {
                int(row["menu_item_id"]): MenuItem(
                    menu_item_id=int(row["menu_item_id"]),
                    brand_id=int(row["brand_id"]),
                    item_name_vi=str(row["item_name_vi"]),
                    item_name_en=str(row["item_name_en"]),
                    description_vi=str(row["description_vi"] or ""),
                    description_en=str(row["description_en"] or ""),
                    unit_price=to_money(row["unit_price"]),
                    is_available=bool(row["is_available"]),
                )
                for row in rows
            }
        finally:
            conn.close()

    # ------------------------------------------------------------------
    # Order CRUD
    # ------------------------------------------------------------------
    def insert_order(
        self, order: Order, conn: Optional[sqlite3.Connection] = None
    ) -> int:
        """Persist a new Order row and return its generated `order_id`."""
        sql = """
            INSERT INTO orders (
                customer_id, customer_type, customer_name, customer_phone,
                customer_passport, hotel_name, room_number, hub_id,
                delivery_address, delivery_district, delivery_lat, delivery_lng,
                is_address_locked, distance_km, subtotal_amount, delivery_fee,
                quiet_discount, voucher_code, voucher_discount, discount_amount,
                final_total, payment_method, payment_channel, payment_status,
                order_status, rejection_reason, created_at, confirmed_at,
                rejected_at, delivered_at, is_archived
            ) VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?, ?
            );
        """
        params = (
            order.customer_id,
            order.customer_type.value,
            order.customer_name,
            order.customer_phone,
            order.customer_passport,
            order.hotel_name,
            order.room_number,
            order.hub_id,
            order.delivery_address,
            order.delivery_district,
            order.delivery_lat,
            order.delivery_lng,
            int(order.is_address_locked),
            order.distance_km,
            str(to_money(order.subtotal_amount)),
            str(to_money(order.delivery_fee)),
            str(to_money(order.quiet_discount)),
            order.voucher_code,
            str(to_money(order.voucher_discount)),
            str(to_money(order.discount_amount)),
            str(to_money(order.final_total)),
            order.payment_method.value,
            order.payment_channel.value,
            order.payment_status.value,
            order.order_status.value,
            order.rejection_reason,
            order.created_at.isoformat(),
            order.confirmed_at.isoformat() if order.confirmed_at else None,
            order.rejected_at.isoformat() if order.rejected_at else None,
            order.delivered_at.isoformat() if order.delivered_at else None,
            int(order.is_archived),
        )
        if conn is not None:
            cur = conn.execute(sql, params)
            order.order_id = int(cur.lastrowid)
            return order.order_id

        with self.db.transaction() as own_conn:
            cur = own_conn.execute(sql, params)
            order.order_id = int(cur.lastrowid)
            return order.order_id

    def insert_order_lines(
        self,
        order_id: int,
        lines: list[OrderLine],
        conn: Optional[sqlite3.Connection] = None,
    ) -> int:
        """Persist OrderLine items for `order_id` and return the inserted count."""
        sql = """
            INSERT INTO order_lines (
                order_id, menu_item_id, item_name, quantity,
                unit_price, line_total, item_notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?);
        """

        def _exec(active_conn: sqlite3.Connection) -> int:
            for line in lines:
                line.order_id = order_id
                cur = active_conn.execute(
                    sql,
                    (
                        order_id,
                        line.menu_item_id,
                        line.item_name,
                        line.quantity,
                        str(to_money(line.unit_price)),
                        str(to_money(line.line_total)),
                        line.item_notes,
                    ),
                )
                line.order_line_id = int(cur.lastrowid)
            return len(lines)

        if conn is not None:
            return _exec(conn)

        with self.db.transaction() as own_conn:
            return _exec(own_conn)

    def find_order_by_id(
        self, order_id: int, conn: Optional[sqlite3.Connection] = None
    ) -> Optional[Order]:
        """Load an Order aggregate along with its OrderLines (optionally reusing an active transaction)."""
        def _query(active_conn: sqlite3.Connection) -> Optional[Order]:
            row = active_conn.execute(
                "SELECT * FROM orders WHERE order_id = ?;",
                (order_id,),
            ).fetchone()
            if row is None:
                return None

            line_rows = active_conn.execute(
                """
                SELECT order_line_id, order_id, menu_item_id, item_name,
                       quantity, unit_price, line_total, item_notes
                FROM order_lines
                WHERE order_id = ?
                ORDER BY order_line_id ASC;
                """,
                (order_id,),
            ).fetchall()
            lines = [self._row_to_order_line(lr) for lr in line_rows]
            return self._row_to_order(row, lines)

        if conn is not None:
            return _query(conn)

        own_conn = self.db.get_connection()
        try:
            return _query(own_conn)
        finally:
            own_conn.close()

    def update_order_voucher(
        self, order: Order, conn: Optional[sqlite3.Connection] = None
    ) -> bool:
        """Persist voucher code and recalculated discount/final totals."""
        sql = """
            UPDATE orders
            SET voucher_code = ?,
                voucher_discount = ?,
                discount_amount = ?,
                final_total = ?
            WHERE order_id = ?;
        """
        params = (
            order.voucher_code,
            str(to_money(order.voucher_discount)),
            str(to_money(order.discount_amount)),
            str(to_money(order.final_total)),
            order.order_id,
        )
        if conn is not None:
            cur = conn.execute(sql, params)
            return cur.rowcount > 0

        with self.db.transaction() as own_conn:
            cur = own_conn.execute(sql, params)
            return cur.rowcount > 0

    def update_order_submission(
        self, order: Order, conn: Optional[sqlite3.Connection] = None
    ) -> bool:
        """Persist address lock, payment selection, payment status, and order status."""
        sql = """
            UPDATE orders
            SET is_address_locked = ?,
                payment_method = ?,
                payment_channel = ?,
                payment_status = ?,
                order_status = ?
            WHERE order_id = ?;
        """
        params = (
            int(order.is_address_locked),
            order.payment_method.value,
            order.payment_channel.value,
            order.payment_status.value,
            order.order_status.value,
            order.order_id,
        )
        if conn is not None:
            cur = conn.execute(sql, params)
            return cur.rowcount > 0

        with self.db.transaction() as own_conn:
            cur = own_conn.execute(sql, params)
            return cur.rowcount > 0

    def update_order_status(
        self,
        order_id: int,
        order_status: str | OrderStatusEnum,
        payment_status: Optional[str | PaymentStatusEnum] = None,
        conn: Optional[sqlite3.Connection] = None,
    ) -> bool:
        """Update order status (and optionally payment status)."""
        status_val = (
            order_status.value
            if isinstance(order_status, OrderStatusEnum)
            else str(order_status)
        )
        if payment_status is not None:
            pay_val = (
                payment_status.value
                if isinstance(payment_status, PaymentStatusEnum)
                else str(payment_status)
            )
            sql = """
                UPDATE orders
                SET order_status = ?, payment_status = ?
                WHERE order_id = ?;
            """
            params = (status_val, pay_val, order_id)
        else:
            sql = "UPDATE orders SET order_status = ? WHERE order_id = ?;"
            params = (status_val, order_id)

        if conn is not None:
            cur = conn.execute(sql, params)
            return cur.rowcount > 0

        with self.db.transaction() as own_conn:
            cur = own_conn.execute(sql, params)
            return cur.rowcount > 0

    def find_pending_payment_orders(
        self,
    ) -> list[tuple[Order, Optional[PaymentTransaction], str]]:
        """Return all active orders in `PendingPayment` along with latest tx and hub_name."""
        conn = self.db.get_connection()
        try:
            order_rows = conn.execute(
                """
                SELECT o.*, h.hub_name
                FROM orders o
                INNER JOIN hubs h ON h.hub_id = o.hub_id
                WHERE o.order_status = 'PendingPayment'
                  AND o.is_archived = 0
                ORDER BY o.order_id DESC;
                """
            ).fetchall()

            results: list[tuple[Order, Optional[PaymentTransaction], str]] = []
            for row in order_rows:
                oid = int(row["order_id"])
                line_rows = conn.execute(
                    """
                    SELECT order_line_id, order_id, menu_item_id, item_name,
                           quantity, unit_price, line_total, item_notes
                    FROM order_lines
                    WHERE order_id = ?
                    ORDER BY order_line_id ASC;
                    """,
                    (oid,),
                ).fetchall()
                lines = [self._row_to_order_line(lr) for lr in line_rows]
                order = self._row_to_order(row, lines)

                tx_row = conn.execute(
                    """
                    SELECT transaction_id, order_id, payment_method, payment_channel,
                           amount, gateway_ref, payment_status, retry_deadline,
                           created_at, updated_at
                    FROM payment_transactions
                    WHERE order_id = ?
                    ORDER BY transaction_id DESC
                    LIMIT 1;
                    """,
                    (oid,),
                ).fetchone()
                tx = PaymentDAO._row_to_transaction(tx_row) if tx_row else None
                results.append((order, tx, str(row["hub_name"])))
            return results
        finally:
            conn.close()
