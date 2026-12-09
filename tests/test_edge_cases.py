"""
Regression & Hardening Edge-Case Test Suite for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Verifies hardened invariants across UC1–UC4:
1. UC4 non-existent hub_filter_id -> HTTP 404 (HUB_NOT_FOUND) instead of 500.
2. Whitespace-only strings & out-of-bounds GPS coordinates -> HTTP 422.
3. UC1 TOCTOU eligibility guard in submit_order (hub becomes Busy or Inactive after quote).
4. UC1 item unavailable at hub, Local+VISA channel restriction, and double-submit rejection.
5. UC2 max_concurrent_orders < active_orders_count rejected (MAX_BELOW_ACTIVE_LOAD) &
   activate_hub on already-Active hub rejected without spurious audit log.
6. UC3 simulate-sla (stays PendingKitchen with sla_alert=True per A-06) &
   simulate-fulfilment?outcome=DELIVERY_FAILED (decrements hub load cleanly).
"""

from __future__ import annotations

from datetime import date

from fastapi.testclient import TestClient

from src.dao.db import DatabaseManager


def test_edge01_uc4_unknown_hub_filter_returns_404(client: TestClient) -> None:
    """POST /api/uc4/reports with unknown hub_filter_id=999 must return HTTP 404 HUB_NOT_FOUND."""
    resp = client.post(
        "/api/uc4/reports",
        json={
            "report_type": "COMPREHENSIVE",
            "start_date": "2026-11-01",
            "end_date": date.today().isoformat(),
            "hub_filter_id": 999,
        },
    )
    assert resp.status_code == 404
    detail = resp.json()["detail"]
    assert detail["error_code"] == "HUB_NOT_FOUND"
    assert "999" in detail["message"]


def test_edge02_whitespace_and_coordinate_bounds_validation(client: TestClient) -> None:
    """Whitespace-only inputs and invalid GPS bounds (999, 999) must fail Pydantic validation with HTTP 422."""
    # 1) Whitespace-only customer_name / delivery_address in UC1 quotation
    ws_quote = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9301,
            "customer_type": "LOCAL",
            "customer_name": "   ",
            "customer_phone": "0901112233",
            "hub_id": 1,
            "items": [{"menu_item_id": 1, "quantity": 1}],
            "delivery_address": "   ",
            "delivery_district": "District 1",
            "delivery_lat": 10.7745,
            "delivery_lng": 106.7035,
        },
    )
    assert ws_quote.status_code == 422

    # 2) Invalid GPS coordinates (999, 999) in UC1 quotation
    bad_coords = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9302,
            "customer_type": "LOCAL",
            "customer_name": "Valid Name",
            "customer_phone": "0901112233",
            "hub_id": 1,
            "items": [{"menu_item_id": 1, "quantity": 1}],
            "delivery_address": "45 Le Loi, District 1",
            "delivery_district": "District 1",
            "delivery_lat": 999.0,
            "delivery_lng": 999.0,
        },
    )
    assert bad_coords.status_code == 422

    # 3) Whitespace-only hub_name / district / address in UC2 create hub
    ws_hub = client.post(
        "/api/uc2/hubs",
        json={
            "hub": {
                "hub_name": "   ",
                "district": "   ",
                "address": "     ",
                "latitude": 10.7725,
                "longitude": 106.6980,
                "max_radius_km": 10.0,
            },
            "capacity": {
                "max_concurrent_orders": 20,
                "busy_threshold": 16,
                "quiet_incentive_rate": 0.05,
            },
        },
    )
    assert ws_hub.status_code == 422


def test_edge03_uc1_toctou_hub_ineligible_at_submit(client: TestClient) -> None:
    """TOCTOU guard: quoting on an eligible hub then suspending or overloading it before submit_order must return HTTP 400 HUB_NO_LONGER_ELIGIBLE."""
    # Case A: Activate Hub 4 (0 active load), quote on Hub 4, suspend Hub 4, then try to submit
    act_resp = client.post("/api/uc2/hubs/4/activate")
    assert act_resp.status_code == 200

    q_h4 = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9303,
            "customer_type": "LOCAL",
            "customer_name": "TOCTOU Suspend Tester",
            "customer_phone": "0904445566",
            "hub_id": 4,
            "items": [{"menu_item_id": 1, "quantity": 1}],
            "delivery_address": "20 Xuan Thuy, Thao Dien, Thu Duc",
            "delivery_district": "Thu Duc",
            "delivery_lat": 10.8050,
            "delivery_lng": 106.7340,
        },
    )
    assert q_h4.status_code == 200
    assert q_h4.json()["eligible"] is True
    order_id_h4 = q_h4.json()["order_id"]

    susp_resp = client.post(
        "/api/uc2/hubs/4/suspend",
        json={"reason": "Emergency maintenance after quotation"},
    )
    assert susp_resp.status_code == 200

    submit_h4 = client.post(
        f"/api/uc1/orders/{order_id_h4}/submit",
        json={"payment_method": "COD", "payment_channel": "CASH"},
    )
    assert submit_h4.status_code == 400
    assert submit_h4.json()["detail"]["error_code"] == "HUB_NO_LONGER_ELIGIBLE"

    # Case B: Quote on Hub 1 (active=2), lower Hub 1 busy_threshold=2 -> Busy, then try to submit
    q_h1 = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9304,
            "customer_type": "LOCAL",
            "customer_name": "TOCTOU Busy Tester",
            "customer_phone": "0904445577",
            "hub_id": 1,
            "items": [{"menu_item_id": 1, "quantity": 1}],
            "delivery_address": "45 Le Loi, District 1",
            "delivery_district": "District 1",
            "delivery_lat": 10.7745,
            "delivery_lng": 106.7035,
        },
    )
    assert q_h1.status_code == 200
    assert q_h1.json()["eligible"] is True
    order_id_h1 = q_h1.json()["order_id"]

    busy_update = client.put(
        "/api/uc2/hubs/1",
        json={
            "hub": {
                "hub_name": "SaigonBite Hub Q1 - Ben Thanh",
                "district": "District 1",
                "address": "45 Le Loi, Ben Nghe, District 1, HCMC",
                "latitude": 10.7725,
                "longitude": 106.6980,
                "max_radius_km": 10.0,
            },
            "capacity": {
                "max_concurrent_orders": 20,
                "busy_threshold": 2,
                "quiet_incentive_rate": 0.05,
            },
        },
    )
    assert busy_update.status_code == 200
    assert busy_update.json()["hub"]["operating_status"] == "Busy"

    submit_h1 = client.post(
        f"/api/uc1/orders/{order_id_h1}/submit",
        json={"payment_method": "COD", "payment_channel": "CASH"},
    )
    assert submit_h1.status_code == 400
    assert submit_h1.json()["detail"]["error_code"] == "HUB_NO_LONGER_ELIGIBLE"


def test_edge04_uc1_unavailable_item_invalid_channel_and_double_submit(
    client: TestClient,
) -> None:
    """Verify ITEM_UNAVAILABLE_AT_HUB (item 9 at Hub 1), Local+VISA rejection, and double-submit rejection."""
    # 1) Item 9 is unavailable at Hub 1 in seed data
    unavail_resp = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9305,
            "customer_type": "LOCAL",
            "customer_name": "Stock Tester",
            "customer_phone": "0905551122",
            "hub_id": 1,
            "items": [{"menu_item_id": 9, "quantity": 1}],
            "delivery_address": "45 Le Loi, District 1",
            "delivery_district": "District 1",
            "delivery_lat": 10.7745,
            "delivery_lng": 106.7035,
        },
    )
    assert unavail_resp.status_code == 200
    unavail = unavail_resp.json()
    assert unavail["eligible"] is False
    assert unavail["error_code"] == "ITEM_UNAVAILABLE_AT_HUB"

    # 2) Valid LOCAL quote -> attempt ONLINE + VISA (restricted to TOURIST) -> HTTP 400
    q_resp = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9306,
            "customer_type": "LOCAL",
            "customer_name": "Channel Tester",
            "customer_phone": "0905553344",
            "hub_id": 1,
            "items": [{"menu_item_id": 1, "quantity": 1}],
            "delivery_address": "45 Le Loi, District 1",
            "delivery_district": "District 1",
            "delivery_lat": 10.7745,
            "delivery_lng": 106.7035,
        },
    )
    assert q_resp.status_code == 200
    order_id = q_resp.json()["order_id"]

    bad_channel = client.post(
        f"/api/uc1/orders/{order_id}/submit",
        json={
            "payment_method": "ONLINE",
            "payment_channel": "VISA",
            "simulate_gateway_result": "APPROVED",
        },
    )
    assert bad_channel.status_code == 400
    assert (
        bad_channel.json()["detail"]["error_code"]
        == "INVALID_PAYMENT_CHANNEL_FOR_CUSTOMER_TYPE"
    )

    # 3) Valid COD submit succeeds; second submit on same order is rejected (400 INVALID_ORDER_STATE)
    first_submit = client.post(
        f"/api/uc1/orders/{order_id}/submit",
        json={"payment_method": "COD", "payment_channel": "CASH"},
    )
    assert first_submit.status_code == 200

    second_submit = client.post(
        f"/api/uc1/orders/{order_id}/submit",
        json={"payment_method": "COD", "payment_channel": "CASH"},
    )
    assert second_submit.status_code == 400
    assert second_submit.json()["detail"]["error_code"] == "INVALID_ORDER_STATE"


def test_edge05_uc2_max_below_active_load_and_duplicate_activate_guard(
    client: TestClient,
) -> None:
    """UC2 must reject max_concurrent_orders < active_orders_count (400 MAX_BELOW_ACTIVE_LOAD) and reject activating an already-Active hub without writing spurious audit rows."""
    # Hub 2 starts with active_orders_count = 10 -> setting max=5 must fail
    bad_cap = client.put(
        "/api/uc2/hubs/2",
        json={
            "hub": {
                "hub_name": "SaigonBite Hub Q3 - Vo Van Tan",
                "district": "District 3",
                "address": "128 Vo Van Tan, Ward 6, District 3, HCMC",
                "latitude": 10.7769,
                "longitude": 106.6889,
                "max_radius_km": 10.0,
            },
            "capacity": {
                "max_concurrent_orders": 5,
                "busy_threshold": 4,
                "quiet_incentive_rate": 0.05,
            },
        },
    )
    assert bad_cap.status_code == 400
    assert bad_cap.json()["error_code"] == "MAX_BELOW_ACTIVE_LOAD"

    # Activating already-Active Hub 1 must be rejected and leave audit logs unchanged
    logs_before = client.get("/api/uc2/audit-logs").json()
    dup_act = client.post("/api/uc2/hubs/1/activate")
    assert dup_act.status_code == 400
    assert dup_act.json()["error_code"] == "HUB_ALREADY_ACTIVE"
    logs_after = client.get("/api/uc2/audit-logs").json()
    assert len(logs_after) == len(logs_before)


def test_edge06_uc3_simulate_sla_and_delivery_failed(
    client: TestClient, db: DatabaseManager
) -> None:
    """UC3 simulate-sla triggers sla_alert while keeping PendingKitchen (A-06); simulate-fulfilment DELIVERY_FAILED updates status and decrements hub load."""
    # Order #1007 is PendingKitchen (created 2m ago -> sla_alert=False initially)
    sla_resp = client.post("/api/uc3/orders/1007/simulate-sla")
    assert sla_resp.status_code == 200
    sla_data = sla_resp.json()
    assert sla_data["order_id"] == 1007
    assert sla_data["order_status"] == "PendingKitchen"
    assert sla_data["sla_alert"] is True
    assert sla_data["waiting_minutes"] >= 5.0

    # Order #1009 is Preparing at Hub 1 (active_orders_count = 2) -> DELIVERY_FAILED decrements to 1
    fail_resp = client.post(
        "/api/uc3/orders/1009/simulate-fulfilment?outcome=DELIVERY_FAILED"
    )
    assert fail_resp.status_code == 200
    fail_data = fail_resp.json()
    assert fail_data["success"] is True
    assert fail_data["order_status"] == "DeliveryFailed"
    assert fail_data["payment_status"] == "Failed"
    assert fail_data["updated_hub_load"] == 1

    conn = db.get_connection()
    try:
        o_row = conn.execute(
            "SELECT order_status, payment_status FROM orders WHERE order_id = 1009;"
        ).fetchone()
        k_row = conn.execute(
            "SELECT active_orders_count FROM kitchen_capacity WHERE hub_id = 1;"
        ).fetchone()
        assert o_row["order_status"] == "DeliveryFailed"
        assert o_row["payment_status"] == "Failed"
        assert k_row["active_orders_count"] == 1
    finally:
        conn.close()
