"""
Voucher Data Access Object (DAO) for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Provides read access to promotional vouchers (UC1 FR-05; max 1 voucher per order)
and the reference catalogue helper endpoint.
"""

from __future__ import annotations

from datetime import date
from typing import Optional

from src.dao.db import DatabaseManager, default_db
from src.domain.entities import Voucher, to_money


class VoucherDAO:
    """SQLite DAO for the `vouchers` table."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db

    def find_by_code(self, voucher_code: str) -> Optional[Voucher]:
        """Lookup a voucher by case-insensitive code."""
        normalized = voucher_code.strip().upper()
        if not normalized:
            return None

        conn = self.db.get_connection()
        try:
            row = conn.execute(
                """
                SELECT voucher_code, discount_amount, min_order_value, expiry_date, is_archived
                FROM vouchers
                WHERE UPPER(voucher_code) = ?;
                """,
                (normalized,),
            ).fetchone()
            if row is None:
                return None
            return Voucher(
                voucher_code=str(row["voucher_code"]),
                discount_amount=to_money(row["discount_amount"]),
                min_order_value=to_money(row["min_order_value"]),
                expiry_date=date.fromisoformat(str(row["expiry_date"])),
                is_archived=bool(row["is_archived"]),
            )
        finally:
            conn.close()

    def list_all_vouchers(self) -> list[dict]:
        """List all vouchers for the `/api/catalog/vouchers` demo helper endpoint."""
        today = date.today()
        conn = self.db.get_connection()
        try:
            rows = conn.execute(
                """
                SELECT voucher_code, discount_amount, min_order_value, expiry_date, is_archived
                FROM vouchers
                ORDER BY is_archived ASC, expiry_date DESC, voucher_code ASC;
                """
            ).fetchall()
            result: list[dict] = []
            for row in rows:
                expiry = date.fromisoformat(str(row["expiry_date"]))
                is_archived = bool(row["is_archived"])
                result.append(
                    {
                        "voucher_code": str(row["voucher_code"]),
                        "discount_amount": to_money(row["discount_amount"]),
                        "min_order_value": to_money(row["min_order_value"]),
                        "expiry_date": expiry.isoformat(),
                        "is_archived": is_archived,
                        "is_expired": expiry < today,
                    }
                )
            return result
        finally:
            conn.close()
