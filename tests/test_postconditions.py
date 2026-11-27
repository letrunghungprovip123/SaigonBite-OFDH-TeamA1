"""
Use Case Post-condition Verification Suite (T-01 to T-20) for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Covers all 20 post-conditions across UC1 (Place an Order), UC2 (Manage Hubs & Capacity),
UC3 (Confirm or Reject an Incoming Order), and UC4 (Produce Management Reports).
"""

from __future__ import annotations

from datetime import date, datetime, timedelta
from decimal import Decimal

from fastapi.testclient import TestClient

from src.dao.db import DatabaseManager


# ----------------------------------------------------------------------------
# UC1 — Place an Order (T-01 to T-05)
# ----------------------------------------------------------------------------
def test_T01_uc1_cod_quiet_hub_success(client: TestClient, db: DatabaseManager) -> None:
    """UC1 Post-condition 1 (Part 2 Sec 2.2): A Local COD order at Quiet Hub 1 (<=30% load) applies the 5% quiet-kitchen discount, locks the delivery address, and persists the order in PendingKitchen with PaymentTransaction(COD, Pending)."""
    quote_resp = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9101,
            "customer_type": "LOCAL",
            "customer_name": "Nguyen Van An",
            "customer_phone": "0901234567",
            "hub_id": 1,
            "items": [{"menu_item_id": 1, "quantity": 2, "item_notes": "It hanh"}],
            "delivery_address": "123 Le Loi, District 1",
            "delivery_district": "District 1",
            "delivery_lat": 10.7745,
            "delivery_lng": 106.7035,
        },
    )
    assert quote_resp.status_code == 200
    quote = quote_resp.json()
    assert quote["eligible"] is True
    assert quote["is_quiet_kitchen"] is True
    assert Decimal(str(quote["subtotal_amount"])) == Decimal("150000.00")
    assert Decimal(str(quote["delivery_fee"])) == Decimal("15000.00")
    assert Decimal(str(quote["quiet_discount"])) == Decimal("7500.00")
    assert Decimal(str(quote["final_total"])) == Decimal("157500.00")

    order_id = quote["order_id"]
    submit_resp = client.post(
        f"/api/uc1/orders/{order_id}/submit",
        json={
            "payment_method": "COD",
            "payment_channel": "CASH",
        },
    )
    assert submit_resp.status_code == 200
    conf = submit_resp.json()
    assert conf["order_status"] == "PendingKitchen"
    assert conf["payment_method"] == "COD"
    assert conf["payment_status"] == "Pending"
    assert conf["is_address_locked"] is True
    assert conf["collect_cash_on_delivery"] is True

    conn = db.get_connection()
    try:
        o_row = conn.execute(
            "SELECT order_status, payment_status, is_address_locked, quiet_discount, final_total FROM orders WHERE order_id = ?;",
            (order_id,),
        ).fetchone()
        assert o_row["order_status"] == "PendingKitchen"
        assert o_row["payment_status"] == "Pending"
        assert o_row["is_address_locked"] == 1
        assert Decimal(str(o_row["quiet_discount"])) == Decimal("7500.00")
        assert Decimal(str(o_row["final_total"])) == Decimal("157500.00")

        tx_row = conn.execute(
            "SELECT payment_method, payment_channel, payment_status, amount FROM payment_transactions WHERE order_id = ?;",
            (order_id,),
        ).fetchone()
        assert tx_row is not None
        assert tx_row["payment_method"] == "COD"
        assert tx_row["payment_channel"] == "CASH"
        assert tx_row["payment_status"] == "Pending"
        assert Decimal(str(tx_row["amount"])) == Decimal("157500.00")
    finally:
        conn.close()


def test_T02_uc1_online_approved_success(client: TestClient, db: DatabaseManager) -> None:
    """UC1 Post-condition 2 (Part 2 Sec 2.2): An approved Tourist ONLINE VISA payment transitions the order to PendingKitchen with payment_status=Confirmed, address locked, and gateway_ref persisted."""
    quote_resp = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9102,
            "customer_type": "TOURIST",
            "customer_name": "Alice Walker",
            "customer_passport": "US8822110",
            "hotel_name": "Rex Hotel",
            "room_number": "0401",
            "hub_id": 2,
            "items": [{"menu_item_id": 8, "quantity": 1}],
            "delivery_address": "141 Nguyen Hue, District 1 (Rex Hotel, Room 0401)",
            "delivery_district": "District 1",
            "delivery_lat": 10.7757,
            "delivery_lng": 106.7011,
        },
    )
    assert quote_resp.status_code == 200
    quote = quote_resp.json()
    assert quote["eligible"] is True
    order_id = quote["order_id"]

    submit_resp = client.post(
        f"/api/uc1/orders/{order_id}/submit",
        json={
            "payment_method": "ONLINE",
            "payment_channel": "VISA",
            "simulate_gateway_result": "APPROVED",
        },
    )
    assert submit_resp.status_code == 200
    conf = submit_resp.json()
    assert conf["order_status"] == "PendingKitchen"
    assert conf["payment_method"] == "ONLINE"
    assert conf["payment_channel"] == "VISA"
    assert conf["payment_status"] == "Confirmed"
    assert conf["is_address_locked"] is True
    assert conf["gateway_ref"] is not None and conf["gateway_ref"].startswith("GW-VISA-")

    conn = db.get_connection()
    try:
        tx_row = conn.execute(
            "SELECT payment_status, gateway_ref FROM payment_transactions WHERE order_id = ?;",
            (order_id,),
        ).fetchone()
        assert tx_row["payment_status"] == "Confirmed"
        assert tx_row["gateway_ref"] == conf["gateway_ref"]
    finally:
        conn.close()


def test_T03_uc1_out_of_radius_or_busy_hub_blocked(client: TestClient, db: DatabaseManager) -> None:
    """UC1 Post-condition 3 (Part 2 Sec 2.2): Delivery beyond max_radius_km (Cu Chi > 10 km) or targeting a Busy hub (Hub 3 at 16/20 >= 16) returns eligible=False, suggests alternative_quiet_hubs, and persists no kitchen order."""
    conn = db.get_connection()
    try:
        initial_order_count = conn.execute("SELECT COUNT(*) FROM orders;").fetchone()[0]
    finally:
        conn.close()

    # Case A: Cu Chi (> 10 km from Hub 1)
    cuchi_resp = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9103,
            "customer_type": "LOCAL",
            "customer_name": "Tran Cu Chi",
            "customer_phone": "0905556677",
            "hub_id": 1,
            "items": [{"menu_item_id": 1, "quantity": 1}],
            "delivery_address": "100 Tinh Lo 8, Cu Chi",
            "delivery_district": "Cu Chi",
            "delivery_lat": 10.9733,
            "delivery_lng": 106.4932,
        },
    )
    assert cuchi_resp.status_code == 200
    cuchi_data = cuchi_resp.json()
    assert cuchi_data["eligible"] is False
    assert cuchi_data["order_id"] is None
    assert cuchi_data["error_code"] == "OUT_OF_RADIUS"
    assert cuchi_data["distance_km"] > 10.0
    assert isinstance(cuchi_data["alternative_quiet_hubs"], list)

    # Case B: Busy Hub 3 (16/20 >= busy_threshold 16), within radius of Quiet Hub 1
    busy_resp = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9104,
            "customer_type": "LOCAL",
            "customer_name": "Le Quan Bay",
            "customer_phone": "0907778899",
            "hub_id": 3,
            "items": [{"menu_item_id": 1, "quantity": 1}],
            "delivery_address": "88 Nguyen Duc Canh, District 7",
            "delivery_district": "District 7",
            "delivery_lat": 10.7295,
            "delivery_lng": 106.7218,
        },
    )
    assert busy_resp.status_code == 200
    busy_data = busy_resp.json()
    assert busy_data["eligible"] is False
    assert busy_data["order_id"] is None
    assert busy_data["error_code"] == "HUB_OVERLOADED"
    alt_ids = [h["hub_id"] for h in busy_data["alternative_quiet_hubs"]]
    assert 1 in alt_ids
    assert any(h["is_quiet_kitchen"] for h in busy_data["alternative_quiet_hubs"])

    conn = db.get_connection()
    try:
        final_order_count = conn.execute("SELECT COUNT(*) FROM orders;").fetchone()[0]
        assert final_order_count == initial_order_count
    finally:
        conn.close()


def test_T04_uc1_voucher_validation_rules(client: TestClient) -> None:
    """UC1 Post-condition 4 (Part 2 Sec 2.2): Valid voucher SAIGON10 deducts 10,000.00 VND while expired (OLD2025), archived (ARCHIVED50), below min_order_value (TOURIST20 on <120k), and second voucher attempts are rejected without altering final_total."""
    quote_resp = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9105,
            "customer_type": "LOCAL",
            "customer_name": "Pham Voucher",
            "customer_phone": "0912223344",
            "hub_id": 1,
            "items": [{"menu_item_id": 1, "quantity": 1}],  # 75,000.00 VND (< 120,000)
            "delivery_address": "10 Le Loi, District 1",
            "delivery_district": "District 1",
            "delivery_lat": 10.7745,
            "delivery_lng": 106.7035,
        },
    )
    assert quote_resp.status_code == 200
    base_quote = quote_resp.json()
    order_id = base_quote["order_id"]
    base_total = Decimal(str(base_quote["final_total"]))
    # 75,000 + 15,000 - 3,750 (5% quiet) = 86,250.00
    assert base_total == Decimal("86250.00")

    for bad_code, expected_err in [
        ("OLD2025", "VOUCHER_EXPIRED"),
        ("ARCHIVED50", "VOUCHER_ARCHIVED"),
        ("TOURIST20", "BELOW_MIN_ORDER_VALUE"),
    ]:
        bad_resp = client.post(
            f"/api/uc1/orders/{order_id}/voucher",
            json={"voucher_code": bad_code},
        )
        assert bad_resp.status_code == 200
        bad_data = bad_resp.json()
        assert bad_data["eligible"] is False
        assert bad_data["error_code"] == expected_err
        assert Decimal(str(bad_data["final_total"])) == base_total

    # Apply valid SAIGON10 -> deducts 10,000.00 VND
    ok_resp = client.post(
        f"/api/uc1/orders/{order_id}/voucher",
        json={"voucher_code": "SAIGON10"},
    )
    assert ok_resp.status_code == 200
    ok_data = ok_resp.json()
    assert ok_data["eligible"] is True
    assert ok_data["voucher_code"] == "SAIGON10"
    assert Decimal(str(ok_data["voucher_discount"])) == Decimal("10000.00")
    discounted_total = Decimal(str(ok_data["final_total"]))
    assert discounted_total == base_total - Decimal("10000.00")

    # Second voucher attempt rejected -> final_total unchanged
    second_resp = client.post(
        f"/api/uc1/orders/{order_id}/voucher",
        json={"voucher_code": "SAIGON10"},
    )
    assert second_resp.status_code == 200
    second_data = second_resp.json()
    assert second_data["eligible"] is False
    assert second_data["error_code"] == "MAX_ONE_VOUCHER_ALLOWED"
    assert Decimal(str(second_data["final_total"])) == discounted_total


def test_T05_uc1_online_declined_retry_and_timeout(client: TestClient) -> None:
    """UC1 Post-condition 5 (Part 2 Sec 2.2): Declined ONLINE payment holds the order in PendingPayment with a +10 min retry_deadline excluded from UC3 kitchen queue; retry APPROVED moves to PendingKitchen while retry EXPIRED cancels the order."""
    # Order A: Declined -> Retry APPROVED
    q1 = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9106,
            "customer_type": "TOURIST",
            "customer_name": "John Retry",
            "customer_passport": "AU1122334",
            "hub_id": 1,
            "items": [{"menu_item_id": 1, "quantity": 1}],
            "delivery_address": "22 Dong Khoi, District 1",
            "delivery_district": "District 1",
            "delivery_lat": 10.7745,
            "delivery_lng": 106.7035,
        },
    ).json()
    oid1 = q1["order_id"]

    declined = client.post(
        f"/api/uc1/orders/{oid1}/submit",
        json={
            "payment_method": "ONLINE",
            "payment_channel": "VISA",
            "simulate_gateway_result": "DECLINED",
        },
    )
    assert declined.status_code == 200
    d1 = declined.json()
    assert d1["order_status"] == "PendingPayment"
    assert d1["payment_status"] == "Failed"
    assert d1["retry_deadline"] is not None
    deadline_dt = datetime.fromisoformat(d1["retry_deadline"])
    assert deadline_dt > datetime.now() + timedelta(minutes=8)

    # Not visible in UC3 kitchen queue while in PendingPayment
    queue_before = client.get("/api/uc3/hubs/1/queue").json()
    assert all(item["order_id"] != oid1 for item in queue_before)

    # Retry APPROVED -> PendingKitchen
    retry_ok = client.post(
        f"/api/uc1/orders/{oid1}/retry-payment",
        json={"payment_channel": "MASTERCARD", "simulate_gateway_result": "APPROVED"},
    )
    assert retry_ok.status_code == 200
    r1 = retry_ok.json()
    assert r1["order_status"] == "PendingKitchen"
    assert r1["payment_status"] == "Confirmed"
    assert r1["gateway_ref"] is not None

    queue_after = client.get("/api/uc3/hubs/1/queue").json()
    assert any(item["order_id"] == oid1 and item["order_status"] == "PendingKitchen" for item in queue_after)

    # Order B: Declined -> Retry EXPIRED -> Cancelled
    q2 = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9107,
            "customer_type": "TOURIST",
            "customer_name": "Marie Timeout",
            "customer_passport": "FR9988776",
            "hub_id": 1,
            "items": [{"menu_item_id": 2, "quantity": 1}],
            "delivery_address": "50 Nguyen Hue, District 1",
            "delivery_district": "District 1",
            "delivery_lat": 10.7745,
            "delivery_lng": 106.7035,
        },
    ).json()
    oid2 = q2["order_id"]
    client.post(
        f"/api/uc1/orders/{oid2}/submit",
        json={
            "payment_method": "ONLINE",
            "payment_channel": "VISA",
            "simulate_gateway_result": "DECLINED",
        },
    )
    retry_exp = client.post(
        f"/api/uc1/orders/{oid2}/retry-payment",
        json={"simulate_gateway_result": "EXPIRED"},
    )
    assert retry_exp.status_code == 200
    r2 = retry_exp.json()
    assert r2["order_status"] == "Cancelled"
    assert r2["payment_status"] == "Failed"


# ----------------------------------------------------------------------------
# UC2 — Manage Hubs & Kitchen Capacity (T-06 to T-10)
# ----------------------------------------------------------------------------
def test_T06_uc2_create_hub_persists_active_zero_load(client: TestClient) -> None:
    """UC2 Post-condition 1 (Part 2 Sec 2.2): Creating a valid Hub persists the Hub and its 1:1 KitchenCapacity with active_orders_count=0, operating_status=Active, and a CREATE_HUB entry in admin_audit_logs."""
    resp = client.post(
        "/api/uc2/hubs",
        json={
            "hub": {
                "hub_name": "SaigonBite Hub BT - Phan Xich Long",
                "district": "Binh Thanh",
                "address": "210 Phan Xich Long, Binh Thanh, HCMC",
                "latitude": 10.7991,
                "longitude": 106.6902,
                "max_radius_km": 10.0,
            },
            "capacity": {
                "max_concurrent_orders": 25,
                "busy_threshold": 20,
                "quiet_incentive_rate": 0.05,
            },
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["success"] is True
    hub = data["hub"]
    assert hub["active_orders_count"] == 0
    assert hub["operating_status"] == "Active"
    assert hub["is_archived"] is False
    assert hub["is_quiet_kitchen"] is True

    logs = client.get("/api/uc2/audit-logs").json()
    assert any(
        log["hub_id"] == hub["hub_id"] and log["action"] == "CREATE_HUB"
        for log in logs
    )


def test_T07_uc2_reject_duplicate_name_or_invalid_thresholds(
    client: TestClient, db: DatabaseManager
) -> None:
    """UC2 Post-condition 2 (Part 2 Sec 2.2): Case-insensitive duplicate hub names and invalid capacity thresholds (busy_threshold > max_concurrent_orders) return HTTP 400 with DUPLICATE_HUB_NAME / INVALID_CAPACITY_THRESHOLDS and leave the DB unchanged."""
    conn = db.get_connection()
    try:
        before_cnt = conn.execute("SELECT COUNT(*) FROM hubs;").fetchone()[0]
    finally:
        conn.close()

    dup_resp = client.post(
        "/api/uc2/hubs",
        json={
            "hub": {
                "hub_name": "saigonbite hub q1 - ben thanh",
                "district": "District 1",
                "address": "99 Le Loi, District 1, HCMC",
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
    assert dup_resp.status_code == 400
    assert dup_resp.json()["error_code"] == "DUPLICATE_HUB_NAME"

    bad_cap_resp = client.post(
        "/api/uc2/hubs",
        json={
            "hub": {
                "hub_name": "SaigonBite Hub D5 - Nguyen Trai",
                "district": "District 5",
                "address": "300 Nguyen Trai, District 5, HCMC",
                "latitude": 10.7540,
                "longitude": 106.6780,
                "max_radius_km": 10.0,
            },
            "capacity": {
                "max_concurrent_orders": 15,
                "busy_threshold": 20,
                "quiet_incentive_rate": 0.05,
            },
        },
    )
    assert bad_cap_resp.status_code == 400
    assert bad_cap_resp.json()["error_code"] == "INVALID_CAPACITY_THRESHOLDS"

    conn = db.get_connection()
    try:
        after_cnt = conn.execute("SELECT COUNT(*) FROM hubs;").fetchone()[0]
        assert after_cnt == before_cnt
    finally:
        conn.close()


def test_T08_uc2_filter_hubs_by_operating_status(client: TestClient) -> None:
    """UC2 Post-condition 3 (Part 2 Sec 2.2): getHubList filters Hubs accurately across ALL, Active, Busy, Inactive, and Archived statuses."""
    # Initially: Hub 1 Active, Hub 2 Active, Hub 3 Busy, Hub 4 Inactive
    assert len(client.get("/api/uc2/hubs?status_filter=ALL").json()) == 4
    active_hubs = client.get("/api/uc2/hubs?status_filter=Active").json()
    assert {h["hub_id"] for h in active_hubs} == {1, 2}
    busy_hubs = client.get("/api/uc2/hubs?status_filter=Busy").json()
    assert {h["hub_id"] for h in busy_hubs} == {3}
    inactive_hubs = client.get("/api/uc2/hubs?status_filter=Inactive").json()
    assert {h["hub_id"] for h in inactive_hubs} == {4}
    assert client.get("/api/uc2/hubs?status_filter=Archived").json() == []

    # Archive Hub 4 and verify Archived filter returns Hub 4 while Inactive becomes empty
    arch = client.post(
        "/api/uc2/hubs/4/archive",
        json={"archive_reason": "End of lease"},
    )
    assert arch.status_code == 200
    archived_hubs = client.get("/api/uc2/hubs?status_filter=Archived").json()
    assert {h["hub_id"] for h in archived_hubs} == {4}
    assert client.get("/api/uc2/hubs?status_filter=Inactive").json() == []
    assert len(client.get("/api/uc2/hubs?status_filter=ALL").json()) == 4


def test_T09_uc2_update_thresholds_recalculates_status(client: TestClient) -> None:
    """UC2 Post-condition 4 (Part 2 Sec 2.2): Updating capacity thresholds recalculates Hub operating_status dynamically (lowering Hub 2 busy_threshold to 10 at load=10 flips Active -> Busy; raising to 16 flips Busy -> Active)."""
    hub2_payload = {
        "hub_name": "SaigonBite Hub Q3 - Vo Van Tan",
        "district": "District 3",
        "address": "128 Vo Van Tan, Ward 6, District 3, HCMC",
        "latitude": 10.7769,
        "longitude": 106.6889,
        "max_radius_km": 10.0,
    }
    lower_resp = client.put(
        "/api/uc2/hubs/2",
        json={
            "hub": hub2_payload,
            "capacity": {
                "max_concurrent_orders": 20,
                "busy_threshold": 10,
                "quiet_incentive_rate": 0.05,
            },
        },
    )
    assert lower_resp.status_code == 200
    assert lower_resp.json()["hub"]["operating_status"] == "Busy"

    raise_resp = client.put(
        "/api/uc2/hubs/2",
        json={
            "hub": hub2_payload,
            "capacity": {
                "max_concurrent_orders": 20,
                "busy_threshold": 16,
                "quiet_incentive_rate": 0.05,
            },
        },
    )
    assert raise_resp.status_code == 200
    assert raise_resp.json()["hub"]["operating_status"] == "Active"


def test_T10_uc2_archive_and_suspend_lifecycle_guards(client: TestClient) -> None:
    """UC2 Post-condition 5 (Part 2 Sec 2.2): Archiving or suspending Hub 1 with active_orders_count > 0 fails with ACTIVE_ORDERS_EXIST (400); Hub 4 (0 load) supports Activate -> Suspend -> Archive while retaining history."""
    arch_busy = client.post(
        "/api/uc2/hubs/1/archive",
        json={"archive_reason": "Attempt while busy"},
    )
    assert arch_busy.status_code == 400
    assert arch_busy.json()["error_code"] == "ACTIVE_ORDERS_EXIST"

    susp_busy = client.post(
        "/api/uc2/hubs/1/suspend",
        json={"reason": "Attempt while busy"},
    )
    assert susp_busy.status_code == 400
    assert susp_busy.json()["error_code"] == "ACTIVE_ORDERS_EXIST"

    # Hub 4 starts Inactive with 0 active orders: Activate -> Suspend -> Archive
    act_resp = client.post("/api/uc2/hubs/4/activate")
    assert act_resp.status_code == 200
    assert act_resp.json()["hub"]["operating_status"] == "Active"

    susp_resp = client.post(
        "/api/uc2/hubs/4/suspend",
        json={"reason": "Scheduled maintenance"},
    )
    assert susp_resp.status_code == 200
    assert susp_resp.json()["hub"]["operating_status"] == "Inactive"

    arch_resp = client.post(
        "/api/uc2/hubs/4/archive",
        json={"archive_reason": "Consolidated into Hub Q1"},
    )
    assert arch_resp.status_code == 200
    arch_hub = arch_resp.json()["hub"]
    assert arch_hub["is_archived"] is True
    assert arch_hub["operating_status"] == "Archived"
    assert arch_hub["archive_reason"] == "Consolidated into Hub Q1"

    # Retained in UC2 list & audit logs
    all_hubs = client.get("/api/uc2/hubs?status_filter=ALL").json()
    assert any(h["hub_id"] == 4 and h["is_archived"] is True for h in all_hubs)
    logs = client.get("/api/uc2/audit-logs").json()
    actions_h4 = {log["action"] for log in logs if log["hub_id"] == 4}
    assert {"ACTIVATE_HUB", "SUSPEND_HUB", "ARCHIVE_HUB"}.issubset(actions_h4)


# ----------------------------------------------------------------------------
# UC3 — Confirm or Reject an Incoming Order (T-11 to T-15)
# ----------------------------------------------------------------------------
def test_T11_uc3_kitchen_queue_and_pii_masking(client: TestClient) -> None:
    """UC3 Post-condition 1 (Part 2 Sec 2.2): The kitchen queue displays PendingKitchen orders for the assigned hub with zero raw PII, and get_order_details masks customer name, phone (090****766), passport (SG****23), and street address ([Masked Street])."""
    queue = client.get("/api/uc3/hubs/1/queue").json()
    pending_ids = {o["order_id"] for o in queue if o["order_status"] == "PendingKitchen"}
    assert {1006, 1007}.issubset(pending_ids)
    queue_text = str(queue)
    for raw_pii in ["0909887766", "SG4498123", "72 Le Thanh Ton", "141 Nguyen Hue", "Pham Quoc Bao", "Sophia Chen"]:
        assert raw_pii not in queue_text

    # Local order #1006
    d1006 = client.get("/api/uc3/orders/1006/details").json()
    assert d1006["masked_customer_name"] == "P*** B***"
    assert d1006["masked_phone"] == "090****766"
    assert d1006["masked_location"].startswith("[Masked Street]")
    assert "72 Le Thanh Ton" not in str(d1006)
    assert "0909887766" not in str(d1006)

    # Tourist order #1007
    d1007 = client.get("/api/uc3/orders/1007/details").json()
    assert d1007["masked_customer_name"] == "S*** C***"
    assert d1007["masked_passport"] == "SG****23"
    assert d1007["masked_location"].startswith("[Masked Street]")
    assert "141 Nguyen Hue" not in str(d1007)
    assert "SG4498123" not in str(d1007)


def test_T12_uc3_confirm_order_atomic_load_increment(
    client: TestClient, db: DatabaseManager
) -> None:
    """UC3 Post-condition 2 (Part 2 Sec 2.2): Confirming PendingKitchen order #1006 transitions it to Preparing, records confirmed_at, and atomically increments Hub 1 active_orders_count from 2 to 3 while maintaining Hub operating_status."""
    resp = client.post("/api/uc3/orders/1006/confirm")
    assert resp.status_code == 200
    data = resp.json()
    assert data["success"] is True
    assert data["order_status"] == "Preparing"
    assert data["confirmed_at"] is not None
    assert data["updated_hub_load"] == 3
    assert data["hub_status"] == "Active"

    conn = db.get_connection()
    try:
        o_row = conn.execute(
            "SELECT order_status, confirmed_at FROM orders WHERE order_id = 1006;"
        ).fetchone()
        k_row = conn.execute(
            "SELECT active_orders_count FROM kitchen_capacity WHERE hub_id = 1;"
        ).fetchone()
        assert o_row["order_status"] == "Preparing"
        assert o_row["confirmed_at"] is not None
        assert k_row["active_orders_count"] == 3
    finally:
        conn.close()


def test_T13_uc3_confirm_blocked_when_not_pending_or_hub_full(
    client: TestClient, db: DatabaseManager
) -> None:
    """UC3 Post-condition 3 (Part 2 Sec 2.2): Confirming an already Preparing order (#1009) or confirming when the Hub has reached max_concurrent_orders returns ORDER_NOT_ELIGIBLE (400) without incrementing active_orders_count."""
    # 1) Already Preparing (#1009 at Hub 1)
    r1 = client.post("/api/uc3/orders/1009/confirm")
    assert r1.status_code == 400
    assert r1.json()["error_code"] == "ORDER_NOT_ELIGIBLE"
    assert r1.json()["updated_hub_load"] == 2

    # 2) Hub 1 at max_concurrent_orders (set max=2, busy=2 since active_orders_count=2)
    cap_update = client.put(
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
                "max_concurrent_orders": 2,
                "busy_threshold": 2,
                "quiet_incentive_rate": 0.05,
            },
        },
    )
    assert cap_update.status_code == 200

    r2 = client.post("/api/uc3/orders/1006/confirm")
    assert r2.status_code == 400
    assert r2.json()["error_code"] == "ORDER_NOT_ELIGIBLE"
    assert r2.json()["updated_hub_load"] == 2

    conn = db.get_connection()
    try:
        o1006 = conn.execute("SELECT order_status FROM orders WHERE order_id = 1006;").fetchone()
        k1 = conn.execute("SELECT active_orders_count FROM kitchen_capacity WHERE hub_id = 1;").fetchone()
        assert o1006["order_status"] == "PendingKitchen"
        assert k1["active_orders_count"] == 2
    finally:
        conn.close()


def test_T14_uc3_reject_order_requires_reason_and_flags_refund(
    client: TestClient, db: DatabaseManager
) -> None:
    """UC3 Post-condition 4 (Part 2 Sec 2.2): Rejecting without a reason returns MISSING_REASON (400); rejecting confirmed ONLINE order #1007 with a reason sets Rejected, rejected_at, and payment_status=RefundPending on both orders and payment_transactions without changing active_orders_count."""
    empty_reason = client.post(
        "/api/uc3/orders/1007/reject",
        json={"rejection_reason": "   "},
    )
    assert empty_reason.status_code == 400
    assert empty_reason.json()["error_code"] == "MISSING_REASON"

    ok_reject = client.post(
        "/api/uc3/orders/1007/reject",
        json={"rejection_reason": "Out of grilled chicken stock"},
    )
    assert ok_reject.status_code == 200
    data = ok_reject.json()
    assert data["success"] is True
    assert data["order_status"] == "Rejected"
    assert data["payment_status"] == "RefundPending"
    assert data["rejected_at"] is not None
    assert data["updated_hub_load"] == 2

    conn = db.get_connection()
    try:
        o_row = conn.execute(
            "SELECT order_status, payment_status, rejected_at, rejection_reason FROM orders WHERE order_id = 1007;"
        ).fetchone()
        tx_row = conn.execute(
            "SELECT payment_status FROM payment_transactions WHERE order_id = 1007;"
        ).fetchone()
        k1 = conn.execute(
            "SELECT active_orders_count FROM kitchen_capacity WHERE hub_id = 1;"
        ).fetchone()
        assert o_row["order_status"] == "Rejected"
        assert o_row["payment_status"] == "RefundPending"
        assert o_row["rejected_at"] is not None
        assert o_row["rejection_reason"] == "Out of grilled chicken stock"
        assert tx_row["payment_status"] == "RefundPending"
        assert k1["active_orders_count"] == 2
    finally:
        conn.close()


def test_T15_uc3_archive_terminal_order_removes_from_queue(
    client: TestClient, db: DatabaseManager
) -> None:
    """UC3 Post-condition 5 (Part 2 Sec 2.2): Archiving terminal Rejected order #1010 removes it from the UC3 active queue while preserving its terminal order_status and historical record intact for UC4 reporting."""
    queue_before = client.get("/api/uc3/hubs/2/queue").json()
    assert any(o["order_id"] == 1010 for o in queue_before)

    arch_resp = client.post("/api/uc3/orders/1010/archive")
    assert arch_resp.status_code == 200
    arch_data = arch_resp.json()
    assert arch_data["success"] is True
    assert arch_data["order_status"] == "Rejected"

    queue_after = client.get("/api/uc3/hubs/2/queue").json()
    assert all(o["order_id"] != 1010 for o in queue_after)

    conn = db.get_connection()
    try:
        row = conn.execute(
            "SELECT is_archived, order_status, final_total FROM orders WHERE order_id = 1010;"
        ).fetchone()
        assert row is not None
        assert row["is_archived"] == 1
        assert row["order_status"] == "Rejected"
        assert Decimal(str(row["final_total"])) == Decimal("145000.00")
    finally:
        conn.close()

    # Cross-UC Regression Proof: UC4 rejected counts & delivered revenue remain intact after UC3 archive
    arch_delivered = client.post("/api/uc3/orders/1001/archive")
    assert arch_delivered.status_code == 200
    rpt_resp = client.post(
        "/api/uc4/reports",
        json={
            "report_type": "COMPREHENSIVE",
            "start_date": "2026-11-01",
            "end_date": date.today().isoformat(),
        },
    )
    assert rpt_resp.status_code == 200
    rpt = rpt_resp.json()
    assert rpt["total_rejected_orders"] == 1
    assert rpt["total_delivered_orders"] == 5
    assert Decimal(str(rpt["net_sales_amount"])) == Decimal("785000.00")


# ----------------------------------------------------------------------------
# UC4 — Produce Management Reports (T-16 to T-20)
# ----------------------------------------------------------------------------
def test_T16_uc4_report_delivered_sales_and_audit_log(
    client: TestClient, db: DatabaseManager
) -> None:
    """UC4 Post-condition 1 (Part 2 Sec 2.2): Generating a COMPREHENSIVE report calculates gross/discount/net sales strictly from Delivered orders with exact Decimal arithmetic (reconciliation_delta == 0.00), computes workload and delivery KPIs, and persists a record in report_audit_logs."""
    resp = client.post(
        "/api/uc4/reports",
        json={
            "report_type": "COMPREHENSIVE",
            "start_date": "2026-11-01",
            "end_date": date.today().isoformat(),
            "hub_filter_id": None,
        },
    )
    assert resp.status_code == 200
    rpt = resp.json()
    assert rpt["report_state"] == "Rendered"
    assert rpt["total_orders_in_period"] == 12
    assert rpt["total_delivered_orders"] == 5
    assert rpt["total_rejected_orders"] == 1
    assert rpt["total_failed_deliveries"] == 1

    # Seed Delivered orders: 1001..1005
    # Subtotals+Fees: (140k+15k) + (160k+25k) + (110k+15k) + (150k+30k) + (180k+15k) = 840,000.00
    # Discounts: 7k + 18k + 0 + 10k + 20k = 55,000.00
    # Net: 148k + 167k + 125k + 170k + 175k = 785,000.00
    assert Decimal(str(rpt["gross_sales_amount"])) == Decimal("840000.00")
    assert Decimal(str(rpt["total_discount_amount"])) == Decimal("55000.00")
    assert Decimal(str(rpt["net_sales_amount"])) == Decimal("785000.00")
    assert Decimal(str(rpt["reconciliation_delta"])) == Decimal("0.00")
    assert rpt["acceptance_rate_pct"] > 0.0
    assert rpt["peak_utilization_pct"] == 80.0
    assert rpt["delivery_success_rate_pct"] == round((5 / 6) * 100.0, 2)

    logs = client.get("/api/uc4/audit-logs").json()
    assert any(log["report_id"] == rpt["report_id"] and log["report_state"] == "Rendered" for log in logs)


def test_T17_uc4_filter_by_hub_including_archived(client: TestClient) -> None:
    """UC4 Post-condition 2 (Part 2 Sec 2.2): Archiving a Hub preserves it in /api/uc4/filters for historical accuracy, and hub_filter_id accurately scopes metrics and per-hub breakdown to that hub."""
    arch_resp = client.post(
        "/api/uc2/hubs/4/archive",
        json={"archive_reason": "Archived for UC4 historical filter verification"},
    )
    assert arch_resp.status_code == 200

    filters = client.get("/api/uc4/filters").json()
    hub_map = {h["hub_id"]: h for h in filters["hubs"]}
    assert 4 in hub_map
    assert hub_map[4]["is_archived"] is True
    assert hub_map[4]["operating_status"] == "Archived"

    # Filter report strictly to Hub 1 (Delivered: 1001=148,000 + 1002=167,000 = 315,000.00)
    rpt_resp = client.post(
        "/api/uc4/reports",
        json={
            "report_type": "COMPREHENSIVE",
            "start_date": "2026-11-01",
            "end_date": date.today().isoformat(),
            "hub_filter_id": 1,
        },
    )
    assert rpt_resp.status_code == 200
    rpt = rpt_resp.json()
    assert rpt["hub_filter_id"] == 1
    assert rpt["total_delivered_orders"] == 2
    assert Decimal(str(rpt["net_sales_amount"])) == Decimal("315000.00")
    assert len(rpt["hub_breakdown"]) == 1
    assert rpt["hub_breakdown"][0]["hub_id"] == 1


def test_T18_uc4_invalid_date_range_rejected(client: TestClient) -> None:
    """UC4 Post-condition 3 (Part 2 Sec 2.2): Invalid criteria (start_date > end_date or end_date > today) are rejected with HTTP 400 INVALID_DATE_RANGE and perform zero aggregation or audit logging."""
    r1 = client.post(
        "/api/uc4/reports",
        json={
            "report_type": "COMPREHENSIVE",
            "start_date": date.today().isoformat(),
            "end_date": (date.today() - timedelta(days=5)).isoformat(),
        },
    )
    assert r1.status_code == 400
    assert r1.json()["detail"]["error_code"] == "INVALID_DATE_RANGE"

    r2 = client.post(
        "/api/uc4/reports",
        json={
            "report_type": "COMPREHENSIVE",
            "start_date": "2026-11-01",
            "end_date": (date.today() + timedelta(days=10)).isoformat(),
        },
    )
    assert r2.status_code == 400
    assert r2.json()["detail"]["error_code"] == "INVALID_DATE_RANGE"

    assert client.get("/api/uc4/audit-logs").json() == []


def test_T19_uc4_empty_dataset_zero_metrics_no_div_zero(client: TestClient) -> None:
    """UC4 Post-condition 4 (Part 2 Sec 2.2): Querying a period with zero orders (2025-01-01..2025-01-02) returns report_state=EmptyDataset, zeros all KPIs without division-by-zero errors, includes a notice, and persists an audit log."""
    resp = client.post(
        "/api/uc4/reports",
        json={
            "report_type": "COMPREHENSIVE",
            "start_date": "2025-01-01",
            "end_date": "2025-01-02",
        },
    )
    assert resp.status_code == 200
    rpt = resp.json()
    assert rpt["report_state"] == "EmptyDataset"
    assert rpt["total_orders_in_period"] == 0
    assert rpt["total_delivered_orders"] == 0
    assert Decimal(str(rpt["gross_sales_amount"])) == Decimal("0.00")
    assert Decimal(str(rpt["net_sales_amount"])) == Decimal("0.00")
    assert Decimal(str(rpt["reconciliation_delta"])) == Decimal("0.00")
    assert rpt["acceptance_rate_pct"] == 0.0
    assert rpt["peak_utilization_pct"] == 0.0
    assert rpt["delivery_success_rate_pct"] == 0.0
    assert rpt["avg_fulfilment_minutes"] == 0.0
    assert rpt["notice"]

    logs = client.get("/api/uc4/audit-logs").json()
    assert any(log["report_id"] == rpt["report_id"] and log["report_state"] == "EmptyDataset" for log in logs)


def test_T20_uc4_export_csv_bom_and_pdf(client: TestClient) -> None:
    """UC4 Post-condition 5 (Part 2 Sec 2.2): Exporting CSV returns UTF-8 BOM + exact net sales, exporting PDF returns valid %PDF- bytes, audit log state updates to Exported, unsupported formats return 400, and unknown report IDs return 404."""
    rpt = client.post(
        "/api/uc4/reports",
        json={
            "report_type": "COMPREHENSIVE",
            "start_date": "2026-11-01",
            "end_date": date.today().isoformat(),
        },
    ).json()
    report_id = rpt["report_id"]

    csv_resp = client.get(f"/api/uc4/reports/{report_id}/export?format=CSV")
    assert csv_resp.status_code == 200
    assert csv_resp.content.startswith(b"\xef\xbb\xbf")
    csv_text = csv_resp.content.decode("utf-8-sig")
    assert "785000.00" in csv_text
    assert report_id in csv_text

    pdf_resp = client.get(f"/api/uc4/reports/{report_id}/export?format=PDF")
    assert pdf_resp.status_code == 200
    assert pdf_resp.content.startswith(b"%PDF-")
    assert len(pdf_resp.content) > 1000

    logs = client.get("/api/uc4/audit-logs").json()
    matched = [l for l in logs if l["report_id"] == report_id]
    assert matched and matched[0]["report_state"] == "Exported"

    bad_fmt = client.get(f"/api/uc4/reports/{report_id}/export?format=XLSX")
    assert bad_fmt.status_code == 400
    assert bad_fmt.json()["detail"]["error_code"] == "UNSUPPORTED_FORMAT"

    not_found = client.get("/api/uc4/reports/RPT-UNKNOWN-999999/export?format=CSV")
    assert not_found.status_code == 404
    assert not_found.json()["detail"]["error_code"] == "REPORT_NOT_FOUND"
