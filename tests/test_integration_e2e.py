"""
End-to-End Integration Test across UC2 -> UC1 -> UC3 -> UC4 for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)
"""

from __future__ import annotations

from datetime import date
from decimal import Decimal

from fastapi.testclient import TestClient


def test_e2e_uc2_uc1_uc3_uc4_full_lifecycle(client: TestClient) -> None:
    """
    Verify full cross-use-case lifecycle:
    UC2 (create Hub) -> UC1 (quote + voucher + ONLINE submit) ->
    UC3 (PII-masked inspect + confirm + simulate-fulfilment DELIVERED) ->
    UC4 (filtered report reconciles exact final_total with 0.00 delta + CSV/PDF export).
    """
    # 1. UC2: Create a new active cloud-kitchen Hub in District 2 (Thu Duc)
    hub_resp = client.post(
        "/api/uc2/hubs",
        json={
            "hub": {
                "hub_name": "SaigonBite Hub E2E - Sala",
                "district": "Thu Duc",
                "address": "10 Mai Chi Tho, An Loi Dong, Thu Duc, HCMC",
                "latitude": 10.7722,
                "longitude": 106.7225,
                "max_radius_km": 10.0,
            },
            "capacity": {
                "max_concurrent_orders": 12,
                "busy_threshold": 9,
                "quiet_incentive_rate": 0.05,
            },
        },
    )
    assert hub_resp.status_code == 200
    hub_data = hub_resp.json()
    assert hub_data["success"] is True
    hub_id = hub_data["hub"]["hub_id"]
    assert hub_data["hub"]["operating_status"] == "Active"
    assert hub_data["hub"]["active_orders_count"] == 0

    # 2. UC1: Quote + Apply Voucher + Submit ONLINE VISA Approved
    quote_resp = client.post(
        "/api/uc1/quotations",
        json={
            "customer_id": 9901,
            "customer_type": "TOURIST",
            "customer_name": "David Miller",
            "customer_passport": "CA7788991",
            "hotel_name": "Mia Saigon",
            "room_number": "0308",
            "hub_id": hub_id,
            "items": [
                {"menu_item_id": 8, "quantity": 1, "item_notes": "Extra avocado"},
                {"menu_item_id": 6, "quantity": 1},
            ],
            "delivery_address": "12 Mai Chi Tho, Thu Duc (Mia Saigon, Room 0308)",
            "delivery_district": "Thu Duc",
            "delivery_lat": 10.7740,
            "delivery_lng": 106.7250,
        },
    )
    assert quote_resp.status_code == 200
    quote = quote_resp.json()
    assert quote["eligible"] is True
    assert quote["is_quiet_kitchen"] is True
    order_id = quote["order_id"]
    # Subtotal = 110,000 + 35,000 = 145,000; quiet 5% = 7,250; dist < 3km -> fee 15,000
    assert Decimal(str(quote["subtotal_amount"])) == Decimal("145000.00")
    assert Decimal(str(quote["quiet_discount"])) == Decimal("7250.00")

    voucher_resp = client.post(
        f"/api/uc1/orders/{order_id}/voucher",
        json={"voucher_code": "TOURIST20"},
    )
    assert voucher_resp.status_code == 200
    v_quote = voucher_resp.json()
    assert v_quote["eligible"] is True
    assert Decimal(str(v_quote["voucher_discount"])) == Decimal("20000.00")
    expected_final_total = Decimal(str(v_quote["final_total"]))
    # 145,000 + 15,000 - (7,250 + 20,000) = 132,750.00
    assert expected_final_total == Decimal("132750.00")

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
    assert conf["payment_status"] == "Confirmed"
    assert conf["is_address_locked"] is True

    # 3. UC3: Inspect masked details -> Confirm -> Simulate Fulfilment DELIVERED
    details_resp = client.get(f"/api/uc3/orders/{order_id}/details")
    assert details_resp.status_code == 200
    details = details_resp.json()
    assert details["masked_customer_name"] == "D*** M***"
    assert details["masked_passport"] == "CA****91"
    assert details["masked_location"].startswith("[Masked Street]")
    assert "CA7788991" not in str(details)
    assert "12 Mai Chi Tho" not in str(details)

    confirm_resp = client.post(f"/api/uc3/orders/{order_id}/confirm")
    assert confirm_resp.status_code == 200
    assert confirm_resp.json()["order_status"] == "Preparing"
    assert confirm_resp.json()["updated_hub_load"] == 1

    fulfil_resp = client.post(
        f"/api/uc3/orders/{order_id}/simulate-fulfilment?outcome=DELIVERED"
    )
    assert fulfil_resp.status_code == 200
    fulfil = fulfil_resp.json()
    assert fulfil["order_status"] == "Delivered"
    assert fulfil["updated_hub_load"] == 0

    # 4. UC4: Generate report for this Hub & verify exact reconciliation + CSV/PDF exports
    today_str = date.today().isoformat()
    rpt_resp = client.post(
        "/api/uc4/reports",
        json={
            "report_type": "COMPREHENSIVE",
            "start_date": today_str,
            "end_date": today_str,
            "hub_filter_id": hub_id,
        },
    )
    assert rpt_resp.status_code == 200
    rpt = rpt_resp.json()
    assert rpt["report_state"] == "Rendered"
    assert rpt["total_delivered_orders"] == 1
    assert Decimal(str(rpt["net_sales_amount"])) == expected_final_total
    assert Decimal(str(rpt["reconciliation_delta"])) == Decimal("0.00")

    csv_export = client.get(f"/api/uc4/reports/{rpt['report_id']}/export?format=CSV")
    assert csv_export.status_code == 200
    assert csv_export.content.startswith(b"\xef\xbb\xbf")
    assert "132750.00" in csv_export.content.decode("utf-8-sig")

    pdf_export = client.get(f"/api/uc4/reports/{rpt['report_id']}/export?format=PDF")
    assert pdf_export.status_code == 200
    assert pdf_export.content.startswith(b"%PDF-")
