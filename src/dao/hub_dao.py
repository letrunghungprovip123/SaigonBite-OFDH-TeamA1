"""
Data Access Object (DAO) for UC2 — Manage Hubs & Kitchen Capacity.
SaigonBite OFDH (Team A1) — Author: Le Trung Hung (522H0032).

Uses parameterized raw SQLite queries and explicit atomic transactions
via DatabaseManager to guarantee consistency across hubs, kitchen_capacity,
and admin_audit_logs.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime
from typing import Optional

from src.dao.db import DatabaseManager, default_db
from src.domain.entities import Hub, KitchenCapacity
from src.domain.enums import HubStatusEnum

DEFAULT_ADMIN_ACTOR = "ADMIN-522H0032"

_SELECT_HUB_JOIN = """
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
INNER JOIN kitchen_capacity kc ON h.hub_id = kc.hub_id
"""


class HubDAO:
    """SQLite persistence layer for Hub, KitchenCapacity, and AdminAuditLog."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db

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
            operating_status=HubStatusEnum(str(row["operating_status"])),
            is_archived=bool(row["is_archived"]),
            archive_reason=row["archive_reason"],
            updated_at=datetime.fromisoformat(str(row["updated_at"])),
            capacity=capacity,
        )

    def find_all_hubs(self, status_filter: str = "ALL") -> list[Hub]:
        """Return all hubs joined with kitchen_capacity, optionally filtered by operating_status."""
        cleaned = (status_filter or "").strip()
        conn = self.db.get_connection()
        try:
            if not cleaned or cleaned.upper() == "ALL":
                rows = conn.execute(
                    f"{_SELECT_HUB_JOIN} ORDER BY h.hub_id ASC;"
                ).fetchall()
            else:
                rows = conn.execute(
                    f"{_SELECT_HUB_JOIN} WHERE LOWER(h.operating_status) = LOWER(?) ORDER BY h.hub_id ASC;",
                    (cleaned,),
                ).fetchall()
            return [self._row_to_hub(r) for r in rows]
        finally:
            conn.close()

    def find_hub_by_id(self, hub_id: int) -> Optional[Hub]:
        """Return a single Hub with its KitchenCapacity composition, or None."""
        conn = self.db.get_connection()
        try:
            row = conn.execute(
                f"{_SELECT_HUB_JOIN} WHERE h.hub_id = ?;",
                (hub_id,),
            ).fetchone()
            return self._row_to_hub(row) if row is not None else None
        finally:
            conn.close()

    def exists_by_name(
        self, hub_name: str, exclude_hub_id: Optional[int] = None
    ) -> bool:
        """Case-insensitive uniqueness check on hubs.hub_name."""
        cleaned = hub_name.strip()
        conn = self.db.get_connection()
        try:
            if exclude_hub_id is None:
                row = conn.execute(
                    "SELECT 1 FROM hubs WHERE LOWER(hub_name) = LOWER(?) LIMIT 1;",
                    (cleaned,),
                ).fetchone()
            else:
                row = conn.execute(
                    "SELECT 1 FROM hubs WHERE LOWER(hub_name) = LOWER(?) AND hub_id != ? LIMIT 1;",
                    (cleaned, exclude_hub_id),
                ).fetchone()
            return row is not None
        finally:
            conn.close()

    def insert_hub(self, hub: Hub) -> int:
        """
        Atomically insert a new Hub, its 1:1 KitchenCapacity record,
        default hub_menu_availability entries, and CREATE_HUB audit log.
        """
        ts = hub.updated_at.isoformat(timespec="seconds")
        with self.db.transaction() as conn:
            hub_cursor = conn.execute(
                """
                INSERT INTO hubs (
                    hub_name, district, address, latitude, longitude,
                    max_radius_km, operating_status, is_archived, archive_reason, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    hub.hub_name.strip(),
                    hub.district.strip(),
                    hub.address.strip(),
                    hub.latitude,
                    hub.longitude,
                    hub.max_radius_km,
                    hub.operating_status.value,
                    1 if hub.is_archived else 0,
                    hub.archive_reason,
                    ts,
                ),
            )
            hub_id = int(hub_cursor.lastrowid)

            cap_cursor = conn.execute(
                """
                INSERT INTO kitchen_capacity (
                    hub_id, max_concurrent_orders, busy_threshold,
                    active_orders_count, quiet_incentive_rate
                ) VALUES (?, ?, ?, ?, ?);
                """,
                (
                    hub_id,
                    hub.capacity.max_concurrent_orders,
                    hub.capacity.busy_threshold,
                    hub.capacity.active_orders_count,
                    hub.capacity.quiet_incentive_rate,
                ),
            )

            # Ensure newly created Hubs can serve existing menu items in UC1
            conn.execute(
                """
                INSERT OR IGNORE INTO hub_menu_availability (hub_id, menu_item_id, is_available)
                SELECT ?, menu_item_id, 1 FROM menu_items;
                """,
                (hub_id,),
            )

            audit_detail = (
                f"Created Hub '{hub.hub_name.strip()}' ({hub.district.strip()}; "
                f"max={hub.capacity.max_concurrent_orders}, "
                f"busy={hub.capacity.busy_threshold}, "
                f"quiet={int(round(hub.capacity.quiet_incentive_rate * 100))}%)"
            )
            conn.execute(
                """
                INSERT INTO admin_audit_logs (hub_id, action, actor_id, details, created_at)
                VALUES (?, ?, ?, ?, ?);
                """,
                (hub_id, "CREATE_HUB", DEFAULT_ADMIN_ACTOR, audit_detail, ts),
            )

        hub.hub_id = hub_id
        hub.capacity.hub_id = hub_id
        hub.capacity.capacity_id = int(cap_cursor.lastrowid)
        return hub_id

    def update_hub_and_capacity(self, hub: Hub, audit_detail: str) -> bool:
        """Atomically update hubs, kitchen_capacity, and record UPDATE_HUB audit log."""
        ts = hub.updated_at.isoformat(timespec="seconds")
        with self.db.transaction() as conn:
            cursor = conn.execute(
                """
                UPDATE hubs
                SET hub_name = ?,
                    district = ?,
                    address = ?,
                    latitude = ?,
                    longitude = ?,
                    max_radius_km = ?,
                    operating_status = ?,
                    updated_at = ?
                WHERE hub_id = ?;
                """,
                (
                    hub.hub_name.strip(),
                    hub.district.strip(),
                    hub.address.strip(),
                    hub.latitude,
                    hub.longitude,
                    hub.max_radius_km,
                    hub.operating_status.value,
                    ts,
                    hub.hub_id,
                ),
            )
            if cursor.rowcount == 0:
                return False

            conn.execute(
                """
                UPDATE kitchen_capacity
                SET max_concurrent_orders = ?,
                    busy_threshold = ?,
                    quiet_incentive_rate = ?
                WHERE hub_id = ?;
                """,
                (
                    hub.capacity.max_concurrent_orders,
                    hub.capacity.busy_threshold,
                    hub.capacity.quiet_incentive_rate,
                    hub.hub_id,
                ),
            )

            conn.execute(
                """
                INSERT INTO admin_audit_logs (hub_id, action, actor_id, details, created_at)
                VALUES (?, ?, ?, ?, ?);
                """,
                (hub.hub_id, "UPDATE_HUB", DEFAULT_ADMIN_ACTOR, audit_detail, ts),
            )
            return True

    def update_hub_status(
        self, hub: Hub, action: str, audit_detail: str
    ) -> bool:
        """Atomically update Hub operating_status, archive_reason, updated_at, and audit log."""
        ts = hub.updated_at.isoformat(timespec="seconds")
        with self.db.transaction() as conn:
            cursor = conn.execute(
                """
                UPDATE hubs
                SET operating_status = ?,
                    archive_reason = ?,
                    updated_at = ?
                WHERE hub_id = ?;
                """,
                (
                    hub.operating_status.value,
                    hub.archive_reason,
                    ts,
                    hub.hub_id,
                ),
            )
            if cursor.rowcount == 0:
                return False

            conn.execute(
                """
                INSERT INTO admin_audit_logs (hub_id, action, actor_id, details, created_at)
                VALUES (?, ?, ?, ?, ?);
                """,
                (hub.hub_id, action, DEFAULT_ADMIN_ACTOR, audit_detail, ts),
            )
            return True

    def archive_hub_record(
        self, hub_id: int, reason: str, updated_at: str
    ) -> bool:
        """Atomically archive a Hub (is_archived=1, operating_status='Archived') and log ARCHIVE_HUB."""
        cleaned_reason = reason.strip()
        with self.db.transaction() as conn:
            cursor = conn.execute(
                """
                UPDATE hubs
                SET is_archived = 1,
                    operating_status = 'Archived',
                    archive_reason = ?,
                    updated_at = ?
                WHERE hub_id = ?;
                """,
                (cleaned_reason, updated_at, hub_id),
            )
            if cursor.rowcount == 0:
                return False

            conn.execute(
                """
                INSERT INTO admin_audit_logs (hub_id, action, actor_id, details, created_at)
                VALUES (?, ?, ?, ?, ?);
                """,
                (
                    hub_id,
                    "ARCHIVE_HUB",
                    DEFAULT_ADMIN_ACTOR,
                    f"Archived Hub #{hub_id}: {cleaned_reason}",
                    updated_at,
                ),
            )
            return True

    def get_admin_audit_logs(self, limit: int = 50) -> list[dict]:
        """Return most recent administrative change audit logs."""
        conn = self.db.get_connection()
        try:
            rows = conn.execute(
                """
                SELECT audit_id, hub_id, action, actor_id, details, created_at
                FROM admin_audit_logs
                ORDER BY created_at DESC, audit_id DESC
                LIMIT ?;
                """,
                (limit,),
            ).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()
