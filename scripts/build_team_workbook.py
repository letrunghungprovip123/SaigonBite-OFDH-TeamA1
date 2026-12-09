"""Build Team A1's completed RAD Team Workbook from the official template.

Reads:
- /Users/hung123/Downloads/RAD_Sem01_2627_Team_Workbook_Template.xlsx
- docs/test_evidence/test_results.csv

Writes:
- submission/TeamA1_RAD_Team_Workbook.xlsx

All existing formula cells (starting with '=') and embedded Burndown charts
are strictly preserved untouched.
"""

from __future__ import annotations

import csv
import math
import shutil
import xml.etree.ElementTree as ET
import zipfile
from copy import copy
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Any

import openpyxl
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = Path("/Users/hung123/Downloads/RAD_Sem01_2627_Team_Workbook_Template.xlsx")
OUTPUT_PATH = REPO_ROOT / "submission" / "TeamA1_RAD_Team_Workbook.xlsx"
TEST_CSV_PATH = REPO_ROOT / "docs" / "test_evidence" / "test_results.csv"

STUDENT_ID = "522H0032"
AUTHOR_NAME = "Le Trung Hung"
REPO_URL = "https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1"
FIGMA_KEY = "gkbqR6zUI61bO64CfhfAnH"
DATE_FMT = r"dd\-mmm\-yy"


def dt(year: int, month: int, day: int) -> datetime:
    """Create a midnight datetime matching openpyxl's Excel date representation."""
    return datetime(year, month, day, 0, 0)


def set_cell(ws: Worksheet, coord: str, value: Any, *, is_date: bool = False) -> None:
    """Safely assign a value to a non-formula cell while preserving template formatting."""
    cell = ws[coord]
    if isinstance(cell.value, str) and cell.value.startswith("="):
        raise RuntimeError(
            f"Refusing to overwrite formula cell {ws.title}!{coord}: {cell.value}"
        )
    cell.value = value
    if is_date or isinstance(value, datetime):
        cell.number_format = DATE_FMT
    if cell.alignment is not None:
        al = copy(cell.alignment)
        al.wrap_text = True
        cell.alignment = al


def adjust_row_heights(ws: Worksheet, start_row: int, end_row: int, cols: list[str]) -> None:
    """Increase row height when wrapped text exceeds the template's default height."""
    for r in range(start_row, end_row + 1):
        max_lines = 1
        for col_letter in cols:
            val = ws[f"{col_letter}{r}"].value
            if not isinstance(val, str) or val.startswith("="):
                continue
            width = ws.column_dimensions[col_letter].width or 14.0
            usable_chars = max(int(width * 0.9), 8)
            lines = 0
            for paragraph in val.splitlines() or [""]:
                lines += max(1, math.ceil(len(paragraph) / usable_chars))
            if lines > max_lines:
                max_lines = lines
        needed_height = max_lines * 14.5 + 6.0
        current = ws.row_dimensions[r].height or 15.0
        if needed_height > current:
            ws.row_dimensions[r].height = round(min(needed_height, 180.0), 1)


def populate_team_and_use_cases(wb: openpyxl.Workbook) -> None:
    ws = wb["Team & Use Cases"]
    set_cell(ws, "B4", "Team A1 (Solo approved; formerly Team F12 in Part 1-2)")
    set_cell(ws, "B5", "SaigonBite")

    # Member 1 (Solo approved arrangement covering UC1-UC4)
    set_cell(ws, "B9", AUTHOR_NAME)
    set_cell(ws, "C9", STUDENT_ID)
    set_cell(
        ws,
        "D9",
        "Solo Analyst, Architect, Scrum Master & Developer (UC1–UC4; lecturer-approved solo arrangement)",
    )
    set_cell(ws, "E9", "UC1 Place an Order")
    set_cell(ws, "F9", "UC2 Manage Hubs and Kitchen Capacity")
    set_cell(ws, "G9", "Yes")

    use_cases = [
        (
            15,
            "UC1 Place an Order (Candidate #3)",
            "Customer (Local / Foreign Tourist)",
            "(a) Ordering",
            "Implemented & Tested: validates 10 km Haversine radius and hub capacity, applies 5% quiet-kitchen discount and <=1 voucher, locks address, authorizes COD/ONLINE payment and 10-min retry.",
            "Tested",
        ),
        (
            16,
            "UC2 Manage Hubs and Kitchen Capacity (Candidate #13)",
            "Administrator",
            "(c) CRUD management",
            "Implemented & Tested: full CRUD/Suspend/Activate/Archive on cloud-kitchen hubs and capacity thresholds (maxConcurrentOrders, busyThreshold, quietIncentiveRate) with admin audit logs.",
            "Tested",
        ),
        (
            17,
            "UC3 Confirm or Reject an Incoming Order (Candidate #7)",
            "Kitchen Staff",
            "(b) Fulfilment",
            "Implemented & Tested: incoming queue with strict PII masking (NFR-04), atomic Confirm + load increment (NFR-03), mandatory Reject reason + RefundPending, A-06 5-min alert, and archive.",
            "Tested",
        ),
        (
            18,
            "UC4 Produce Management Reports (Candidate #16)",
            "Manager",
            "(d) Reports",
            "Implemented & Tested: date-range and hub-filtered Delivered sales, workload & delivery KPIs (VND 0.00 delta), EmptyDataset handling, report audit log, and CSV/PDF export.",
            "Tested",
        ),
    ]
    for row, name, actor, group, desc, status in use_cases:
        set_cell(ws, f"B{row}", name)
        set_cell(ws, f"C{row}", actor)
        set_cell(ws, f"D{row}", group)
        set_cell(ws, f"E{row}", desc)
        set_cell(ws, f"F{row}", STUDENT_ID)
        set_cell(ws, f"H{row}", status)

    adjust_row_heights(ws, 9, 18, ["B", "C", "D", "E", "F"])


def populate_client_qa(wb: openpyxl.Workbook) -> None:
    ws = wb["Client Q&A"]
    rows = [
        (
            5,
            "Pricing",
            "What are the service radius limit, base delivery fee, per-km surcharge, and partial-kilometre rounding rule above 3 km?",
            "UC1, FR-02, FR-04",
            "Case study omits numeric radius, delivery fee tiers, fractional-km rounding, and quiet vs voucher discount order.",
            "Team Baseline (not yet confirmed by client): 10.0 km max radial distance; VND 15,000 up to 3.0 km + VND 5,000/km above 3.0 km. Sprint 2 DR-06 locks partial km above 3.0 km to ceil() and applies Quiet 5% before <=1 voucher.",
            "High",
            "Submitted",
            "A-02, A-12",
        ),
        (
            6,
            "Business rule",
            "What numeric thresholds define a Hub's busy blocking limit and the quiet-kitchen incentive eligibility?",
            "UC1, UC2, FR-03, FR-08",
            "Without explicit thresholds, UC1 overload blocking and UC2 capacity validation cannot be deterministically tested.",
            "Team Baseline (not yet confirmed by client): Default maxConcurrentOrders = 20, busyThreshold = 16 (80% blocks new orders), and quietIncentiveRate = 5% when active load <= 30% of max capacity.",
            "High",
            "Submitted",
            "A-01, A-10",
        ),
        (
            7,
            "Payment",
            "Which payment methods and customer profile fields apply to Local vs Foreign Tourist customers, and how long is an online payment decline held?",
            "UC1, FR-01, FR-06, FR-07",
            "Prevents unpaid online orders from reaching the kitchen while clarifying tourist hotel delivery and card retry behaviour.",
            "Team Baseline (not yet confirmed by client): Locals use Vietnamese phone + street address (CASH/COD or VNPAY/MOMO); Tourists use passport + hotel/room (VISA/MASTERCARD + CASH per DR-02). Declined ONLINE orders stay in PendingPayment for 10 min.",
            "High",
            "Submitted",
            "A-03, A-07, A-08",
        ),
        (
            8,
            "Order process",
            "Does a 5-minute kitchen SLA auto-reject pending orders or only raise an alert, and how are captured online payments flagged on rejection?",
            "UC3, FR-11, FR-12",
            "Auto-rejecting orders without staff decision could cancel valid meals; refund flags are needed for finance reconciliation.",
            "Team Baseline (not yet confirmed by client): 5-minute timer raises an attention alert only (no auto-reject, A-06/DR-05). Rejection requires non-empty rejectionReason and sets paymentStatus = RefundPending for captured online payments without incrementing load.",
            "High",
            "Submitted",
            "A-04, A-06, A-11",
        ),
        (
            9,
            "Reports",
            "Which order statuses count toward UC4 net sales revenue, and how should empty date ranges be handled?",
            "UC4, FR-13, NFR-02, NFR-05",
            "Including Cancelled or Rejected orders would inflate revenue; empty queries risk division-by-zero errors.",
            "Team Baseline (not yet confirmed by client): Net sales count strictly Delivered orders within [startDate, endDate] using exact Decimal arithmetic (VND 0.00 delta); empty periods return EmptyDataset with zeroed KPIs and an audit log.",
            "Medium",
            "Submitted",
            "A-05",
        ),
    ]
    for row, cat, q, rel, why, prop, prio, status, aid in rows:
        set_cell(ws, f"B{row}", cat)
        set_cell(ws, f"C{row}", q)
        set_cell(ws, f"D{row}", rel)
        set_cell(ws, f"E{row}", why)
        set_cell(ws, f"F{row}", prop)
        set_cell(ws, f"G{row}", prio)
        set_cell(ws, f"H{row}", status)
        # Leave I & J (green lecturer cells) blank intentionally
        set_cell(ws, f"K{row}", aid)
        set_cell(ws, f"L{row}", STUDENT_ID)

    adjust_row_heights(ws, 5, 9, ["C", "D", "E", "F"])


def populate_assumption_log(wb: openpyxl.Workbook) -> None:
    ws = wb["Assumption Log"]
    assumptions = [
        (
            5,
            "Each hub stores configurable capacity parameters: maxConcurrentOrders (default 20), busyThreshold (default 16, or 80% load), and quietIncentiveRate (5% discount when active load <= 30% of max capacity).",
            "Case study mentions busy limits and quiet-kitchen incentives without specifying numeric values (not yet confirmed by client).",
            "Q2",
            "UC1, UC2, FR-03, FR-08",
            "Team decision (not confirmed)",
            dt(2026, 11, 5),
            "I 1.4.2; II 2.1; III 3.1–3.2",
        ),
        (
            6,
            "Baseline service radius is 10.0 km radial distance. Delivery fee is VND 15,000 up to 3.0 km plus VND 5,000 per additional km. At most one voucher may be applied.",
            "Deterministic quotation baseline needed for UC1 pricing model; rounding and stacking refined in DR-06 (not yet confirmed by client).",
            "Q1",
            "UC1, FR-02, FR-04, FR-05",
            "Team decision (not confirmed)",
            dt(2026, 11, 5),
            "I 1.4.2; II 2.1; III 3.1",
        ),
        (
            7,
            "Payment status tracks Pending, Confirmed, Failed, and RefundPending. Online orders remain in PendingPayment until gateway authorization succeeds (10-minute retry window) before entering PendingKitchen.",
            "Prevents kitchens from preparing unpaid online orders and handles card declines cleanly (not yet confirmed by client).",
            "Q3",
            "UC1, FR-06, FR-07",
            "Team decision (not confirmed)",
            dt(2026, 11, 5),
            "I 1.4.2; II 2.2.1; III 3.1",
        ),
        (
            8,
            "Kitchen rejection requires a non-empty rejectionReason, sets status to Rejected, leaves activeOrdersCount unchanged, flags captured online payments as RefundPending, and allows terminal records to be soft-archived.",
            "Ensures auditability for customer support and closes Order archive lifecycle in UC3 (not yet confirmed by client).",
            "Q4",
            "UC3, FR-12, NFR-03",
            "Team decision (not confirmed)",
            dt(2026, 11, 5),
            "I 1.4.2; II 2.2.3, 2.3",
        ),
        (
            9,
            "Management reports (UC4) compute net sales strictly from Delivered orders within [startDate, endDate], workload from confirmed vs rejected counts & peak utilization, and delivery KPIs from Delivered vs DeliveryFailed.",
            "Prevents cancelled/rejected orders from inflating revenue and avoids division-by-zero on EmptyDataset (not yet confirmed by client).",
            "Q5",
            "UC4, FR-13, NFR-05",
            "Team decision (not confirmed)",
            dt(2026, 11, 5),
            "I 1.4.2; II 2.2.4; III 3.4",
        ),
        (
            10,
            "A 5-minute PendingKitchen service target raises an attention alert badge only when an order awaits kitchen decision; expiry never auto-rejects the order or changes its status.",
            "Preserves staff control over confirm/reject decisions while surfacing SLA delays (proposed; not yet confirmed by client).",
            "Q4",
            "UC3, EV-11",
            "Team decision (not confirmed)",
            dt(2026, 11, 5),
            "I 1.4.2; II 2.2.3",
        ),
        (
            11,
            "[DR-01] Add payment_transactions table, PaymentTransaction entity, and PaymentDAO; persist Order, OrderLine, and PaymentTransaction before gateway authorization so declined ONLINE orders stay in PendingPayment.",
            "Resolves Part 2 Section 2.3.5 Domain Model vs UC1 DCD gap and closes PaymentTransaction CRUD coverage.",
            "Q3",
            "UC1, UC3, UC4, FR-07",
            "Team decision (not confirmed)",
            dt(2026, 11, 26),
            "IV 4.1, 4.3.1, 4.3.2",
        ),
        (
            12,
            "[DR-02] Enforce customer_type (LOCAL/TOURIST), channel rules (VNPAY/MOMO vs VISA/MASTERCARD + CASH), hotel/room fields, bilingual virtual_brands/menu_items/hub_menu_availability, and EN/VI UI toggle.",
            "Bridges Actor generalization from Part 2 Section 2.1.4 into concrete DB columns, DTO validation, and Web UI.",
            "Q3",
            "UC1, FR-01, FR-06",
            "Team decision (not confirmed)",
            dt(2026, 11, 26),
            "IV 4.1, 4.3.1, 4.3.3",
        ),
        (
            13,
            "[DR-03] Replace calculateDistanceKm(String) with GPS Haversine calculate_distance_km(delivery_lat, delivery_lng) against seeded HCMC Hub coordinates (hubs.latitude, hubs.longitude).",
            "Provides accurate radial distance calculations within 10.0 km radius and interactive Leaflet map rendering.",
            "Q1",
            "UC1, FR-02, NFR-01",
            "Team decision (not confirmed)",
            dt(2026, 11, 26),
            "IV 4.1, 4.3.5",
        ),
        (
            14,
            "[DR-04] Wire suspend_hub(hub_id, reason) and activate_hub(hub_id) across View/API/Controller/DAO plus admin_audit_logs table matching UC2 Activity & Hub State Machine.",
            "Part 2 UC2 had suspend/activate on Hub entity only without controller/form wiring or audit trail.",
            "Q2",
            "UC2, FR-08, FR-09",
            "Team decision (not confirmed)",
            dt(2026, 11, 26),
            "IV 4.1, 4.3.2, 4.3.5",
        ),
        (
            15,
            "[DR-05] Unify KitchenCapacity.increment_load() -> int and decrement_load() -> int; add simulate-sla (A-06 badge) and Fulfilment Simulator (markReady -> deliver/failDelivery) for end-to-end live verification.",
            "Resolves Part 2 return-type mismatch (void vs int) and enables live UC1 -> UC3 -> UC4 demonstration without out-of-scope Shipper UI.",
            "Q4",
            "UC2, UC3, UC4, NFR-03",
            "Team decision (not confirmed)",
            dt(2026, 11, 26),
            "IV 4.1, 4.3.6",
        ),
        (
            16,
            "[DR-06] Finalize Rule A-02 pricing: partial km above 3.0 km rounds up via math.ceil(); Quiet-Kitchen 5% discount (when load <= 30%) applies first on subtotal, followed by at most 1 Voucher (finalTotal >= 0.00) with exact Decimal/xu math.",
            "Closes open rounding & discount-stacking questions from A-02 and guarantees NFR-05 VND 0.00 reconciliation delta.",
            "Q1",
            "UC1, UC4, FR-04, FR-05, NFR-05",
            "Team decision (not confirmed)",
            dt(2026, 11, 26),
            "IV 4.1, 4.3.5; V 5.1",
        ),
    ]
    for row, assump, reason, qid, affects, conf, d, sec in assumptions:
        set_cell(ws, f"B{row}", assump)
        set_cell(ws, f"C{row}", reason)
        set_cell(ws, f"D{row}", qid)
        set_cell(ws, f"E{row}", affects)
        set_cell(ws, f"F{row}", conf)
        set_cell(ws, f"G{row}", d, is_date=True)
        set_cell(ws, f"H{row}", sec)

    adjust_row_heights(ws, 5, 16, ["B", "C", "E", "H"])


def populate_iteration_plan(wb: openpyxl.Workbook) -> None:
    ws = wb["Iteration Plan"]
    iterations = [
        (
            5,
            "Planning Sprint (Part 1): Business Vision, Q1–Q5, A-01–A-06, User Stories & Risks",
            "US-01..US-09 (UC1–UC4)",
            "System Vision, Stakeholder Table, Client Q&A (Q1–Q5), Assumptions (A-01..A-06), Backlog, Part 1 Proposal & Video",
            dt(2026, 10, 21),
            dt(2026, 11, 8),
            "Done",
        ),
        (
            6,
            "Sprint 1 (Part 2): Business Processes, Events Table, Actor Hierarchy & Domain Model",
            "UC1–UC4",
            "Business Flowchart, 5-Swimlane Activity, Events Table (EV-01..EV-13), Use Case Diagram, Domain Model Class Diagram",
            dt(2026, 11, 9),
            dt(2026, 11, 12),
            "Done",
        ),
        (
            7,
            "Sprint 1 (Part 2): Detailed Use Case Analysis, State Machines & CRUD Audit",
            "US-01..US-09 (UC1–UC4)",
            "Fully Developed UC1–UC4 Descriptions, Activity Diagrams, SSDs, State Machines, Cross-Actor CRUD Verification",
            dt(2026, 11, 11),
            dt(2026, 11, 14),
            "Done",
        ),
        (
            8,
            "Sprint 1 (Part 2): Three-Layer Object-Oriented Design & Part 2 Report",
            "UC1–UC4",
            "UC1–UC4 3-Layer DCDs, CRC Cards, Multilayer Sequence Diagrams, Part 2 BRS/SRS Report (Secs I–III) & Slides",
            dt(2026, 11, 13),
            dt(2026, 11, 16),
            "Done",
        ),
        (
            9,
            "Sprint 2 (Part 3): SQL Schema, 4-Layer OOP Backend, Culinary OS UI v2.0 & Figma Kit",
            "US-01..US-09 (UC1–UC4)",
            "11-table SQL DDL & HCMC Seed, Contracts (DR-01..DR-06), 4-layer FastAPI code, Culinary OS Web UI v2.0, 3-page Figma Kit, UML Figs 4.1–4.7",
            dt(2026, 11, 17),
            dt(2026, 11, 26),
            "Done",
        ),
        (
            10,
            "Sprint 2 & Sprint 3 (Part 3 Testing & Final Submission): Verification, Final Report, Slides, Marking & Release",
            "US-01..US-10 (UC1–UC4)",
            "20 Post-Condition Tests + 1 E2E (0.103s) + 2 Gate 1 + 5 NFR Benchmarks + 6 Audit Edge-Case Regressions (34/34 PASS), 16 .puml + 16 .png UML models (Parts 1–3), Fresh Emerald v3.1 UI, Exec Summary & Conclusions, Marking Workbook, Final 16-Slide UC1 Deck & 13:30 Transcript, GitHub Tags v1.0 & v2.0 (21 commits)",
            dt(2026, 11, 25),
            dt(2026, 12, 8),
            "Done",
        ),
    ]
    for row, goal, stories, deliv, s_dt, e_dt, status in iterations:
        set_cell(ws, f"B{row}", goal)
        set_cell(ws, f"C{row}", stories)
        set_cell(ws, f"D{row}", deliv)
        set_cell(ws, f"E{row}", s_dt, is_date=True)
        set_cell(ws, f"F{row}", e_dt, is_date=True)
        set_cell(ws, f"G{row}", status)

    day_plan = [
        (14, "Agree system vision, 4-UC portfolio scope (Groups a–d) & solo governance", STUDENT_ID, "System Vision & Org/Gantt outline", dt(2026, 11, 3), "Yes", "Solo approved arrangement recorded"),
        (15, "Identify specification gaps and draft Client Q&A (Q1–Q5) & Assumption Log (A-01..A-06)", STUDENT_ID, "Client Q&A & Assumption Log", dt(2026, 11, 4), "Yes", "Marked as Team Baseline pending reply"),
        (16, "Draft prioritized User Stories (US-01..US-09) & top-5 Risk Register (R-01..R-05)", STUDENT_ID, "Backlog & Risks sheet", dt(2026, 11, 5), "Yes", "Mapped across Iterations 2–5"),
        (17, "Draft Requirements List (FR-01..FR-13, NFR-01..NFR-05) & Business Flowchart", STUDENT_ID, "Requirements List & Flowchart", dt(2026, 11, 6), "Yes", "Quantified NFR targets"),
        (18, "Cross-check 6-Iteration roadmap & Part 1 consistency", STUDENT_ID, "Reviewed Part 1 Proposal", dt(2026, 11, 7), "Yes", "Aligned UC1–UC4 boundaries"),
        (19, "Prepare Part 1 proposal slides and walkthrough presentation", STUDENT_ID, "Part 1 Slides & Video", dt(2026, 11, 8), "Yes", "Completed Iteration 1 milestone"),
    ]
    for row, task, who, output, d, done, notes in day_plan:
        set_cell(ws, f"B{row}", task)
        set_cell(ws, f"C{row}", who)
        set_cell(ws, f"D{row}", output)
        set_cell(ws, f"E{row}", d, is_date=True)
        set_cell(ws, f"F{row}", done)
        set_cell(ws, f"G{row}", notes)

    adjust_row_heights(ws, 5, 19, ["B", "C", "D", "G"])


def populate_backlog_and_risks(wb: openpyxl.Workbook) -> None:
    ws = wb["Backlog & Risks"]
    # Stories US-01..US-10 matching Product Backlog (44 pts total; Priority mapped Must->High, Should->Medium per DV)
    stories = [
        (5, "As a customer, I want to select a hub, choose menu items, and enter my delivery address so that I can place a food delivery order.", "High", 2, "UC1", "Done"),
        (6, "As a customer, I want to see an itemized price quotation including delivery fees, quiet-kitchen incentives, and voucher discounts before submitting so that I know the exact amount to pay.", "High", 2, "UC1", "Done"),
        (7, "As a customer, I want the system to block hubs outside the 10 km radius or at full kitchen capacity and suggest nearby quiet hubs so that my order can be fulfilled promptly.", "High", 2, "UC1", "Done"),
        (8, "As an administrator, I want to create, view, update, and archive cloud-kitchen hub records so that platform location data stays accurate.", "High", 3, "UC2", "Done"),
        (9, "As an administrator, I want to configure each hub's maximum concurrent orders, busy threshold, and quiet-kitchen discount rate so that order intake matches kitchen staffing.", "High", 3, "UC2", "Done"),
        (10, "As kitchen staff, I want to inspect incoming orders with customer personal details masked and confirm or reject each order so that only feasible orders enter preparation.", "High", 3, "UC3", "Done"),
        (11, "As a manager, I want to generate a sales summary report for a chosen date range and hub filter so that I can track revenue from delivered orders.", "High", 4, "UC4", "Done"),
        (12, "As a manager, I want to inspect hub workload, acceptance rates, rejection counts, and delivery success metrics so that I can spot operational bottlenecks.", "High", 4, "UC4", "Done"),
        (13, "As kitchen staff, I want every order rejection to record a standardized reason and archive completed or rejected orders from the active shift view so that the queue stays clean and auditable.", "Medium", 3, "UC3", "Done"),
        (14, "As a solo developer, I want to finalize the Executive Summary, Conclusions, Self-Assessment Marking Workbook, UC1 3-Model Slides, Video Transcript, UML activation bars & GitHub v2.0 release so that Team A1 completes the Final submission.", "High", 6, "UC1–UC4", "Done"),
    ]
    for row, story, prio, it_num, uc, status in stories:
        set_cell(ws, f"B{row}", story)
        set_cell(ws, f"C{row}", prio)
        set_cell(ws, f"D{row}", it_num)
        set_cell(ws, f"E{row}", uc)
        set_cell(ws, f"F{row}", STUDENT_ID)
        set_cell(ws, f"G{row}", status)

    # Risks R-01..R-05 matching Part 2 Section 1.3 (preserve formula in column E!)
    risks = [
        (
            28,
            "Business thresholds for hub capacity, quiet-kitchen discounts, and distance fees are left open in the case study.",
            "High",
            "High",
            "Mitigated",
            "Parameterized maxRadiusKm, busyThreshold, quietIncentiveRate, and fee tiers inside Hub/KitchenCapacity entities; locked DR-06 rules in Sprint 2.",
        ),
        (
            29,
            "Persistent domain classes (Order, Hub) could fail the Section 2.3 CRUD verification gate if archive operations are missing.",
            "High",
            "High",
            "Mitigated",
            "Implemented soft-archive workflows in UC2 (archive_hub when active_orders_count == 0) and UC3 (archive_rejected_order) retaining UC4 history.",
        ),
        (
            30,
            "Readers may confuse end-to-end case study processes (courier dispatch, menu editing, office refunds) with the 4-use-case subsystem scope.",
            "Medium",
            "High",
            "Mitigated",
            "Marked subsystem boundaries explicitly in Sec 1.5, 1.6, 2.1.1, and added lightweight Fulfilment Simulator (DR-05) for E2E demo without scope creep.",
        ),
        (
            31,
            "Online payment failures could leave orders stuck or push unpaid orders into the kitchen queue.",
            "Medium",
            "High",
            "Mitigated",
            "Added PendingPayment state + 10-min retry window + PaymentDAO persist-before-gateway (DR-01); verified by T-05 (excluded from UC3 queue).",
        ),
        (
            32,
            "Method signatures and state names could drift across Activity, SSD, State Machine, Sequence, Design Class Diagrams, and Python code.",
            "Medium",
            "High",
            "Mitigated",
            "Frozen single source of truth in docs/CONTRACTS.md (DR-01..DR-06) + synced all 16 .puml / 16 .png UML models (Parts 1–3) 1-to-1 with src/ code (14,990 LOC / 40 files).",
        ),
    ]
    for row, desc, lik, imp, status, mit in risks:
        set_cell(ws, f"B{row}", desc)
        set_cell(ws, f"C{row}", lik)
        set_cell(ws, f"D{row}", imp)
        set_cell(ws, f"F{row}", STUDENT_ID)
        set_cell(ws, f"G{row}", status)
        set_cell(ws, f"H{row}", mit)

    adjust_row_heights(ws, 5, 32, ["B", "H"])


def populate_requirements_list(wb: openpyxl.Workbook) -> None:
    ws = wb["Requirements List"]
    # Column A has formula =IF(C5="","",C5&COUNTIF($C$5:C5,C5)) -> DO NOT TOUCH column A!
    reqs = [
        ("FR", "The system shall allow a customer to select a cloud-kitchen hub, specify menu item quantities, and enter a delivery address (Local or Tourist hotel) to initiate an order.", "High", "UC1", "FR-01 / Q3, DR-02", "Tested"),
        ("FR", "The system shall calculate the radial distance (Haversine) between the selected hub and the customer's delivery address and reject addresses exceeding maxRadiusKm (10.0 km).", "High", "UC1", "FR-02 / Q1, A-02, DR-03", "Tested"),
        ("FR", "The system shall block new order intake at any hub whose activeOrdersCount has reached or exceeded its configured busyThreshold and return a list of nearby available hubs.", "High", "UC1, UC2", "FR-03 / Q2, A-01", "Tested"),
        ("FR", "The system shall compute and display an itemized price quotation showing item subtotal, distance-based delivery fee (ceil above 3 km), automatic quiet-kitchen 5% discount (<=30% load), voucher discount, and final total.", "High", "UC1", "FR-04 / Q1, A-02, DR-06", "Tested"),
        ("FR", "The system shall allow at most one promotional voucher per order after verifying that the voucher is unarchived, unexpired, and meets the minimum order subtotal.", "High", "UC1", "FR-05 / A-02, DR-06", "Tested"),
        ("FR", "The system shall allow the customer to select a permitted payment method (COD or ONLINE channel), lock the delivery address upon submission, and place COD or gateway-confirmed ONLINE orders into PendingKitchen.", "High", "UC1", "FR-06 / Q3, A-03, DR-01, DR-02", "Tested"),
        ("FR", "The system shall hold failed online payment orders in the PendingPayment state for up to 10 minutes so the customer can retry payment before automatic cancellation.", "Medium", "UC1", "FR-07 / Q3, A-03, DR-01", "Tested"),
        ("FR", "The system shall allow an administrator to create a new hub, view hub lists filtered by operating status, suspend/activate hubs, and update profile details and kitchen capacity thresholds.", "High", "UC2", "FR-08 / Q2, A-01, DR-04", "Tested"),
        ("FR", "The system shall allow an administrator to soft-archive a hub (isArchived = true, operatingStatus = Archived) only when its activeOrdersCount equals zero.", "High", "UC2", "FR-09 / Case study, DR-04", "Tested"),
        ("FR", "The system shall allow kitchen staff to view the incoming PendingKitchen order queue for their assigned hub with customer phone numbers, passport IDs, and full street addresses masked.", "High", "UC3", "FR-10 / Case study, NFR-04", "Tested"),
        ("FR", "The system shall allow kitchen staff to confirm an eligible PendingKitchen order, transition it to Preparing, record confirmedAt, increment KitchenCapacity.activeOrdersCount by one, and reevaluate Hub status.", "High", "UC3", "FR-11 / Q4, A-04, DR-05", "Tested"),
        ("FR", "The system shall allow kitchen staff to reject a PendingKitchen order only when a non-empty rejectionReason is supplied, record rejectedAt, set paymentStatus = RefundPending for captured online payments, and archive eligible terminal orders.", "High", "UC3", "FR-12 / Q4, A-04, A-06", "Tested"),
        ("FR", "The system shall allow a manager to generate and export (PDF/CSV) management reports on net sales, hub workload, and delivery performance filtered by date range and hub, initializing zeroed metrics when no records match.", "High", "UC4", "FR-13 / Q5, A-05", "Tested"),
        ("NFR", "The system shall return distance validation and itemized checkout quotations within 1.5 seconds (p95) under 200 sequential/concurrent quotation requests (Verified: p95 = 7.27 ms).", "High", "UC1", "NFR-01 / test_nfrs.py", "Tested"),
        ("NFR", "The system shall aggregate and render management report datasets across up to 50,000 historical order records within 3.0 seconds (Verified: 161.83 ms for 50,012 rows).", "High", "UC4", "NFR-02 / test_nfrs.py", "Tested"),
        ("NFR", "The system shall commit Order confirmation and KitchenCapacity load increment in one atomic transaction; if either update fails, both roll back (Verified via fault injection).", "High", "UC2, UC3", "NFR-03 / test_nfrs.py", "Tested"),
        ("NFR", "The system shall mask customer Personally Identifiable Information (phone, passport, street address) on all kitchen queue APIs & UI views (Verified: 0 raw PII leaks).", "High", "UC3", "NFR-04 / test_nfrs.py", "Tested"),
        ("NFR", "The system shall use exact Decimal / xu integer arithmetic for currency calculations so reconciliation between order totals and report totals equals VND 0.00 (Verified: VND 0.00 delta).", "High", "UC1, UC4", "NFR-05 / test_nfrs.py", "Tested"),
    ]
    for idx, (rtype, text, prio, uc, src, status) in enumerate(reqs, start=5):
        set_cell(ws, f"B{idx}", text)
        set_cell(ws, f"C{idx}", rtype)
        set_cell(ws, f"D{idx}", prio)
        set_cell(ws, f"E{idx}", uc)
        set_cell(ws, f"F{idx}", src)
        set_cell(ws, f"G{idx}", status)

    adjust_row_heights(ws, 5, 22, ["B", "E", "F"])


def populate_events_table(wb: openpyxl.Workbook) -> None:
    ws = wb["Events Table"]
    events = [
        (5, "EV-01: Customer requests quote", "External", "requestQuotation(hubId, items, address)", "Customer", "UC1", "Check hub radius & capacity; compute subtotal, fee & 5% quiet discount; return QuoteDTO.", "Customer"),
        (6, "EV-02: Customer applies voucher", "External", "applyVoucher(orderId, code)", "Customer", "UC1", "Check 1-voucher limit, archived flag, expiry & min spend; return revised or unchanged quote.", "Customer"),
        (7, "EV-03: Customer submits order", "External", "submitOrder(orderId, method, channel)", "Customer", "UC1", "Lock address; COD -> PendingKitchen; ONLINE persists PendingPayment (DR-01) then authorizes gateway.", "Customer; Gateway; Kitchen"),
        (8, "EV-04: Administrator creates hub", "External", "createHub(hubDto, capacityDto)", "Administrator", "UC2", "Validate unique name & 0 < busy <= max; persist Hub, KitchenCapacity & CREATE_HUB audit log.", "Administrator"),
        (9, "EV-05: Administrator updates hub", "External", "updateHubCapacity(hubId, ...)", "Administrator", "UC2", "Validate profile & thresholds; save changes, recalculate Hub status & record admin audit log.", "Administrator"),
        (10, "EV-06: Hub reaches busy threshold", "State", "activeOrdersCount >= busyThreshold", "System state change", "UC1 / UC2 / UC3", "Set Hub operatingStatus = Busy and block new order intake at that hub.", "Customer; Admin; Kitchen"),
        (11, "EV-07: Administrator archives hub", "External", "archiveHub(hubId, reason)", "Administrator", "UC2", "Require activeOrdersCount = 0 and non-empty reason; mark Archived and retain history for UC4.", "Administrator"),
        (12, "EV-08: Online payment retry expires", "Temporal", "10-minute timer in PendingPayment", "System Timer", "UC1", "Cancel unpaid order (status = Cancelled) and release temporary checkout reservation.", "Customer"),
        (13, "EV-09: Kitchen confirms order", "External", "confirmOrder(orderId)", "Kitchen Staff", "UC3", "Atomically set Preparing, confirmedAt, increment activeOrdersCount & update Hub status (NFR-03).", "Kitchen; Customer"),
        (14, "EV-10: Kitchen rejects order", "External", "rejectOrder(orderId, reason)", "Kitchen Staff", "UC3", "Require PendingKitchen & non-empty reason; set Rejected, rejectedAt & RefundPending if captured online.", "Kitchen; Customer; Office"),
        (15, "EV-11: Kitchen decision target reached", "Temporal", "5-minute timer in PendingKitchen (A-06)", "System Timer", "UC3", "Raise visual SLA alert badge only; keep PendingKitchen until staff decide (no auto-rejection).", "Kitchen Staff / Supervisor"),
        (16, "EV-12: Kitchen archives terminal order", "External", "archiveRejectedOrder(orderId)", "Kitchen Staff", "UC3", "Set is_archived = 1 on eligible terminal order; remove from UC3 queue while retaining UC4 history.", "Kitchen Staff"),
        (17, "EV-13: Manager requests/exports report", "External", "generateReport(criteria) / exportReport(id, fmt)", "Manager", "UC4", "Validate dates; aggregate Delivered sales/KPIs or EmptyDataset zeros; save audit & stream CSV/PDF.", "Manager"),
    ]
    for row, ev, etype, trig, src, uc, resp, dest in events:
        set_cell(ws, f"B{row}", ev)
        set_cell(ws, f"C{row}", etype)
        set_cell(ws, f"D{row}", trig)
        set_cell(ws, f"E{row}", src)
        set_cell(ws, f"F{row}", uc)
        set_cell(ws, f"G{row}", resp)
        set_cell(ws, f"H{row}", dest)

    adjust_row_heights(ws, 5, 17, ["B", "D", "F", "G", "H"])


def populate_crud_check(wb: openpyxl.Workbook) -> None:
    ws = wb["CRUD Check"]
    # Column G has formula =IF(B5="","",IF(COUNTBLANK(C5:F5)>0,"Gap","OK")) -> DO NOT TOUCH G!
    rows = [
        (5, "Customer", "Order", "UC1 (submit_order)", "UC1 (quote & pending-payment), UC4 (Manager report)", "UC1 (apply_voucher, lock address, retry_payment), UC3 (confirm/reject)", "UC3 (soft-archive is_archived=1 retaining UC4 status)"),
        (6, "Customer", "OrderLine", "UC1 (add_order_line on quote)", "UC1 (quote), UC3 (masked prep summary)", "UC1 (update quantity prior to submit)", "UC3 (retained/archived with parent Order)"),
        (7, "Customer", "PaymentTransaction", "UC1 (DR-01 PaymentDAO.insert_transaction pre-gateway)", "UC1 (pending-payment), UC3 (requires_refund), UC4 (reconcile)", "UC1 (retry_online_payment), UC3 (RefundPending on reject)", "UC3 (retained with parent Order soft-archive; gap closed via DR-01)"),
        (8, "Customer", "Voucher", "N/A (Outside UC1 scope; pre-seeded promo lookup)", "UC1 (VoucherDAO.find_by_code & validate_eligibility)", "N/A (Outside UC1 scope; immutable promo config)", "N/A (Outside UC1 scope; soft-archive via seed DB)"),
        (9, "Administrator", "Hub", "UC2 (create_hub)", "UC2 (get_hub_list), UC1 (eligibility), UC4 (filters)", "UC2 (update_hub_capacity, suspend_hub, activate_hub — DR-04)", "UC2 (archive_hub when active_orders_count = 0)"),
        (10, "Administrator", "KitchenCapacity", "UC2 (create_hub 1:1 composition)", "UC2, UC1 (eligibility/quiet), UC3, UC4 (peak util)", "UC2 (thresholds), UC3 (increment_load/decrement_load — DR-05)", "UC2 (archived with owning Hub; history retained)"),
        (11, "Administrator", "Voucher", "N/A (Outside UC2 scope; static lookup)", "UC1 (read promotional rules)", "N/A (Outside UC2 scope)", "N/A (Outside UC2 scope)"),
        (12, "Kitchen Staff", "Order", "UC1 (upstream creation)", "UC3 (get_incoming_queue & masked get_order_details)", "UC3 (confirm_order, reject_order, simulate_fulfilment)", "UC3 (archive_rejected_order soft-archive)"),
        (13, "Kitchen Staff", "OrderLine", "UC1 (upstream creation)", "UC3 (preparation lines & notes)", "UC1 (pre-submit update)", "UC3 (retained/archived with parent Order)"),
        (14, "Kitchen Staff", "KitchenCapacity", "UC2 (created with Hub)", "UC3 (capacity check before confirm)", "UC3 (atomic increment_load on confirm, decrement_load on deliver)", "UC2 (archived with owning Hub)"),
        (15, "Kitchen Staff", "PaymentTransaction", "UC1 (DR-01 PaymentDAO)", "UC3 (check requires_refund)", "UC3 (set RefundPending on reject for captured ONLINE)", "UC3 (retained with parent Order soft-archive)"),
        (16, "Manager", "ManagementReport", "UC4 (generate_report + save_report_audit_log)", "UC4 (render KPIs, audit logs & export CSV/PDF)", "UC4 (state transition Rendered -> Exported)", "N/A (Append-only immutable audit trail per NFR-05/FR-13)"),
        (17, "Manager", "Order", "UC1 (Customer order)", "UC4 (Delivered sales, workload & delivery KPIs)", "UC1, UC3", "UC3 (soft-archived orders preserve status for UC4)"),
        (18, "Manager", "Hub", "UC2 (Admin create_hub)", "UC4 (active & archived hub breakdown & filters)", "UC2", "UC2 (archived hubs preserved in UC4 filters)"),
        (19, "Manager", "PaymentTransaction", "UC1 (DR-01)", "UC4 (reconciliation delta VND 0.00 audit)", "UC1, UC3", "UC3 (retained with parent Order)"),
    ]
    for row, actor, entity, c_op, r_op, u_op, d_op in rows:
        set_cell(ws, f"A{row}", actor)
        set_cell(ws, f"B{row}", entity)
        if c_op:
            set_cell(ws, f"C{row}", c_op)
        if r_op:
            set_cell(ws, f"D{row}", r_op)
        if u_op:
            set_cell(ws, f"E{row}", u_op)
        if d_op:
            set_cell(ws, f"F{row}", d_op)

    # Helpful clarifying notes in column H? No, column H is "Lecturer comment" (green) - leave blank!
    adjust_row_heights(ws, 5, 19, ["B", "C", "D", "E", "F"])


def populate_product_backlog(wb: openpyxl.Workbook) -> None:
    ws = wb["Product Backlog"]
    # US-01..US-10 mapped across Sprint 1 (18 pts Done), Sprint 2 (21 pts Done), Sprint 3 (5 pts Done)
    stories = [
        (5, "As a customer, I want to select a hub, choose menu items, and enter my delivery address so that I can place a food delivery order.", "UC1", "High", 5, "Sprint 1", "Done", "Customer selects hub & bilingual menu items; Local/Tourist profile & address captured (T-01, T-02)."),
        (6, "As a customer, I want to see an itemized price quotation including delivery fees, quiet-kitchen incentives, and voucher discounts before submitting so that I know the exact amount to pay.", "UC1", "High", 5, "Sprint 2", "Done", "Itemized quote applies ceil(>3 km) fee, 5% quiet discount first, <=1 valid voucher, exact Decimal math (T-01, T-04, NFR-05)."),
        (7, "As a customer, I want the system to block hubs outside the 10 km radius or at full kitchen capacity and suggest nearby quiet hubs so that my order can be fulfilled promptly.", "UC1", "High", 3, "Sprint 2", "Done", "Out-of-radius (>10 km) and Busy (>=busyThreshold) quotations blocked with alternative_quiet_hubs returned (T-03, NFR-01)."),
        (8, "As an administrator, I want to create, view, update, and archive cloud-kitchen hub records so that platform location data stays accurate.", "UC2", "High", 5, "Sprint 1", "Done", "Create/List/Update/Suspend/Activate/Archive work across 4 layers with active-order archive guard & audit trail (T-06..T-10)."),
        (9, "As an administrator, I want to configure each hub's maximum concurrent orders, busy threshold, and quiet-kitchen discount rate so that order intake matches kitchen staffing.", "UC2", "High", 5, "Sprint 2", "Done", "0 < busy <= max validated (HTTP 400 on error); threshold changes dynamically recalculate Active/Busy status (T-07, T-09)."),
        (10, "As kitchen staff, I want to inspect incoming orders with customer personal details masked and confirm or reject each order so that only feasible orders enter preparation.", "UC3", "High", 5, "Sprint 1", "Done", "Zero raw phone/passport/street PII exposed (NFR-04); Confirm atomically increments load (NFR-03); T-11..T-13 pass."),
        (11, "As a manager, I want to generate a sales summary report for a chosen date range and hub filter so that I can track revenue from delivered orders.", "UC4", "High", 3, "Sprint 1", "Done", "Delivered-only net sales with VND 0.00 delta, invalid range HTTP 400, EmptyDataset zero KPIs & audit log (T-16..T-19)."),
        (12, "As a manager, I want to inspect hub workload, acceptance rates, rejection counts, and delivery success metrics so that I can spot operational bottlenecks.", "UC4", "High", 5, "Sprint 2", "Done", "Per-hub workload & delivery KPIs across 50,000 rows <3.0s (161.83 ms); CSV BOM & %PDF- export (T-17, T-20, NFR-02)."),
        (13, "As kitchen staff, I want every order rejection to record a standardized reason and archive completed or rejected orders from the active shift view so that the queue stays clean and auditable.", "UC3", "Medium", 3, "Sprint 2", "Done", "Blank reason blocked (400 MISSING_REASON); captured ONLINE reject flags RefundPending; terminal archive hides from UC3 only (T-14, T-15)."),
        (14, "As a solo developer, I want to finalize the Executive Summary, Conclusions, Self-Assessment Marking Workbook, UC1 3-Model Slides, Video Transcript, UML activation bars & GitHub v2.0 release so that Team A1 completes the Final submission.", "UC1–UC4", "High", 5, "Sprint 3", "Done", "Executive Summary, Conclusions, Appendix 4/5, Marking Workbook (91/91 formulas), 16-slide UC1 deck, 13:30 Transcript (ready for .mp4 recording), 16 .puml + 16 .png models, 34/34 pytest PASS, signed Contribution Statement & GitHub v2.0 (21 commits) completed."),
    ]
    for row, text, uc, prio, pts, sprint, status, ac in stories:
        set_cell(ws, f"B{row}", text)
        set_cell(ws, f"C{row}", uc)
        set_cell(ws, f"D{row}", prio)
        set_cell(ws, f"E{row}", pts)
        set_cell(ws, f"F{row}", sprint)
        set_cell(ws, f"G{row}", STUDENT_ID)
        set_cell(ws, f"H{row}", status)
        set_cell(ws, f"I{row}", ac)

    adjust_row_heights(ws, 5, 14, ["B", "I"])


def populate_sprint_backlog(wb: openpyxl.Workbook) -> None:
    ws = wb["Sprint Backlog"]
    reviewer = f"{STUDENT_ID} (self-verified)"
    tasks = [
        # Sprint 1: 8 tasks = 40 hours, all Done, remaining = 0
        (5, "Sprint 1", "US-01", "Define System Vision, 6-Iteration Plan, Client Q&A (Q1–Q5), Assumptions (A-01..A-06), Risks & FR/NFR List", 6, 0, "Done", dt(2026, 11, 8), reviewer),
        (6, "Sprint 1", "US-01", "Create Business Flowchart, 5-Swimlane Activity, Events Table (EV-01..EV-13) & Use Case Diagram", 5, 0, "Done", dt(2026, 11, 10), reviewer),
        (7, "Sprint 1", "US-04", "Build Domain Model Class Diagram & Cross-Actor CRUD Verification Matrix", 5, 0, "Done", dt(2026, 11, 11), reviewer),
        (8, "Sprint 1", "US-01", "Author UC1 Fully Developed Description, Activity Diagram, SSD & Order State Machine", 5, 0, "Done", dt(2026, 11, 12), reviewer),
        (9, "Sprint 1", "US-04", "Author UC2 Fully Developed Description, Activity Diagram, SSD & Hub State Machine", 4, 0, "Done", dt(2026, 11, 13), reviewer),
        (10, "Sprint 1", "US-06", "Author UC3 & UC4 Descriptions, Activity Diagrams, SSDs & Kitchen/Report State Machines", 5, 0, "Done", dt(2026, 11, 14), reviewer),
        (11, "Sprint 1", "US-07", "Design 3-Layer DCDs, CRC Cards & Multilayer Sequence Diagrams for UC1–UC4", 6, 0, "Done", dt(2026, 11, 15), reviewer),
        (12, "Sprint 1", "US-01", "Compile Part 2 BRS/SRS Report (Sections I–III), Slides & Integrated DCD Draft", 4, 0, "Done", dt(2026, 11, 16), reviewer),
        # Sprint 2: 12 tasks = 64 hours, all Done, remaining = 0
        (13, "Sprint 2", "US-05", "Implement 11-table SQLite relational DDL (sql/01..03) & HCMC seed dataset", 5, 0, "Done", dt(2026, 11, 18), reviewer),
        (14, "Sprint 2", "US-02", "Build unified Domain Entities, Pydantic DTOs, DB Manager & frozen docs/CONTRACTS.md (DR-01..DR-06)", 5, 0, "Done", dt(2026, 11, 19), reviewer),
        (15, "Sprint 2", "US-05", "Implement UC2 HubDAO, HubController, suspend/activate (DR-04), audit logs & /api/uc2 routes", 5, 0, "Done", dt(2026, 11, 21), reviewer),
        (16, "Sprint 2", "US-02", "Implement UC1 Order/Voucher/Payment DAOs, OrderController (Haversine, 5% quiet, DR-01/02/06) & /api/uc1 routes", 7, 0, "Done", dt(2026, 11, 21), reviewer),
        (17, "Sprint 2", "US-09", "Implement UC3 atomic KitchenDAO/Controller (NFR-03 rollback), PII masking (NFR-04), A-06 SLA alert & Fulfilment Simulator", 6, 0, "Done", dt(2026, 11, 22), reviewer),
        (18, "Sprint 2", "US-08", "Implement UC4 ManagementReport analytics (NFR-02/05 Decimal/xu), EmptyDataset & CSV/PDF export", 5, 0, "Done", dt(2026, 11, 24), reviewer),
        (19, "Sprint 2", "US-03", "Build FastAPI App & Culinary OS v2.0 Web UI (Consumer, Admin Bento Ops, Dark KDS, Executive BI, Leaflet & Chart.js)", 7, 0, "Done", dt(2026, 11, 24), reviewer),
        (20, "Sprint 2", "US-03", "Design 3-page Figma Culinary OS UI Kit (29 variables, Lo-Fi/Wireframes/Hi-Fi, Prototype & SSD-to-UI Map)", 5, 0, "Done", dt(2026, 11, 25), reviewer),
        (21, "Sprint 2", "US-05", "Author UML Models (16 .puml + 16 .png across Parts 1–3 incl. Integrated DCD Fig 4.1, Package Fig 4.2, ERD Fig 4.3, Modified Sequences Figs 4.4–4.7)", 5, 0, "Done", dt(2026, 11, 26), reviewer),
        (22, "Sprint 2", "US-09", "Execute 20 Post-Condition Tests (T-01..T-20), E2E (0.103s), 2 Gate 1, 5 NFR Benchmarks & 6 Audit Edge-Case Regressions (34/34 pytest PASS)", 6, 0, "Done", dt(2026, 11, 27), reviewer),
        (23, "Sprint 2", "US-08", "Update RAD Report with Sections IV & V, Part 3 Presentation Slides, Team Workbook & Readme links", 5, 0, "Done", dt(2026, 11, 29), reviewer),
        (24, "Sprint 2", "US-08", "Publish verified Part 3 codebase, live screenshots, test evidence & tagged GitHub release v1.0", 3, 0, "Done", dt(2026, 11, 29), reviewer),
        # Sprint 3: 2 completed tasks = 8 hours, all Done, remaining = 0
        (25, "Sprint 3", "US-10", "Finalize Executive Summary, Conclusions, Self-Assessment Marking Workbook & Appendix 4/5", 4, 0, "Done", dt(2026, 12, 7), reviewer),
        (26, "Sprint 3", "US-10", "Finalize UC1 3-Model Slides, Transcript, UML Activation Bars & GitHub v2.0 release", 4, 0, "Done", dt(2026, 12, 8), reviewer),
    ]
    for row, sprint, sid, task, est, rem, status, done_dt, rev in tasks:
        set_cell(ws, f"B{row}", sprint)
        set_cell(ws, f"C{row}", sid)
        set_cell(ws, f"D{row}", task)
        set_cell(ws, f"E{row}", STUDENT_ID)
        set_cell(ws, f"F{row}", est)
        set_cell(ws, f"G{row}", rem)
        set_cell(ws, f"H{row}", status)
        if done_dt is not None:
            set_cell(ws, f"I{row}", done_dt, is_date=True)
        if rev is not None:
            set_cell(ws, f"J{row}", rev)

    adjust_row_heights(ws, 5, 26, ["D", "J"])


def populate_standup_log(wb: openpyxl.Workbook) -> None:
    ws = wb["Stand-up Log"]
    standups = [
        (5, dt(2026, 11, 5), "Sprint 1", "Completed Part 1 System Vision, Client Q&A (Q1–Q5), Assumptions (A-01..A-06), User Stories & Risk Register.", "Draft FR-01..FR-13, NFR-01..NFR-05, Business Flowchart & 5-Swimlane Activity.", "Q1–Q5 awaiting client confirmation; using documented Team Baseline.", "T001, T002"),
        (6, dt(2026, 11, 9), "Sprint 1", "Completed Part 1 Proposal/Slides; drafted Business Process Flowchart & started Events Table (EV-01..EV-13).", "Finish Events Table, Subsystem Use Case Diagram & Domain Model Class Diagram.", "None", "T002, T003"),
        (7, dt(2026, 11, 12), "Sprint 1", "Completed Domain Model, CRUD matrix & UC1 Fully Developed Description, Activity, SSD and Order State Machine.", "Write UC2, UC3 & UC4 descriptions, Activity Diagrams, SSDs and State Machines.", "Marked Voucher CRUD gap (Candidate #15) explicitly in CRUD audit.", "T003, T004, T005"),
        (8, dt(2026, 11, 15), "Sprint 1", "Finished UC2–UC4 analysis models and 3-layer DCDs, CRC cards & Multilayer Sequence Diagrams for UC1–UC4.", "Compile Part 2 BRS/SRS PDF (Secs I–III), Part 2 slides & Integrated DCD draft.", "Logged 6 cross-model alignment items (DR-01..DR-06) for Sprint 2.", "T006, T007, T008"),
        (9, dt(2026, 11, 18), "Sprint 2", "Initialized GitHub repo, executed 11-table SQLite DDL & HCMC seed data (sql/01..03).", "Freeze docs/CONTRACTS.md (DR-01..DR-06) & build Domain Entities + Pydantic DTOs.", "None", "T009, T010"),
        (10, dt(2026, 11, 21), "Sprint 2", "Completed Foundation contracts, UC2 Hub CRUD/Suspend/Activate & UC1 Order/Voucher/Payment DAOs & Controller.", "Implement UC3 atomic KitchenController, PII masking (NFR-04), A-06 SLA & Fulfilment Simulator.", "None", "T010, T011, T012, T013"),
        (11, dt(2026, 11, 24), "Sprint 2", "Completed UC3, UC4 ManagementReport analytics + CSV/PDF export, FastAPI integration & Culinary OS Web UI v2.0.", "Build 3-page Figma Culinary OS UI Kit & verify UC4 demo reset cache fix (bb4b9e9).", "Resolved UC4 report cache staleness on /api/demo/reset.", "T013, T014, T015"),
        (12, dt(2026, 11, 27), "Sprint 2", "Completed Figma 3-page Kit, PlantUML UML models (16 .puml + 16 .png across Parts 1–3), and executed automated pytest suite (T-01..T-20 + E2E 0.103s + 2 Gate 1 + 5 NFRs + 6 edge regressions = 34/34 PASS).", "Build Team Workbook, update RAD Report Secs IV–V, Part 3 slides & Readme.", "None — all 34/34 pytest cases & 5 NFR targets passed.", "T016, T017, T018"),
        (13, dt(2026, 11, 29), "Sprint 2", "Completed Team Workbook, updated Part 3 Report Secs IV–V, Part 3 slides, captured live UI screenshots & tagged GitHub v1.0.", "Sprint 3: Refine Fresh Emerald v3.1 storefront, UML activation bars, Executive Summary & Final package.", "None", "T019, T020"),
        (14, dt(2026, 12, 2), "Sprint 3", "Upgraded storefront UI to Fresh Emerald v3.1 with 1-Click Staff Sign-In (commit 9c7abe0) & synced live demo screenshots.", "Add UML activation bars to UC1–UC4 sequence diagrams (Figs 4.4–4.7) & clean Page 5 baseline.", "None", "T022"),
        (15, dt(2026, 12, 6), "Sprint 3", "Added UML activation bars to UC1–UC4 modified sequences & Section 4.3.3 UI iteration note (commit 9fd44f9); finalized Executive Summary, Conclusions & Appendix 4/5.", "Build Self-Assessment Marking Workbook, Final 16-slide UC1 3-Model Deck & synchronized 13:30 video transcript.", "None", "T021, T022"),
        (16, dt(2026, 12, 8), "Sprint 3", "Built TeamA1_Marking_Workbook.xlsx (91/91 formulas), closed Sprint 3 in Team Workbook (141/141 formulas), verified 34/34 pytest PASS & 16 .puml + 16 .png models (34 zip entries), finalized 16-slide UC1 Deck, 13:30 Transcript, Contribution Statement & prepared GitHub v2.0 (21 commits).", "Student records 13:30 TeamA1_Project_for_SaigonBite.mp4 narration & uploads Final package to eLearning/Drive.", "User records final .mp4 video before upload.", "T021, T022"),
    ]
    for row, d, sprint, done, nxt, blockers, tids in standups:
        set_cell(ws, f"A{row}", d, is_date=True)
        set_cell(ws, f"B{row}", sprint)
        set_cell(ws, f"C{row}", STUDENT_ID)
        set_cell(ws, f"D{row}", done)
        set_cell(ws, f"E{row}", nxt)
        set_cell(ws, f"F{row}", blockers)
        set_cell(ws, f"G{row}", tids)

    adjust_row_heights(ws, 5, 16, ["D", "E", "F"])


def populate_sprint_review_retro(wb: openpyxl.Workbook) -> None:
    ws = wb["Sprint Review & Retro"]
    # Leave F (PO/Lecturer feedback) and J (Lecturer comment) blank intentionally
    set_cell(ws, "B5", STUDENT_ID)
    set_cell(ws, "C5", "Complete Business Requirements, Analysis models, CRUD audit & 3-Layer OOP Design (Sections I–III) for UC1–UC4.")
    set_cell(ws, "D5", 18)
    set_cell(ws, "E5", 18)
    set_cell(ws, "G5", "Single method dictionary and PlantUML sources kept UC1–UC4 SSDs, State Machines & 3-layer DCDs consistent across Sections II–III.")
    set_cell(ws, "H5", "UC1 DCD omitted PaymentTransaction/PaymentDAO from Domain Model, Hub.calculateDistanceKm lacked GPS coords, and UC2/UC3 incrementLoad signatures differed.")
    set_cell(ws, "I5", "Freeze shared implementation contracts (DR-01..DR-06) before coding; implement 11-table SQLite, 4-layer FastAPI backend & automated 5-NFR pytest suite.")

    set_cell(ws, "B6", STUDENT_ID)
    set_cell(ws, "C6", "Deliver 11-table SQL schema (5 indexes), 4-layer UC1–UC4 implementation (14,990 LOC / 40 files, 26 REST paths / 27 HTTP ops), Culinary OS Web UI v2.0, Figma 3-page Kit, 16 .puml + 16 .png UML models & 34/34 passing tests.")
    set_cell(ws, "D6", 21)
    set_cell(ws, "E6", 21)
    set_cell(ws, "G6", "Contract-first Wave 1 foundation (DR-01..DR-06) enabled zero-drift integration across SQLite, Python OOP, Web UI v2.0, Figma Kit & 34/34 pytest pass (NFR-01 p95=7.27 ms, NFR-02=161.83 ms, E2E=0.103s).")
    set_cell(ws, "H6", "UC4 report cache needed clearing on demo reset (fixed in bb4b9e9); 13:30 walkthrough video & Executive Summary remain for Sprint 3.")
    set_cell(ws, "I6", "In Sprint 3 (Final), record 13:30 UC1–UC4 demo video + transcript, finalize Executive Summary & Conclusions, and submit Final package.")

    set_cell(ws, "B7", STUDENT_ID)
    set_cell(ws, "C7", "Finalize Executive Summary, Conclusions, Self-Assessment Marking Workbook, Appendix 4/5, Final 16-Slide UC1 Deck, 13:30 Video Transcript, 16 UML .puml/.png Models & GitHub v2.0 (21 commits).")
    set_cell(ws, "D7", 5)
    set_cell(ws, "E7", 5)
    set_cell(ws, "G7", "Closed all 3 sprints (44/44 story points, 22/22 tasks, 112h->0h, 34/34 pytest PASS: NFR-01 p95=7.27 ms, NFR-02=161.83 ms, E2E=0.103s, VND 0.00 delta); packaged 16 .puml + 16 .png UML sources (34 zip entries), Fresh Emerald v3.1 UI, Marking Workbook (91/91 formulas), Executive Summary, and 16-slide UC1 deck + 13:30 transcript.")
    set_cell(ws, "H7", "Solo arrangement relies on structured self-review rather than teammate code review; final 13:30 MP4 narration recording is completed by the student before upload.")
    set_cell(ws, "I7", "Record TeamA1_Project_for_SaigonBite.mp4 using the finalized 16-slide deck & 13:30 transcript, publish GitHub tag v2.0 (21 commits), and upload complete Final package to eLearning & Google Drive.")

    # Definition of Done checklist (rows 11..16): Row 11 uses 'Partly' (solo self-review); 12..16 'Yes' for S1, S2 & S3
    set_cell(ws, "C11", "Partly")
    set_cell(ws, "D11", "Partly")
    set_cell(ws, "E11", "Partly")
    for r in range(12, 17):
        set_cell(ws, f"C{r}", "Yes")
        set_cell(ws, f"D{r}", "Yes")
        set_cell(ws, f"E{r}", "Yes")

    adjust_row_heights(ws, 5, 7, ["C", "G", "H", "I"])


def populate_burndown(wb: openpyxl.Workbook) -> None:
    ws = wb["Burndown"]
    # Preserve Ideal formulas in C5:C14, G5:G14, K5:K14 and all 3 embedded charts!
    sprint1_points = [
        (5, dt(2026, 11, 3), 40),
        (6, dt(2026, 11, 5), 37),
        (7, dt(2026, 11, 8), 34),
        (8, dt(2026, 11, 9), 31),
        (9, dt(2026, 11, 10), 29),
        (10, dt(2026, 11, 11), 24),
        (11, dt(2026, 11, 12), 19),
        (12, dt(2026, 11, 13), 15),
        (13, dt(2026, 11, 15), 4),
        (14, dt(2026, 11, 16), 0),
    ]
    for row, d, rem in sprint1_points:
        set_cell(ws, f"A{row}", d, is_date=True)
        set_cell(ws, f"B{row}", rem)

    sprint2_points = [
        (5, dt(2026, 11, 17), 64),
        (6, dt(2026, 11, 18), 59),
        (7, dt(2026, 11, 19), 54),
        (8, dt(2026, 11, 21), 42),
        (9, dt(2026, 11, 22), 36),
        (10, dt(2026, 11, 24), 24),
        (11, dt(2026, 11, 25), 19),
        (12, dt(2026, 11, 26), 14),
        (13, dt(2026, 11, 27), 8),
        (14, dt(2026, 11, 29), 0),
    ]
    for row, d, rem in sprint2_points:
        set_cell(ws, f"E{row}", d, is_date=True)
        set_cell(ws, f"F{row}", rem)

    sprint3_points = [
        (5, dt(2026, 11, 29), 8),
        (6, dt(2026, 11, 30), 7),
        (7, dt(2026, 12, 1), 6),
        (8, dt(2026, 12, 2), 5),
        (9, dt(2026, 12, 3), 4),
        (10, dt(2026, 12, 4), 3),
        (11, dt(2026, 12, 5), 2),
        (12, dt(2026, 12, 6), 1),
        (13, dt(2026, 12, 7), 0),
        (14, dt(2026, 12, 8), 0),
    ]
    for row, d, rem in sprint3_points:
        set_cell(ws, f"I{row}", d, is_date=True)
        set_cell(ws, f"J{row}", rem)


def populate_test_cases(wb: openpyxl.Workbook) -> None:
    ws = wb["Test Cases"]
    with TEST_CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if len(rows) != 20:
        raise RuntimeError(f"Expected 20 test cases in {TEST_CSV_PATH}, found {len(rows)}")

    for idx, rec in enumerate(rows, start=5):
        tid = rec["Test ID"].strip()
        if ws[f"A{idx}"].value != tid:
            raise RuntimeError(f"Mismatch at Test Cases row {idx}: expected {tid}, found {ws[f'A{idx}'].value}")
        raw_status = rec["Pass / fail" if "Pass / fail" in rec else "Pass / Fail"].strip().upper()
        dv_status = {"PASS": "Pass", "FAIL": "Fail", "NOT RUN": "Not run"}[raw_status]
        exec_date_str = rec["Executed At"].strip()[:10]
        exec_dt = datetime.strptime(exec_date_str, "%Y-%m-%d")

        set_cell(ws, f"B{idx}", rec["Use Case"].strip())
        set_cell(ws, f"C{idx}", rec["Post-condition Tested"].strip())
        set_cell(ws, f"D{idx}", rec["Input / Steps"].strip())
        set_cell(ws, f"E{idx}", rec["Expected Result"].strip())
        set_cell(ws, f"F{idx}", rec["Actual Result"].strip())
        set_cell(ws, f"G{idx}", dv_status)
        set_cell(ws, f"H{idx}", STUDENT_ID)
        set_cell(ws, f"I{idx}", exec_dt, is_date=True)

    adjust_row_heights(ws, 5, 24, ["C", "D", "E", "F"])


def populate_contribution_and_commits(wb: openpyxl.Workbook) -> None:
    ws = wb["Contribution & Commits"]
    set_cell(ws, "B5", AUTHOR_NAME)
    set_cell(ws, "C5", STUDENT_ID)
    set_cell(ws, "D5", 21)
    set_cell(ws, "E5", "UC1, UC2, UC3, UC4 (Solo approved)")
    set_cell(
        ws,
        "F5",
        "11-table SQL + 5 indexes (sql/01..03); 4-layer OOP backend & Fresh Emerald Storefront v3.1 (14,990 LOC / 40 files, 26 REST paths / 27 HTTP ops); Figma 3-page Kit; 16 .puml + 16 .png UML models across Parts 1–3 (34 zip entries, activation bars); 34/34 pytest PASS (T-01..T-20, E2E 0.103s, 2 Gate 1, 5 NFRs, 6 edge regressions); Full Report (Exec Summary, Secs I–V, Conclusions, Appendices 1–5); Marking Workbook; 16-Slide UC1 Deck & 13:30 Transcript",
    )
    set_cell(ws, "G5", f"{REPO_URL} (21 commits, tags v1.0 & v2.0)")

    weekly = [
        (13, "Week 1 (21 Oct – 08 Nov)", "Part 1 Vision, 6-Iteration Plan, Client Q&A (Q1–Q5), Assumptions (A-01..A-06), User Stories (US-01..US-09), Risks (R-01..R-05), FR/NFR List, Part 1 Proposal & Video.", 16, "Part 1 Proposal & Video (pre-repo baseline)", "Q1–Q5 awaiting lecturer reply; logged Team Baseline"),
        (14, "Week 2 (09 Nov – 16 Nov)", "Part 2 BRS/SRS Secs II–III: Business Flowchart, 5-Swimlane Activity, Events Table (EV-01..EV-13), Domain Model, CRUD Audit, UC1–UC4 Descriptions/Activity/SSD/State Machines, DCDs, CRC & Sequences.", 24, "Part 2 BRS/SRS PDF & Slides (Sprint 1)", "6 cross-model gaps logged for Sprint 2 DR-01..DR-06"),
        (15, "Week 3 (17 Nov – 24 Nov)", "Architect 11-table SQL DDL & HCMC seed, frozen CONTRACTS.md, Domain/DTOs, UC1–UC4 DAOs/Controllers/APIs, and FastAPI + Leaflet/Chart.js UI.", 34, "Wave 1 & 2 commits (709e47b..bb4b9e9 pushed 27 Nov)", "UC4 cache cleared on demo reset (fixed in bb4b9e9)"),
        (16, "Week 4 (25 Nov – 29 Nov)", "Upgrade Web UI to Culinary OS v2.0 (ff7d6ea), build 3-page Figma Kit (75796ed), render Section IV UML Figs 4.1–4.7, run automated pytest & 5 NFR benchmarks, build Team Workbook, Report IV–V & Slides, QA audit polish & tag v1.0.", 30, "Wave 3 & 4 + Audit QA commits (17 commits, tag v1.0)", "None"),
        (17, "Week 5 (30 Nov – 08 Dec)", "Redesign Fresh Emerald Storefront v3.1 & 1-Click Staff Sign-In (9c7abe0), add UML activation bars & Parts 1–2 .puml sources (16 .puml + 16 .png total), add 6 audit edge-case regressions (34/34 pytest PASS; NFR-01 p95=7.27 ms, NFR-02=161.83 ms, E2E=0.103s), finalize Exec Summary, Conclusions, Appendix 4/5, Marking Workbook, 16-Slide UC1 Deck, 13:30 Transcript, signed Contribution Statement & GitHub tag v2.0.", 8, "Final Sprint 3 polish & release (21 commits total on main, tag v2.0)", "Student records final 13:30 .mp4 narration before upload"),
    ]
    for row, week, did, hrs, link, blockers in weekly:
        set_cell(ws, f"A{row}", week)
        set_cell(ws, f"B{row}", STUDENT_ID)
        set_cell(ws, f"C{row}", did)
        set_cell(ws, f"D{row}", hrs)
        set_cell(ws, f"E{row}", link)
        set_cell(ws, f"F{row}", blockers)

    adjust_row_heights(ws, 5, 17, ["C", "E", "F", "G"])


def populate_ai_usage_log(wb: openpyxl.Workbook) -> None:
    ws = wb["AI Usage Log"]
    entries = [
        (5, "ChatGPT (OpenAI), 9–16 Nov 2026", "Draft and refine PlantUML diagrams for UC1–UC4 and system overview models", "Asked for help structuring Activity, SSD, State Machine, Design Sequence, and DCD PlantUML source and fixing layout issues.", "Reviewed and edited generated PlantUML, retained SaigonBite-specific classes/flows, and corrected syntax/naming mismatches.", "Compared diagram text with case study rules, DCD method tables, and rendered previews; author verified final models."),
        (6, "ChatGPT (OpenAI), 15–16 Nov 2026", "Review UML notation, method/state consistency, and RAD rubric alignment", "Requested detailed cross-check of sequence/state notation against RAD marking rubric and project artifacts.", "Used findings to add missing CRUD limitations and log cross-model state/signature discrepancies.", "Checked findings against PlantUML sources, Case Study, and RAD Workbook templates without inventing lecturer feedback."),
        (7, "ChatGPT (OpenAI), 16 Nov 2026", "Edit and quality-check Part 2 BRS/SRS report (Sections I–III)", "Requested content review of TOC, Use Case descriptions, CRUD audit, Section III tables, references & AI disclosure.", "Reviewed revised wording and adjusted claims to accurately reflect completed Part 2 artifacts and blank Q&A status.", "Checked report against official rubric, PlantUML source files, and rendered DOCX layout."),
        (8, "Google Antigravity (Gemini / Claude), 25–27 Nov 2026", "Design 11-table SQLite schema, HCMC seed data & shared contracts (DR-01..DR-06)", "Asked to formalize normalized SQLite DDL, realistic HCMC hubs/orders/vouchers seed, and single-source-of-truth REST/DTO contracts.", "Kept 11-table DDL with xu-scaled integer money columns and foreign keys; tailored seed coordinates and order states to cover T-01..T-20.", "Executed sql/01..03 against SQLite, inspected row counts, FK integrity, and verified exact seed totals."),
        (9, "Google Antigravity (Gemini / Claude), 26–27 Nov 2026", "Implement 4-layer OOP backend (Domain, DTO, DAO, Controller, FastAPI routes) for UC1–UC4", "Asked to implement each layer strictly matching CONTRACTS.md, including DR-01 payment persistence, NFR-03 rollback & NFR-04 masking.", "Retained strict layer boundaries and Decimal math; fixed UC4 report cache invalidation on demo reset (commit bb4b9e9).", "Ran .venv/bin/pytest -v (34/34 passed; 14,990 LOC / 40 files; 26 REST paths / 27 HTTP ops) and tested live REST endpoints in Swagger /docs."),
        (10, "Google Antigravity (Gemini / Claude), 27 Nov 2026", "Build Culinary OS v2.0 Web UI and 3-page Figma Design Kit (gkbqR6zUI61bO64CfhfAnH)", "Asked to build adaptive Consumer/Admin/Dark-KDS/BI web workspaces (Leaflet + Chart.js) and scaffold 3-page Figma design kit + SSD-to-UI map.", "Kept multi-persona design tokens (29 variables) and 8 components; adapted Figma pages cleanly to Starter Tier 3-page limit.", "Captured live Playwright screenshots of all 4 UCs + Swagger and verified Figma frames, prototype links & SSD traceability."),
        (11, "Google Antigravity (Gemini / Claude), 27 Nov 2026", "Author UML models across Parts 1–3 (16 .puml + 16 .png incl. Figs 1.1–1.4, 2.1–2.2, Integrated DCD Fig 4.1, Package Fig 4.2, ERD Fig 4.3, Modified Sequences Figs 4.4–4.7)", "Asked to generate PlantUML models covering Part 1–2 foundations and Section IV DR-01..DR-06 SQL tables and exact Python DAO/Controller method signatures.", "Kept 1-to-1 class, column, and SQL call correspondence; adjusted PlantUML spacing and stereotypes for print clarity.", "Rendered all 16 PNGs headlessly via tools/plantuml.jar (Java 19), packaged 34 entries in TeamA1_Model_Source_Files.zip, and visually verified each output image."),
        (12, "Google Antigravity (Gemini / Claude), 27 Nov 2026", "Create 20 post-condition tests, E2E test, 2 Gate 1, 5-NFR benchmarks, 6 edge regressions & Team Workbook builder", "Asked to write independent pytest verification for T-01..T-20, 5 NFR benchmarks, audit edge-case regressions, and a Python script populating the official workbook template.", "Kept fault-injection rollback test (NFR-03), 50k-row benchmark (NFR-02), and strict formula-preservation guards in build_team_workbook.py.", "Executed pytest (34/34 PASS; E2E 0.103s; NFR-01 p95=7.27 ms; NFR-02 161.83 ms; delta=VND 0.00) and verified all workbook formulas & charts."),
        (13, "Google Antigravity (Gemini / Claude), 01–08 Dec 2026", "Sprint 3 Final polish: Fresh Emerald v3.1 UI, UML activation bars & Parts 1–2 sources, Executive Summary, Marking Workbook, Final 16-Slide UC1 Deck & 13:30 Transcript", "Asked to refine storefront UX (v3.1), add UML activation bars on Figs 4.4–4.7 and Parts 1–2 .puml sources (16 .puml + 16 .png), automate TeamA1_Marking_Workbook.xlsx preserving all 91 formulas, close Sprint 3 in Team Workbook, and draft Final 16-slide UC1 Deck & 13:30 video transcript.", "Retained strict formula-preservation guards, lecturer-blank checks, honest solo/video notes, and 100% parity between Figma v2.0 baseline and live v3.1 UI.", "Verified 141/141 Team Workbook formulas + 91/91 Marking Workbook formulas (0 errors in data_only=True), 34/34 pytest PASS, re-rendered 16 UML PNGs, and verified PDF bookmarks & Final package consistency (21 commits, tag v2.0)."),
    ]
    for row, tool, purpose, prompt_sum, kept, verified in entries:
        set_cell(ws, f"B{row}", tool)
        set_cell(ws, f"C{row}", purpose)
        set_cell(ws, f"D{row}", prompt_sum)
        set_cell(ws, f"E{row}", kept)
        set_cell(ws, f"F{row}", verified)
        set_cell(ws, f"G{row}", STUDENT_ID)

    adjust_row_heights(ws, 5, 13, ["B", "C", "D", "E", "F"])


def populate_feedback_log(wb: openpyxl.Workbook) -> None:
    ws = wb["Feedback Log"]
    entries = [
        # Part 1 review actions (from Part 2 Sec 1.1)
        (5, "Part 1 proposal", "Baseline rules for distance, delivery fees, voucher limits, capacity thresholds, payment failure & report math must be explicit.", "Recorded numeric Team Baseline rules in Assumption Log A-01..A-06 and Client Q&A Q1–Q5 (marked unconfirmed pending reply).", "I 1.1, 1.4.2", "Yes"),
        (6, "Part 1 proposal", "Domain lifecycle must include a clear archive path for terminal orders and hubs.", "Added archive operations to UC2 and UC3 models and distinguished supported archives vs out-of-scope data in CRUD matrix.", "II 2.2, 2.3", "Yes"),
        (7, "Part 1 proposal", "End-to-end business process includes activities outside Team A1's four selected use cases.", "Marked UC1–UC4 subsystem boundary separately from registration, catalogue admin, courier delivery & office refund in Flowchart/Swimlane.", "I 1.5, 1.6; II 2.1.1", "Yes"),
        (8, "Part 1 proposal", "Method names and state labels must remain consistent between analysis and design models.", "Standardized UC1–UC4 class/method tables against PlantUML sources and logged remaining gaps for Sprint 2 resolution.", "III 3.1–3.4", "Yes"),
        # Sprint 2 Design Refinement Log (DR-01..DR-06 — self-identified Part 2->3 evolution)
        (9, "Other", "[Self-Audit Part 2→3 DR-01] PaymentTransaction appeared in Domain Model & UC1 Activity but was missing from UC1 DCD (Sec 2.3.5).", "Added payment_transactions table, PaymentTransaction entity & PaymentDAO; persisted order+lines+tx before gateway auth so declined ONLINE orders stay in PendingPayment.", "IV 4.1, 4.3.1, 4.3.2", "Yes"),
        (10, "Other", "[Self-Audit Part 2→3 DR-02] Local vs Tourist generalization existed in Actor Hierarchy only; absent from UC1 DCD.", "Added customer_type (LOCAL/TOURIST), channel validation (VNPAY/MOMO vs VISA/MASTERCARD+CASH), hotel/room fields, bilingual menu tables & EN/VI toggle.", "IV 4.1, 4.3.1, 4.3.3", "Yes"),
        (11, "Other", "[Self-Audit Part 2→3 DR-03] Hub.calculateDistanceKm(String) in Part 2 lacked numeric GPS coordinates.", "Updated to calculate_distance_km(delivery_lat, delivery_lng) using Haversine formula against real HCMC Hub coordinates.", "IV 4.1, 4.3.5", "Yes"),
        (12, "Other", "[Self-Audit Part 2→3 DR-04] suspendHub()/activateHub() existed on Hub entity only; not wired in Controller or View.", "Wired suspend_hub(hub_id, reason) & activate_hub(hub_id) across all 4 layers plus admin_audit_logs table (matching UC2 Activity).", "IV 4.1, 4.3.2, 4.3.5", "Yes"),
        (13, "Other", "[Self-Audit Part 2→3 DR-05] KitchenCapacity.incrementLoad() returned void in UC2 vs int in UC3; no live path to decrement load or Delivered state.", "Unified increment_load() -> int & decrement_load() -> int in domain entities; added A-06 5-min SLA alert & Fulfilment Simulator (deliver/failDelivery).", "IV 4.1, 4.3.6", "Yes"),
        (14, "Other", "[Self-Audit Part 2→3 DR-06] Rule A-02 partial-km rounding and discount stacking order were marked open.", "Locked deterministic pricing: math.ceil() on km > 3.0; 5% Quiet-Kitchen discount (<=30% load) applies first on subtotal, then <=1 Voucher (finalTotal >= 0.00).", "IV 4.1, 4.3.5; V 5.1", "Yes"),
    ]
    for row, src, fb, changed, sec, done in entries:
        set_cell(ws, f"A{row}", src)
        set_cell(ws, f"B{row}", fb)
        set_cell(ws, f"C{row}", changed)
        set_cell(ws, f"D{row}", sec)
        set_cell(ws, f"E{row}", done)

    adjust_row_heights(ws, 5, 14, ["B", "C", "D"])


def populate_submission_checklist(wb: openpyxl.Workbook) -> None:
    ws = wb["Submission Checklist"]
    checklist_updates = [
        # Part 2 items (rows 5..11)
        (5, "Yes", "TeamA1_BRS_SRS_for_SaigonBite.pdf (Sections I–III; formerly Team F12)"),
        (6, "Yes", "TeamA1_Presentation_for_SaigonBite.pptx (Part 2 sprint deck)"),
        (7, "Yes", "TeamA1_RAD_Team_Workbook.xlsx (Sprint 1 completed)"),
        (8, "Yes", "Author ID 522H0032 shown on UC1–UC4 & all figures"),
        (9, "Yes", "Lecturer-approved solo arrangement: 522H0032 owns UC1–UC4 (Groups a–d)"),
        (10, "Yes", "Submitted on eLearning"),
        (11, "Yes", "Synced in shared Google Drive folder"),
        # Part 3 items (rows 12..18)
        (12, "Yes", "submission/TeamA1_BRS_SRS_for_SaigonBite.pdf & TeamA1_Part3_Sections_IV_V.docx (Secs I–V, DR-01..DR-06)"),
        (13, "Yes", "16 .puml + 16 .png UML models (Parts 1–3; 34 entries in TeamA1_Model_Source_Files.zip) & GitHub tags v1.0 & v2.0 (21 commits)"),
        (14, "Yes", "submission/TeamA1_Presentation_for_SaigonBite.pptx updated with Section IV–V, UI & Figma"),
        (15, "Yes", "submission/TeamA1_RAD_Team_Workbook.xlsx (Sprint 2 completed, 34/34 pytest PASS incl. 20/20 post-condition Pass)"),
        (16, "Yes", f"submission/Readme.txt with GitHub ({REPO_URL}), tags v1.0/v2.0 (21 commits), Figma ({FIGMA_KEY}) & live demo notes"),
        (17, "Yes", "Part 3 package submitted on eLearning"),
        (18, "Yes", "Part 3 package synced in shared Google Drive folder"),
        # Final Submission items (rows 19..29) — Column C uses Excel DV 'Yes,No,N/A', Column D (Lecturer) left blank
        (19, "Yes", "Done — submission/TeamA1_BRS_SRS_for_SaigonBite.pdf (Executive Summary, Secs I–V, Conclusions, References, Appendices 1–5 with PDF bookmarks)"),
        (20, "Yes", "Done — Part 1 review actions, Part 2→3 DR-01..DR-06, Fresh Emerald v3.1 UI & 16 .puml/.png UML models applied and tracked in Feedback Log"),
        (21, "No", "User recording MP4 next using verified 16-slide deck & 13:30 transcript (submission/TeamA1_Project_for_SaigonBite.mp4); upload after recording"),
        (22, "Yes", "Done — submission/TeamA1_Project_Transcript.txt (synchronized 13:30 UC1 narration & live demo transcript)"),
        (23, "Yes", "Done — submission/TeamA1_Presentation_for_SaigonBite.pptx (Final 16-slide UC1 3-Model Deck: Analysis, Design, Figma/UI, Tests, Code & Demo)"),
        (24, "Yes", "Done — submission/TeamA1_Contribution_Statement.pdf (and Report Appendix 4; signed by solo member 522H0032)"),
        (25, "Yes", "Done — Team Workbook 'AI Usage Log' (9 entries spanning Sprints 1–3) & Report Appendix 5"),
        (26, "Yes", "Done — submission/TeamA1_Marking_Workbook.xlsx (91/91 formulas intact & cached, self-mark 97.6/100, all green lecturer cells blank)"),
        (27, "Yes", "Done — submission/TeamA1_RAD_Team_Workbook.xlsx (Sprints 1–3 closed: US-01..US-10, 44/44 pts, 22/22 tasks, 112h->0h, 3 Burndown charts, 34/34 pytest PASS, 21 commits)"),
        (28, "No", "User recording MP4 next using verified 16-slide deck & 13:30 transcript; upload complete Final package to eLearning immediately after recording"),
        (29, "No", "User recording MP4 next using verified 16-slide deck & 13:30 transcript; sync identical Final package to shared Google Drive alongside GitHub tag v2.0 (21 commits)"),
    ]
    for row, status, note in checklist_updates:
        set_cell(ws, f"C{row}", status)
        set_cell(ws, f"E{row}", note)

    adjust_row_heights(ws, 5, 29, ["B", "E"])


def _excel_round1(val: float) -> float:
    """Round half-away-from-zero to 1 decimal place matching Excel ROUND(x, 1)."""
    return float(Decimal(str(val)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def _is_nonempty(val: Any) -> bool:
    return val is not None and str(val) != ""


def _fmt_num(val: float) -> str:
    return str(int(val)) if float(val).is_integer() else f"{float(val):g}"


def cache_formula_values(out_path: Path) -> int:
    """Compute exact cached <v> values for all 141 template formulas while keeping <f> intact."""
    wb = openpyxl.load_workbook(out_path, data_only=False)
    computed: dict[str, dict[str, Any]] = {}

    # 1. Team & Use Cases (13 formulas)
    ws = wb["Team & Use Cases"]
    tuc: dict[str, Any] = {}
    b6 = sum(1 for r in range(9, 12) if _is_nonempty(ws[f"B{r}"].value))
    tuc["B6"] = b6
    tuc["B7"] = b6 * 2
    for r in range(9, 12):
        b_v, e_v, f_v = ws[f"B{r}"].value, ws[f"E{r}"].value, ws[f"F{r}"].value
        if not _is_nonempty(b_v):
            tuc[f"H{r}"] = ""
        elif _is_nonempty(e_v) and _is_nonempty(f_v) and str(e_v) != str(f_v):
            tuc[f"H{r}"] = "OK"
        else:
            tuc[f"H{r}"] = "Need 2 different"
    d15_22 = [ws[f"D{r}"].value for r in range(15, 23)]
    for r, label in [(25, "(a) Ordering"), (26, "(b) Fulfilment"), (27, "(c) CRUD management"), (28, "(d) Reports")]:
        cnt = sum(1 for v in d15_22 if v == label)
        tuc[f"C{r}"] = cnt
        tuc[f"D{r}"] = "Covered" if cnt > 0 else "Missing"
    computed["Team & Use Cases"] = tuc

    # 2. Client Q&A (3 formulas)
    ws = wb["Client Q&A"]
    c16 = sum(1 for r in range(5, 15) if ws[f"H{r}"].value in {"Submitted", "Answered", "Closed"})
    c17 = wb["Instructions"]["B13"].value or 0
    computed["Client Q&A"] = {
        "C16": c16,
        "C17": c17,
        "C18": "Over the limit: keep only your best questions" if c16 > c17 else "OK",
    }

    # 3. Assumption Log (1 formula)
    ws = wb["Assumption Log"]
    computed["Assumption Log"] = {
        "C26": sum(1 for r in range(5, 25) if ws[f"F{r}"].value == "Team decision (not confirmed)")
    }

    # 4. Product Backlog (6 formulas)
    ws = wb["Product Backlog"]
    pb: dict[str, Any] = {}
    for r in range(47, 50):
        sp = ws[f"B{r}"].value
        pb[f"C{r}"] = sum(float(ws[f"E{i}"].value or 0) for i in range(5, 45) if ws[f"F{i}"].value == sp)
        pb[f"D{r}"] = sum(
            float(ws[f"E{i}"].value or 0)
            for i in range(5, 45)
            if ws[f"F{i}"].value == sp and ws[f"H{i}"].value == "Done"
        )
        for col in ("C", "D"):
            if float(pb[f"{col}{r}"]).is_integer():
                pb[f"{col}{r}"] = int(pb[f"{col}{r}"])
    computed["Product Backlog"] = pb

    # 5. Sprint Backlog (4 formulas)
    ws = wb["Sprint Backlog"]
    sb: dict[str, Any] = {}
    for r in range(87, 90):
        sp = ws[f"C{r}"].value
        rows_sp = [i for i in range(5, 85) if ws[f"B{i}"].value == sp]
        est = sum(float(ws[f"F{i}"].value or 0) for i in rows_sp)
        rem = sum(float(ws[f"G{i}"].value or 0) for i in rows_sp)
        done = sum(1 for i in rows_sp if ws[f"H{i}"].value == "Done")
        tot = len(rows_sp)
        sb[f"D{r}"] = f"{_fmt_num(est)} h estimated, {_fmt_num(rem)} h remaining, {done} of {tot} tasks done"
    sb["D91"] = sum(
        1 for i in range(5, 85) if ws[f"H{i}"].value == "Done" and not _is_nonempty(ws[f"J{i}"].value)
    )
    computed["Sprint Backlog"] = sb

    # 6. Burndown (30 formulas)
    ws = wb["Burndown"]
    bd: dict[str, Any] = {}
    for start_col, ideal_col in [("B", "C"), ("F", "G"), ("J", "K")]:
        s_val = ws[f"{start_col}5"].value
        for step in range(10):
            r = 5 + step
            bd[f"{ideal_col}{r}"] = "" if not _is_nonempty(s_val) else _excel_round1(float(s_val) * (1.0 - step / 9.0))
    computed["Burndown"] = bd

    # 7. Backlog & Risks (8 formulas)
    ws = wb["Backlog & Risks"]
    rank = {"Low": 1, "Medium": 2, "High": 3}
    br: dict[str, Any] = {}
    for r in range(28, 36):
        c_v, d_v = ws[f"C{r}"].value, ws[f"D{r}"].value
        if not _is_nonempty(c_v) or not _is_nonempty(d_v):
            br[f"E{r}"] = ""
        else:
            br[f"E{r}"] = rank[str(c_v)] * rank[str(d_v)]
    computed["Backlog & Risks"] = br

    # 8. Requirements List (42 formulas)
    ws = wb["Requirements List"]
    rl: dict[str, Any] = {}
    counts: dict[str, int] = {}
    for r in range(5, 45):
        c_v = ws[f"C{r}"].value
        if not _is_nonempty(c_v):
            rl[f"A{r}"] = ""
        else:
            key = str(c_v)
            counts[key] = counts.get(key, 0) + 1
            rl[f"A{r}"] = f"{key}{counts[key]}"
    rl["C46"] = counts.get("FR", 0)
    rl["D46"] = counts.get("NFR", 0)
    computed["Requirements List"] = rl

    # 9. CRUD Check (30 formulas)
    ws = wb["CRUD Check"]
    cc: dict[str, Any] = {}
    for r in range(5, 35):
        if not _is_nonempty(ws[f"B{r}"].value):
            cc[f"G{r}"] = ""
        elif any(not _is_nonempty(ws.cell(r, col).value) for col in range(3, 7)):
            cc[f"G{r}"] = "Gap"
        else:
            cc[f"G{r}"] = "OK"
    computed["CRUD Check"] = cc

    # 10. Test Cases (4 formulas)
    ws = wb["Test Cases"]
    p_cnt = sum(1 for r in range(5, 45) if ws[f"G{r}"].value == "Pass")
    f_cnt = sum(1 for r in range(5, 45) if ws[f"G{r}"].value == "Fail")
    n_cnt = sum(1 for r in range(5, 45) if ws[f"G{r}"].value == "Not run")
    computed["Test Cases"] = {
        "D46": p_cnt,
        "D47": f_cnt,
        "D48": n_cnt,
        "D49": "" if (p_cnt + f_cnt) == 0 else p_cnt / (p_cnt + f_cnt),
    }

    # Resolve sheet name -> archive member path via workbook.xml + rels
    ns_main = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    ns_rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    ET.register_namespace("", ns_main)
    ET.register_namespace("r", ns_rel)
    tmp_path = out_path.with_suffix(".xlsx.tmp")
    cached_count = 0

    with zipfile.ZipFile(out_path, "r") as zin:
        wb_xml = ET.fromstring(zin.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(zin.read("xl/_rels/workbook.xml.rels"))
        rid_to_target: dict[str, str] = {}
        for rel in rels_xml:
            rid = rel.attrib.get("Id")
            target = rel.attrib.get("Target")
            if rid and target:
                norm = target.lstrip("/")
                if not norm.startswith("xl/"):
                    norm = f"xl/{norm}"
                rid_to_target[rid] = norm
        sheet_xml_map: dict[str, str] = {}
        for sh in wb_xml.findall(f".//{{{ns_main}}}sheet"):
            name = sh.attrib.get("name", "")
            rid = sh.attrib.get(f"{{{ns_rel}}}id", "")
            if name in computed and rid in rid_to_target:
                sheet_xml_map[rid_to_target[rid]] = name

        with zipfile.ZipFile(tmp_path, "w", compression=zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                raw = zin.read(item.filename)
                if item.filename in sheet_xml_map:
                    sh_name = sheet_xml_map[item.filename]
                    vals = computed[sh_name]
                    root = ET.fromstring(raw)
                    for c_el in root.findall(f".//{{{ns_main}}}c"):
                        coord = c_el.attrib.get("r", "")
                        if coord not in vals:
                            continue
                        val = vals[coord]
                        f_el = c_el.find(f"{{{ns_main}}}f")
                        if f_el is None:
                            continue
                        v_el = c_el.find(f"{{{ns_main}}}v")
                        if v_el is None:
                            v_el = ET.SubElement(c_el, f"{{{ns_main}}}v")
                        if isinstance(val, str):
                            c_el.attrib["t"] = "str"
                            v_el.text = val
                        else:
                            c_el.attrib.pop("t", None)
                            v_el.text = str(val)
                        cached_count += 1
                    raw = ET.tostring(root, encoding="utf-8", xml_declaration=True)
                zout.writestr(item, raw)

    tmp_path.replace(out_path)
    return cached_count


def snapshot_formulas(wb: openpyxl.Workbook) -> dict[tuple[str, str], str]:
    """Capture every formula coordinate and formula string in the workbook."""
    formulas: dict[tuple[str, str], str] = {}
    for sheetname in wb.sheetnames:
        ws = wb[sheetname]
        for r in range(1, ws.max_row + 1):
            for c in range(1, ws.max_column + 1):
                val = ws.cell(r, c).value
                if isinstance(val, str) and val.startswith("="):
                    coord = f"{get_column_letter(c)}{r}"
                    formulas[(sheetname, coord)] = val
    return formulas


def verify_output(template_wb: openpyxl.Workbook, out_path: Path) -> None:
    """Reload generated workbook and verify integrity of sheets, formulas, charts & counts."""
    expected_formulas = snapshot_formulas(template_wb)
    wb = openpyxl.load_workbook(out_path, data_only=False)
    wb_v = openpyxl.load_workbook(out_path, data_only=True)

    if wb.sheetnames != template_wb.sheetnames:
        raise RuntimeError(f"Sheet names mismatch: {wb.sheetnames} != {template_wb.sheetnames}")

    actual_formulas = snapshot_formulas(wb)
    missing = set(expected_formulas) - set(actual_formulas)
    changed = {
        k: (expected_formulas[k], actual_formulas[k])
        for k in expected_formulas
        if k in actual_formulas and expected_formulas[k] != actual_formulas[k]
    }
    if missing or changed:
        raise RuntimeError(f"Formula integrity violation! missing={missing}, changed={changed}")

    # Verify zero Excel errors in cached formula values
    excel_errors = {"#REF!", "#VALUE!", "#NAME?", "#DIV/0!", "#N/A", "#NUM!", "#NULL!"}
    errors = [
        (sh, coord, wb_v[sh][coord].value)
        for sh, coord in actual_formulas
        if isinstance(wb_v[sh][coord].value, str) and wb_v[sh][coord].value in excel_errors
    ]
    if errors:
        raise RuntimeError(f"Cached Excel formula errors found: {errors}")

    burndown = wb["Burndown"]
    if len(burndown._charts) != 3:
        raise RuntimeError(f"Expected 3 Burndown charts, found {len(burndown._charts)}")

    # Verify key data counts
    tc_ws = wb["Test Cases"]
    pass_count = sum(1 for r in range(5, 25) if tc_ws[f"G{r}"].value == "Pass")
    if pass_count != 20:
        raise RuntimeError(f"Expected 20 Pass test cases, found {pass_count}")

    crud_v = wb_v["CRUD Check"]
    crud_gaps = sum(1 for r in range(5, 35) if crud_v[f"G{r}"].value == "Gap")
    if crud_gaps != 0:
        raise RuntimeError(f"Expected 0 CRUD gaps, found {crud_gaps}")

    sb_ws = wb["Sprint Backlog"]
    s1_tasks = [r for r in range(5, 85) if sb_ws[f"B{r}"].value == "Sprint 1"]
    s2_tasks = [r for r in range(5, 85) if sb_ws[f"B{r}"].value == "Sprint 2"]
    s3_tasks = [r for r in range(5, 85) if sb_ws[f"B{r}"].value == "Sprint 3"]
    s1_hrs = sum(sb_ws[f"F{r}"].value or 0 for r in s1_tasks)
    s2_hrs = sum(sb_ws[f"F{r}"].value or 0 for r in s2_tasks)
    s3_hrs = sum(sb_ws[f"F{r}"].value or 0 for r in s3_tasks)
    if burndown["B5"].value != s1_hrs or burndown["B14"].value != 0:
        raise RuntimeError(f"Sprint 1 burndown mismatch: start={burndown['B5'].value} vs {s1_hrs}")
    if burndown["F5"].value != s2_hrs or burndown["F14"].value != 0:
        raise RuntimeError(f"Sprint 2 burndown mismatch: start={burndown['F5'].value} vs {s2_hrs}")
    if burndown["J5"].value != s3_hrs or burndown["J14"].value != 0:
        raise RuntimeError(f"Sprint 3 burndown mismatch: start={burndown['J5'].value} vs {s3_hrs}")

    cc_ws = wb["Contribution & Commits"]
    if cc_ws["D5"].value != 21:
        raise RuntimeError(f"Expected 21 commits on Contribution & Commits!D5, found {cc_ws['D5'].value}")

    br_ws = wb["Backlog & Risks"]
    if br_ws["A14"].value != "US-10" or not br_ws["B14"].value or br_ws["G14"].value != "Done":
        raise RuntimeError(
            f"Backlog & Risks row 14 (US-10) invalid: A14={br_ws['A14'].value}, B14={br_ws['B14'].value}, G14={br_ws['G14'].value}"
        )

    # Verify all green lecturer-only cells (FFDDF0DF) across all sheets (excluding Instructions!A17 legend) remain blank
    non_blank_green = []
    for sname in wb.sheetnames:
        tws = template_wb[sname]
        ows = wb[sname]
        for r in range(1, tws.max_row + 1):
            for c in range(1, tws.max_column + 1):
                tcell = tws.cell(r, c)
                fg = tcell.fill.fgColor.rgb if tcell.fill and tcell.fill.fgColor else None
                if fg and fg.upper() == "FFDDF0DF":
                    if sname == "Instructions" and tcell.coordinate == "A17":
                        continue
                    if ows.cell(r, c).value is not None:
                        non_blank_green.append((sname, tcell.coordinate, ows.cell(r, c).value))
    if non_blank_green:
        raise RuntimeError(f"Green lecturer-only cells must stay blank: {non_blank_green}")

    print(
        f"[OK] Verified {out_path.name}: "
        f"{len(wb.sheetnames)} sheets, "
        f"{len(actual_formulas)}/{len(expected_formulas)} formulas intact, "
        f"0 errors, {crud_gaps} CRUD gaps, "
        f"{len(burndown._charts)} Burndown charts preserved, "
        f"Sprint 1 ({len(s1_tasks)} tasks, {s1_hrs}h->0h), "
        f"Sprint 2 ({len(s2_tasks)} tasks, {s2_hrs}h->0h), "
        f"Sprint 3 ({len(s3_tasks)} tasks, {s3_hrs}h->0h), "
        f"Test Cases ({pass_count}/20 Pass), "
        f"Commits={cc_ws['D5'].value}."
    )


def main() -> None:
    if not TEMPLATE_PATH.exists():
        raise FileNotFoundError(f"Template not found: {TEMPLATE_PATH}")
    if not TEST_CSV_PATH.exists():
        raise FileNotFoundError(f"Test CSV not found: {TEST_CSV_PATH}")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(TEMPLATE_PATH, OUTPUT_PATH)

    template_wb = openpyxl.load_workbook(TEMPLATE_PATH, data_only=False)
    wb = openpyxl.load_workbook(OUTPUT_PATH, data_only=False)

    populate_team_and_use_cases(wb)
    populate_client_qa(wb)
    populate_assumption_log(wb)
    populate_iteration_plan(wb)
    populate_backlog_and_risks(wb)
    populate_requirements_list(wb)
    populate_events_table(wb)
    populate_crud_check(wb)
    populate_product_backlog(wb)
    populate_sprint_backlog(wb)
    populate_standup_log(wb)
    populate_sprint_review_retro(wb)
    populate_burndown(wb)
    populate_test_cases(wb)
    populate_contribution_and_commits(wb)
    populate_ai_usage_log(wb)
    populate_feedback_log(wb)
    populate_submission_checklist(wb)

    wb.save(OUTPUT_PATH)
    cached_count = cache_formula_values(OUTPUT_PATH)
    verify_output(template_wb, OUTPUT_PATH)
    print(f"[OK] Cached <v> formula values written: {cached_count} cells across 10 formula sheets.")


if __name__ == "__main__":
    main()
