"""
5-Non-Functional Requirements (NFR-01 to NFR-05) Verification Suite for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Verifies:
- NFR-01: Checkout distance + quotation p95 latency < 1500.0 ms across 200 requests.
- NFR-02: Management report aggregation across 50,000 historical orders < 3000.0 ms.
- NFR-03: Strict atomic transaction rollback on fault injection during order confirmation.
- NFR-04: Zero raw PII leaks across all UC3 kitchen queue and detail responses.
- NFR-05: Exact Decimal arithmetic with VND 0.00 reconciliation delta across seed & 50k datasets.
"""

from __future__ import annotations

import statistics
import time
from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from src.controller.kitchen_controller import KitchenController
from src.controller.report_controller import ReportController
from src.dao.db import DatabaseManager
from src.domain.entities import to_money
from src.domain.enums import ReportTypeEnum
from src.dto.schemas import ReportCriteriaDTO


def _seed_50k_orders(db: DatabaseManager, base_date: date) -> Decimal:
    """Fast-seed 50,000 synthetic orders via executemany and return exact Delivered net sum."""
    conn = db.get_connection()
    expected_delivered_net = Decimal("0.00")
    rows: list[tuple] = []
    statuses = [
        ("Delivered", "Confirmed"),
        ("Delivered", "Confirmed"),
        ("Delivered", "Confirmed"),
        ("Rejected", "RefundPending"),
        ("DeliveryFailed", "Failed"),
    ]
    try:
        for idx in range(50_000):
            hub_id = (idx % 4) + 1
            day_offset = idx % 20
            created_dt = datetime.combine(
                base_date - timedelta(days=day_offset),
                datetime.min.time(),
            ) + timedelta(hours=8 + (idx % 12), minutes=(idx % 60))
            status, pay_status = statuses[idx % len(statuses)]
            confirmed_str = (
                (created_dt + timedelta(minutes=2)).isoformat(timespec="seconds")
                if status in {"Delivered", "DeliveryFailed"}
                else None
            )
            rejected_str = (
                (created_dt + timedelta(minutes=3)).isoformat(timespec="seconds")
                if status == "Rejected"
                else None
            )
            delivered_str = (
                (created_dt + timedelta(minutes=30)).isoformat(timespec="seconds")
                if status == "Delivered"
                else None
            )

            subtotal = Decimal("120000.00") + Decimal(idx % 5) * Decimal("15000.00")
            fee = Decimal("15000.00") if (idx % 2 == 0) else Decimal("25000.00")
            quiet_disc = Decimal("6000.00") if hub_id == 1 else Decimal("0.00")
            voucher_disc = Decimal("10000.00") if (idx % 3 == 0) else Decimal("0.00")
            disc = quiet_disc + voucher_disc
            final = subtotal + fee - disc

            if status == "Delivered":
                expected_delivered_net += final

            rows.append(
                (
                    10000 + idx,
                    "LOCAL" if idx % 2 == 0 else "TOURIST",
                    f"Synth User {idx}",
                    "0901112233" if idx % 2 == 0 else None,
                    None if idx % 2 == 0 else "SG9998881",
                    None,
                    None,
                    hub_id,
                    f"{10 + (idx % 200)} Le Loi, District 1",
                    "District 1",
                    10.7745,
                    106.7035,
                    1,
                    2.5,
                    str(subtotal),
                    str(fee),
                    str(quiet_disc),
                    "SAIGON10" if voucher_disc > 0 else None,
                    str(voucher_disc),
                    str(disc),
                    str(final),
                    "ONLINE" if idx % 2 else "COD",
                    "VNPAY" if idx % 2 else "CASH",
                    pay_status,
                    status,
                    "Kitchen busy" if status == "Rejected" else None,
                    created_dt.isoformat(timespec="seconds"),
                    confirmed_str,
                    rejected_str,
                    delivered_str,
                    0,
                )
            )

        conn.execute("BEGIN IMMEDIATE;")
        conn.executemany(
            """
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
            """,
            rows,
        )
        conn.execute("COMMIT;")
    except Exception:
        conn.execute("ROLLBACK;")
        raise
    finally:
        conn.close()
    return expected_delivered_net


def test_nfr01_quotation_latency_200_requests(client: TestClient) -> None:
    """NFR-01: 200 quotation requests via TestClient must achieve p95 latency < 1500.0 ms."""
    payload = {
        "customer_id": 8801,
        "customer_type": "LOCAL",
        "customer_name": "Perf Tester",
        "customer_phone": "0908887766",
        "hub_id": 1,
        "items": [{"menu_item_id": 1, "quantity": 2}],
        "delivery_address": "45 Nguyen Hue, District 1",
        "delivery_district": "District 1",
        "delivery_lat": 10.7745,
        "delivery_lng": 106.7035,
    }
    latencies_ms: list[float] = []
    for _ in range(200):
        t0 = time.perf_counter()
        resp = client.post("/api/uc1/quotations", json=payload)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        assert resp.status_code == 200
        assert resp.json()["eligible"] is True
        latencies_ms.append(elapsed_ms)

    latencies_sorted = sorted(latencies_ms)
    p50 = statistics.median(latencies_sorted)
    p95 = latencies_sorted[int(0.95 * len(latencies_sorted)) - 1]
    max_ms = latencies_sorted[-1]
    print(f"\n[NFR-01] 200 quotations -> p50={p50:.2f} ms, p95={p95:.2f} ms, max={max_ms:.2f} ms")
    assert p95 < 1500.0


def test_nfr02_report_50k_orders_under_3s(tmp_path: Path) -> None:
    """NFR-02: Management report aggregation across 50,000 synthetic orders must finish in < 3000.0 ms."""
    db_50k = DatabaseManager(tmp_path / "test_50k.db")
    db_50k.reset_demo_db()
    today = date.today()
    _seed_50k_orders(db_50k, today)

    controller = ReportController(db=db_50k)
    criteria = ReportCriteriaDTO(
        report_type=ReportTypeEnum.COMPREHENSIVE,
        start_date=today - timedelta(days=25),
        end_date=today,
        hub_filter_id=None,
    )
    t0 = time.perf_counter()
    report = controller.generate_report(criteria, today=today)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    print(
        f"\n[NFR-02] 50,000 orders report -> elapsed={elapsed_ms:.2f} ms "
        f"(total_orders={report.total_orders_in_period}, delivered={report.total_delivered_orders})"
    )
    assert report.total_orders_in_period >= 50_000
    assert elapsed_ms < 3000.0


def test_nfr03_atomic_rollback_fault_injection(db: DatabaseManager) -> None:
    """NFR-03: Simulated failure mid-transaction during order confirmation must roll back BOTH orders and kitchen_capacity cleanly."""
    controller = KitchenController(db=db)
    with pytest.raises(RuntimeError, match="SIMULATED_DB_FAILURE_FOR_NFR03"):
        controller.confirm_order(1006, inject_failure_after_order_update=True)

    conn = db.get_connection()
    try:
        o_row = conn.execute(
            "SELECT order_status, confirmed_at FROM orders WHERE order_id = 1006;"
        ).fetchone()
        k_row = conn.execute(
            "SELECT active_orders_count FROM kitchen_capacity WHERE hub_id = 1;"
        ).fetchone()
        assert o_row["order_status"] == "PendingKitchen"
        assert o_row["confirmed_at"] is None
        assert k_row["active_orders_count"] == 2
    finally:
        conn.close()


def test_nfr04_kitchen_pii_masking_all_orders(
    client: TestClient, db: DatabaseManager
) -> None:
    """NFR-04: Every UC3 queue and detail API response must strictly mask raw phone numbers, passports, full names, and street addresses."""
    conn = db.get_connection()
    try:
        hub_ids = [r["hub_id"] for r in conn.execute("SELECT hub_id FROM hubs;").fetchall()]
        order_rows = conn.execute(
            """
            SELECT order_id, customer_name, customer_phone, customer_passport, delivery_address
            FROM orders;
            """
        ).fetchall()
    finally:
        conn.close()

    for hid in hub_ids:
        q_resp = client.get(f"/api/uc3/hubs/{hid}/queue?include_terminal=true")
        assert q_resp.status_code == 200
        q_text = q_resp.text
        for o in order_rows:
            for sensitive in [
                o["customer_name"],
                o["customer_phone"],
                o["customer_passport"],
                o["delivery_address"].split(",")[0].strip(),
            ]:
                if sensitive:
                    assert sensitive not in q_text

    for o in order_rows:
        d_resp = client.get(f"/api/uc3/orders/{o['order_id']}/details")
        assert d_resp.status_code == 200
        d_text = d_resp.text
        street_part = o["delivery_address"].split(",")[0].strip()
        for sensitive in [
            o["customer_name"],
            o["customer_phone"],
            o["customer_passport"],
            street_part,
        ]:
            if sensitive:
                assert sensitive not in d_text


def test_nfr05_exact_decimal_reconciliation(
    db: DatabaseManager, tmp_path: Path
) -> None:
    """NFR-05: ReportController net_sales_amount must match direct Decimal summation with reconciliation_delta == Decimal('0.00') on both seed DB and 50,000-row DB."""
    # 1. Seed DB check
    today = date.today()
    seed_start = date(2026, 11, 1)
    seed_start_bound = seed_start.isoformat()
    end_bound = (today + timedelta(days=1)).isoformat()

    seed_ctrl = ReportController(db=db)
    seed_report = seed_ctrl.generate_report(
        ReportCriteriaDTO(
            report_type=ReportTypeEnum.COMPREHENSIVE,
            start_date=seed_start,
            end_date=today,
        ),
        today=today,
    )
    conn = db.get_connection()
    try:
        seed_delivered = conn.execute(
            """
            SELECT final_total FROM orders
            WHERE order_status = 'Delivered'
              AND created_at >= ? AND created_at < ?;
            """,
            (seed_start_bound, end_bound),
        ).fetchall()
        direct_seed_sum = sum(
            (to_money(r["final_total"]) for r in seed_delivered),
            Decimal("0.00"),
        )
    finally:
        conn.close()

    assert seed_report.net_sales_amount == direct_seed_sum
    assert seed_report.reconciliation_delta == Decimal("0.00")

    # 2. 50,000-row DB check (bounded identically to ReportController window)
    db_50k = DatabaseManager(tmp_path / "test_nfr05_50k.db")
    db_50k.reset_demo_db()
    synthetic_delivered_sum = _seed_50k_orders(db_50k, today)

    start_d = min(date(2026, 11, 1), today - timedelta(days=25))
    start_bound = start_d.isoformat()

    conn50 = db_50k.get_connection()
    try:
        all_delivered = conn50.execute(
            """
            SELECT final_total FROM orders
            WHERE order_status = 'Delivered'
              AND created_at >= ? AND created_at < ?;
            """,
            (start_bound, end_bound),
        ).fetchall()
        direct_50k_sum = sum(
            (to_money(r["final_total"]) for r in all_delivered),
            Decimal("0.00"),
        )
    finally:
        conn50.close()

    assert direct_50k_sum >= synthetic_delivered_sum
    ctrl_50k = ReportController(db=db_50k)
    report_50k = ctrl_50k.generate_report(
        ReportCriteriaDTO(
            report_type=ReportTypeEnum.COMPREHENSIVE,
            start_date=start_d,
            end_date=today,
        ),
        today=today,
    )
    assert report_50k.net_sales_amount == direct_50k_sum
    assert report_50k.reconciliation_delta == Decimal("0.00")
