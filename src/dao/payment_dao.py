"""
PaymentTransaction Data Access Object (DAO) for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Implements DR-01 persistence for `payment_transactions`, supporting atomic
participation in external SQLite transactions (`conn` parameter).
"""

from __future__ import annotations

import sqlite3
from datetime import datetime
from typing import Optional

from src.dao.db import DatabaseManager, default_db
from src.domain.entities import PaymentTransaction, to_money
from src.domain.enums import (
    PaymentChannelEnum,
    PaymentMethodEnum,
    PaymentStatusEnum,
)


class PaymentDAO:
    """SQLite DAO for the `payment_transactions` table."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db

    @staticmethod
    def _row_to_transaction(row: sqlite3.Row) -> PaymentTransaction:
        return PaymentTransaction(
            transaction_id=int(row["transaction_id"]),
            order_id=int(row["order_id"]),
            payment_method=PaymentMethodEnum(row["payment_method"]),
            payment_channel=PaymentChannelEnum(row["payment_channel"]),
            amount=to_money(row["amount"]),
            gateway_ref=row["gateway_ref"],
            payment_status=PaymentStatusEnum(row["payment_status"]),
            retry_deadline=(
                datetime.fromisoformat(row["retry_deadline"])
                if row["retry_deadline"]
                else None
            ),
            created_at=datetime.fromisoformat(row["created_at"]),
            updated_at=datetime.fromisoformat(row["updated_at"]),
        )

    def insert_transaction(
        self, tx: PaymentTransaction, conn: Optional[sqlite3.Connection] = None
    ) -> int:
        """Insert a payment transaction; participates in `conn` if supplied."""
        params = (
            tx.order_id,
            tx.payment_method.value,
            tx.payment_channel.value,
            str(to_money(tx.amount)),
            tx.gateway_ref,
            tx.payment_status.value,
            tx.retry_deadline.isoformat() if tx.retry_deadline else None,
            tx.created_at.isoformat(),
            tx.updated_at.isoformat(),
        )
        sql = """
            INSERT INTO payment_transactions (
                order_id, payment_method, payment_channel, amount,
                gateway_ref, payment_status, retry_deadline, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        if conn is not None:
            cur = conn.execute(sql, params)
            tx.transaction_id = int(cur.lastrowid)
            return tx.transaction_id

        with self.db.transaction() as own_conn:
            cur = own_conn.execute(sql, params)
            tx.transaction_id = int(cur.lastrowid)
            return tx.transaction_id

    def update_transaction(
        self, tx: PaymentTransaction, conn: Optional[sqlite3.Connection] = None
    ) -> bool:
        """Update status, channel, gateway reference, retry deadline, and timestamp."""
        params = (
            tx.payment_channel.value,
            tx.payment_status.value,
            tx.gateway_ref,
            tx.retry_deadline.isoformat() if tx.retry_deadline else None,
            tx.updated_at.isoformat(),
            tx.transaction_id,
        )
        sql = """
            UPDATE payment_transactions
            SET payment_channel = ?,
                payment_status = ?,
                gateway_ref = ?,
                retry_deadline = ?,
                updated_at = ?
            WHERE transaction_id = ?;
        """
        if conn is not None:
            cur = conn.execute(sql, params)
            return cur.rowcount > 0

        with self.db.transaction() as own_conn:
            cur = own_conn.execute(sql, params)
            return cur.rowcount > 0

    def find_latest_by_order_id(self, order_id: int) -> Optional[PaymentTransaction]:
        """Return the most recent payment transaction for a given order."""
        conn = self.db.get_connection()
        try:
            row = conn.execute(
                """
                SELECT transaction_id, order_id, payment_method, payment_channel,
                       amount, gateway_ref, payment_status, retry_deadline,
                       created_at, updated_at
                FROM payment_transactions
                WHERE order_id = ?
                ORDER BY transaction_id DESC
                LIMIT 1;
                """,
                (order_id,),
            ).fetchone()
            if row is None:
                return None
            return self._row_to_transaction(row)
        finally:
            conn.close()
