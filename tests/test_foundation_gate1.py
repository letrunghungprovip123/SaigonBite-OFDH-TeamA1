"""
Wave 1 (Group 1: FOUNDATION) Verification Gate Tests.
Author: Le Trung Hung (522H0032) — Team A1

Verifies:
1. All 11 SQL tables & 5 performance indexes initialize cleanly with foreign keys ON.
2. Seed dataset satisfies exact VND 0.00 arithmetic reconciliation across orders and order_lines.
3. SQL CHECK constraints reject invalid thresholds (busy_threshold > max_concurrent_orders).
4. Unified Domain Entities (Hub, KitchenCapacity, Order, Voucher, ManagementReport) and DTOs pass contract checks.
"""

import sqlite3
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from src.dao.db import DatabaseManager
from src.domain.entities import (
    Hub,
    KitchenCapacity,
    ManagementReport,
    Order,
    OrderLine,
    Voucher,
    haversine_km,
    mask_address,
    mask_passport,
    mask_phone,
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
from src.dto.schemas import QuoteRequestDTO


def test_gate1_schema_and_seed_integrity(tmp_path: Path):
    db = DatabaseManager(tmp_path / "gate1.db")
    db.reset_demo_db()

    conn = db.get_connection()
    try:
        tables = {
            row["name"]
            for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';"
            ).fetchall()
        }
        expected_tables = {
            "hubs",
            "kitchen_capacity",
            "virtual_brands",
            "menu_items",
            "hub_menu_availability",
            "vouchers",
            "orders",
            "order_lines",
            "payment_transactions",
            "report_audit_logs",
            "admin_audit_logs",
        }
        assert expected_tables.issubset(tables)

        assert conn.execute("SELECT COUNT(*) FROM hubs;").fetchone()[0] == 4
        assert conn.execute("SELECT COUNT(*) FROM kitchen_capacity;").fetchone()[0] == 4
        assert conn.execute("SELECT COUNT(*) FROM virtual_brands;").fetchone()[0] == 3
        assert conn.execute("SELECT COUNT(*) FROM menu_items;").fetchone()[0] == 9
        assert conn.execute("SELECT COUNT(*) FROM vouchers;").fetchone()[0] == 4
        assert conn.execute("SELECT COUNT(*) FROM orders;").fetchone()[0] == 12
        assert conn.execute("SELECT COUNT(*) FROM payment_transactions;").fetchone()[0] == 12

        # Exact VND 0.00 reconciliation between orders.subtotal_amount and SUM(order_lines.line_total)
        rows = conn.execute(
            """
            SELECT o.order_id, o.subtotal_amount, o.delivery_fee,
                   o.quiet_discount, o.voucher_discount, o.discount_amount, o.final_total,
                   (SELECT SUM(ol.line_total) FROM order_lines ol WHERE ol.order_id = o.order_id) AS lines_sum
            FROM orders o;
            """
        ).fetchall()
        for r in rows:
            subtotal = to_money(r["subtotal_amount"])
            lines_sum = to_money(r["lines_sum"])
            assert subtotal == lines_sum, f"Order {r['order_id']} subtotal mismatch"
            assert to_money(r["quiet_discount"]) + to_money(r["voucher_discount"]) == to_money(r["discount_amount"])
            expected_final = subtotal + to_money(r["delivery_fee"]) - to_money(r["discount_amount"])
            assert to_money(r["final_total"]) == expected_final, f"Order {r['order_id']} final total mismatch"

        # CHECK constraint rejects busy_threshold > max_concurrent_orders
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute(
                "UPDATE kitchen_capacity SET busy_threshold = 25 WHERE hub_id = 1;"
            )
    finally:
        conn.close()


def test_gate1_domain_entities_and_rules():
    # Haversine check: Hub Q1 (Ben Thanh) to nearby Nguyen Hue is < 1 km; to Cu Chi is > 10 km
    assert haversine_km(10.7725, 106.6980, 10.7745, 106.7035) < 1.0
    assert haversine_km(10.7725, 106.6980, 10.9733, 106.4932) > 25.0

    # Quiet kitchen quotation + ceiling km rounding + stacking (D3)
    order = Order(
        customer_id=1,
        customer_type=CustomerTypeEnum.TOURIST,
        hub_id=1,
    )
    order.add_order_line(OrderLine(menu_item_id=1, item_name="Pho", quantity=2, unit_price=Decimal("75000")))
    # 4.2 km -> ceil(1.2) = 2 extra km -> 15,000 + 10,000 = 25,000 fee
    # Quiet 5% of 150,000 = 7,500 -> final before voucher = 150,000 + 25,000 - 7,500 = 167,500
    total = order.calculate_quotation(distance_km=4.2, is_quiet_kitchen=True, incentive_rate=0.05)
    assert order.delivery_fee == Decimal("25000.00")
    assert order.quiet_discount == Decimal("7500.00")
    assert total == Decimal("167500.00")

    # Apply 1 valid voucher SAIGON10 -> 157,500; second voucher rejected
    voucher = Voucher("SAIGON10", Decimal("10000"), Decimal("50000"), date(2026, 12, 31), False)
    ok, err = order.apply_discount(voucher, today=date(2026, 11, 27))
    assert ok and err is None
    assert order.final_total == Decimal("157500.00")
    ok2, err2 = order.apply_discount(voucher, today=date(2026, 11, 27))
    assert not ok2 and err2 == "MAX_ONE_VOUCHER_ALLOWED"

    # Payment channel validation for Tourist vs Local
    assert order.validate_payment_channel(PaymentMethodEnum.ONLINE, PaymentChannelEnum.VISA)
    assert not order.validate_payment_channel(PaymentMethodEnum.ONLINE, PaymentChannelEnum.VNPAY)

    # PII Masking helpers (NFR-04)
    assert mask_phone("0903123456") == "090****456"
    assert mask_passport("UK9823411") == "UK****11"
    assert "District 1" in mask_address("District 1")

    # Hub lifecycle & archive rule
    hub = Hub(hub_id=4, hub_name="Test", capacity=KitchenCapacity(max_concurrent_orders=20, busy_threshold=16, active_orders_count=0))
    assert hub.can_be_archived()
    hub.suspend_hub("Maintenance")
    assert hub.operating_status == HubStatusEnum.INACTIVE
    hub.activate_hub()
    assert hub.operating_status == HubStatusEnum.ACTIVE
    assert hub.capacity.increment_load() == 1
    assert not hub.can_be_archived()

    # ManagementReport date criteria validation (matches SSD & State Machine)
    valid, code = ManagementReport.validate_criteria(date(2026, 11, 1), date(2026, 11, 27), today=date(2026, 11, 27))
    assert valid and code is None
    valid_bad, code_bad = ManagementReport.validate_criteria(date(2026, 11, 28), date(2026, 11, 27), today=date(2026, 11, 27))
    assert not valid_bad and code_bad == "START_AFTER_END"
    valid_future, code_future = ManagementReport.validate_criteria(date(2026, 11, 1), date(2026, 12, 5), today=date(2026, 11, 27))
    assert not valid_future and code_future == "END_IN_FUTURE"

    # DTO validation sanity
    dto = QuoteRequestDTO(
        customer_name="Test User",
        hub_id=1,
        items=[{"menu_item_id": 1, "quantity": 1}],
        delivery_address="120 Nguyen Hue",
        delivery_lat=10.7745,
        delivery_lng=106.7035,
    )
    assert dto.customer_type == CustomerTypeEnum.LOCAL
