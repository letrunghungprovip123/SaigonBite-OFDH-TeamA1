"""
Build SaigonBite OFDH Final Project Presentation (16 Widescreen Slides).
Team A1 • Author: Le Trung Hung (522H0032)

Strictly aligned to the 30-mark Final Video Grading Rubric
(RAD Final Project Requirements, Pages 7 & 10–11), featuring
UC1: Place an Order across all 3 Models (Analysis -> Design -> Programming)
plus UI (Figma + SSD-to-UI), Post-Condition Test Cases, Live Demo, 5 NFRs,
and Sprint 1–3 Delivery.

Generates: submission/TeamA1_Presentation_for_SaigonBite.pptx
Canvas: 13.333 x 7.5 in (16:9 widescreen)
Palette: Fresh Saigon Emerald (#00B14F / #009944 / #E6F9EE) + Midnight Navy (#0F172A) + Slate (#F7FAF8)
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence, Tuple

from PIL import Image
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_TICK_MARK
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Inches, Pt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = PROJECT_ROOT / "submission" / "TeamA1_Presentation_for_SaigonBite.pptx"

SLIDE_W = 13.333
SLIDE_H = 7.5
TOTAL_SLIDES = 16

# ---------------------------------------------------------------------------
# Color Palette — Fresh Saigon Emerald + Midnight Navy + Slate
# ---------------------------------------------------------------------------
NAVY = RGBColor(0x0F, 0x17, 0x2A)          # #0F172A Deep Midnight Navy
NAVY_ELEV = RGBColor(0x1E, 0x29, 0x3B)     # #1E293B Elevated Dark Card
OBSIDIAN = RGBColor(0x0B, 0x11, 0x20)      # #0B1120 KDS Obsidian Canvas
KDS_CARD = RGBColor(0x13, 0x1C, 0x31)      # #131C31 Dark Code/KDS Card
CANVAS = RGBColor(0xF7, 0xFA, 0xF8)        # #F7FAF8 Fresh Mint-Slate Canvas
CANVAS_COOL = RGBColor(0xF8, 0xFA, 0xFC)   # #F8FAFC Cool Cloud Canvas
WHITE = RGBColor(0xFF, 0xFF, 0xFF)         # #FFFFFF Pure Paper White

EMERALD_PRI = RGBColor(0x00, 0xB1, 0x4F)   # #00B14F Fresh Saigon Emerald
EMERALD_DARK = RGBColor(0x00, 0x99, 0x44)  # #009944 Deep Emerald Hover/Accent
EMERALD_SOFT = RGBColor(0xE6, 0xF9, 0xEE)  # #E6F9EE Emerald Soft Tint
EMERALD_LIGHT = RGBColor(0x4A, 0xDE, 0x80) # #4ADE80 Emerald Light on Dark

TEAL = RGBColor(0x0D, 0x94, 0x88)          # #0D9488 Quiet Teal
TEAL_SOFT = RGBColor(0xCC, 0xFB, 0xF1)     # #CCFBF1 Mint Teal Tint
COBALT = RGBColor(0x25, 0x63, 0xEB)        # #2563EB Executive Cobalt
COBALT_SOFT = RGBColor(0xEF, 0xF6, 0xFF)   # #EFF6FF Cobalt Soft
SKY = RGBColor(0x38, 0xBD, 0xF8)           # #38BDF8 KDS Cyan
INDIGO = RGBColor(0x63, 0x66, 0xF1)        # #6366F1 PII Shield Indigo
INDIGO_SOFT = RGBColor(0xEE, 0xF2, 0xFF)   # #EEF2FF Indigo Soft

AMBER = RGBColor(0xD9, 0x77, 0x06)         # #D97706 Amber Gold
AMBER_SOFT = RGBColor(0xFE, 0xF3, 0xC7)    # #FEF3C7 Amber Tint
ROSE = RGBColor(0xE1, 0x1D, 0x48)          # #E11D48 Busy/Error Crimson
ROSE_SOFT = RGBColor(0xFF, 0xE4, 0xE6)     # #FFE4E6 Rose Tint

TEXT_DARK = RGBColor(0x0F, 0x17, 0x2A)     # #0F172A Primary Ink
TEXT_BODY = RGBColor(0x33, 0x41, 0x55)     # #334155 Body Ink
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)    # #64748B Muted Ink
TEXT_ON_DARK = RGBColor(0xCB, 0xD5, 0xE1)  # #CBD5E1 Light Slate on Navy
TEXT_DIM_DARK = RGBColor(0x94, 0xA3, 0xB8) # #94A3B8 Dim Slate on Navy

BORDER = RGBColor(0xE2, 0xE8, 0xF0)        # #E2E8F0 Card Hairline
BORDER_DARK = RGBColor(0x33, 0x41, 0x55)   # #334155 Dark Card Border
ROW_ALT = RGBColor(0xF1, 0xF5, 0xF9)       # #F1F5F9 Table Alt Row

FONT_DISPLAY = "Aptos Display"
FONT_BODY = "Aptos"
FONT_MONO = "Menlo"


# ---------------------------------------------------------------------------
# Speaker Notes — 1:1 Synchronized with submission/TeamA1_Project_Transcript.txt
# ---------------------------------------------------------------------------
SLIDE_NOTES = {
    1: (
        "[00:00 – 00:30] Slide 1 — Cover & Introduction\n"
        "Hello everyone, and welcome to the Final Project Presentation for SaigonBite, our Online Food Delivery Hub platform. "
        "I am Le Trung Hung, student ID 522H0032, presenting for Team A1 in Requirements Analysis and Design, Semester 1, 2026 to 2027. "
        "Over the next thirteen and a half minutes, I will trace our spotlight use case — UC1: Place an Order — across Analysis, Design, and Programming, "
        "plus Figma UI, 34 automated tests, live four-use-case demo, NFR benchmarks, and Sprint 1 to 3 delivery."
    ),
    2: (
        "[00:30 – 01:15] Slide 2 — System Vision & 4-UC Scope\n"
        "SaigonBite solves a real Ho Chi Minh City cloud-kitchen problem: central hubs overload while nearby quiet hubs sit idle, "
        "deliveries beyond ten kilometers lose freshness, and foreign tourists face local-only payment barriers. "
        "Our platform integrates four use cases spanning all four RAD groups: UC1 Place an Order in Group A, UC3 Confirm or Reject Kitchen Order in Group B, "
        "UC2 Manage Hubs and Capacity in Group C, and UC4 Management Reports in Group D. "
        "UC1 is our three-model spotlight because it enforces UC2 capacity and 10-kilometer Haversine rules, dispatches verified orders to UC3, and feeds UC4 financial reconciliation."
    ),
    3: (
        "[01:15 – 02:10] Slide 3 — Model 1: Analysis (UC1 Specification & Domain Class Model)\n"
        "Starting with Model 1 — Requirements Analysis — UC1's primary actor is Customer, specialized into LocalCustomer and ForeignTourist, "
        "with the Payment Gateway and a 10-minute Timer as secondary actors. "
        "Three pre-conditions hold: an authenticated profile, a non-archived Hub, and available menu items. "
        "Four post-conditions govern outcomes: COD orders persist directly in PendingKitchen with a locked address; ONLINE orders persist first in PendingPayment before moving to PendingKitchen on approval; "
        "declined ONLINE payments stay in PendingPayment for a 10-minute retry before cancelling; and ineligible hubs return an error plus alternative quiet hubs with zero orders persisted. "
        "Figure 2.2 on the right, our Domain Model Class Diagram, captures these across Customer, Order, OrderLine, Hub, KitchenCapacity, Voucher, and PaymentTransaction."
    ),
    4: (
        "[02:10 – 03:10] Slide 4 — Model 1: Analysis (Activity Diagram Fig 2.3 & SSD Fig 2.4)\n"
        "Here are our authentic Part 2 Analysis diagrams for UC1: Figure 2.3, the Activity Diagram on the left, and Figure 2.4, the System Sequence Diagram on the right. "
        "In the Activity Diagram, once the customer requests a quotation, the system computes Haversine distance and checks KitchenCapacity. "
        "Beyond 10 kilometers or on a busy hub, the flow terminates early and suggests alternative quiet hubs. "
        "Otherwise, it computes pricing — 15,000 VND base up to 3 kilometers plus 5,000 VND per rounded-up extra kilometer — and applies a 5 percent quiet discount when hub load is at or below 30 percent. "
        "One optional voucher is validated before locking the address and branching into COD or ONLINE authorization. "
        "Figure 2.4 formalizes this into three system operations — requestQuotation, applyVoucher, and submitOrder — using alt and opt fragments."
    ),
    5: (
        "[03:10 – 04:05] Slide 5 — Model 1: Analysis (Order State Machine Fig 2.5 & Traceability)\n"
        "To guarantee Model 1 consistency, Figure 2.5 defines the Order State Machine, mapping every UC1 post-condition one-to-one onto an exact transition. "
        "On the right: requestQuotation within 10 kilometers on an active hub enters Quoted. "
        "Calling applyVoucher triggers a self-transition on Quoted that recalculates the total without adding a redundant state. "
        "Submitting COD locks the address and moves directly from Quoted to PendingKitchen. "
        "Submitting ONLINE locks the address and enters PendingPayment; declined attempts loop via retryPayment for up to 10 minutes before paymentTimeout transitions to Cancelled, "
        "while confirmPayment routes to PendingKitchen for UC3 Preparing, ReadyForPickup, Dispatched, Delivered, and Archived."
    ),
    6: (
        "[04:05 – 05:00] Slide 6 — Model 2: Design (3-Layer Final DCD Fig 3.2 & Package Architecture)\n"
        "Moving to Model 2 — Object-Oriented Design — Figure 3.2 on the left presents our Final Three-Layer Design Class Diagram for UC1, paired with our Subsystem Package Architecture on the right. "
        "Dependencies flow strictly top-down across four layers: OrderPlacementForm in View calls only OrderController; "
        "OrderController orchestrates rich Domain entities — Order, OrderLine, Hub, KitchenCapacity, and Voucher — and delegates SQL persistence to HubDAO, OrderDAO, and VoucherDAO. "
        "Neither View nor Domain imports database code, enabling all four use cases to share one FastAPI foundation with zero circular dependencies."
    ),
    7: (
        "[05:00 – 05:55] Slide 7 — Model 2: Design (OOD Multilayer Sequence Fig 3.1, CRC & DR-01..DR-03)\n"
        "Figure 3.1 expands the UC1 SSD into an OOD Multilayer Sequence Diagram with explicit activation lifelines across View, Controller, Domain, Data Access, and PaymentGateway. "
        "CRC responsibilities stay crisp: OrderController coordinates HubDAO and KitchenCapacity for eligibility, builds Order and OrderLine, calls Order.calculateQuotation, checks VoucherDAO, and persists via OrderDAO and PaymentDAO. "
        "Three logged refinements close Part 2 to Part 3 gaps transparently: "
        "DR-01 adds PaymentTransaction and PaymentDAO so ONLINE orders persist in PendingPayment before gateway authorization; "
        "DR-02 propagates Local and Tourist profiles, bilingual menus, and payment channel rules; "
        "and DR-03 upgrades distance to numeric Haversine GPS across Ho Chi Minh City."
    ),
    8: (
        "[05:55 – 06:45] Slide 8 — User Interface: 4-Stage Figma Progression & Storefront v3.1\n"
        "For User Interface Design, we followed a four-stage progression in Figma before coding production views: "
        "Stage 1 low-fidelity sketch; Stage 2 mid-fidelity wireframe annotated with SSD badges; "
        "Stage 3 high-fidelity mockups covering Local, Tourist, Busy-Hub recovery, and 10-minute retry; and Stage 4 an interactive prototype. "
        "Our baseline Figma prototype uses Warm Coral (#E54826), and in Sprint 2 we upgraded the live storefront to Fresh Saigon Emerald (#00B14F) for higher readability while keeping 100 percent parity across all 15 SSD operations — "
        "spotlighting dish photography and our 10-kilometer HCMC map selector while moving UC2, UC3, and UC4 behind one-click Role-Based Staff Sign-In."
    ),
    9: (
        "[06:45 – 07:40] Slide 9 — User Interface: Explicit SSD-to-UI Transfer\n"
        "This slide proves explicit SSD-to-UI transfer from Figure 2.4 onto the live Fresh Emerald Storefront. "
        "Operation 1, requestQuotation, maps to the top-left Delivery Location pill, 10-kilometer Leaflet map modal, and dish grid calling POST /api/uc1/quotations. "
        "Operation 2, applyVoucher, maps to the sticky bag Promo Code input and SAIGON10 chip, displaying rejected or duplicate errors in #uc1-voucher-error without mutating the total. "
        "Operation 3, submitOrder, binds Review Total & Checkout, Local or Tourist channels, and Place Order to #receipt-modal, showing collectCashOnDelivery equals true for COD and paymentAuthorizationResult for ONLINE. "
        "Operation 4, retryOnlinePayment, anchors to the top-right Pending Payment pill and 10-minute drawer, "
        "while Operation 5 surfaces our Busy-Hub and Out-of-Radius guard overlay with one-click switching to an alternative quiet hub."
    ),
    10: (
        "[07:40 – 08:30] Slide 10 — Test Cases: Post-Condition Derived UC1 Tests & 34/34 Suite\n"
        "We derived five automated post-condition test cases — T-01 through T-05 — directly from UC1's specification and State Machine. "
        "T-01 verifies a Local COD order at Quiet Hub 1 applies an exact 5 percent discount of 7,500 VND, locks the address, and persists PendingKitchen with a COD PaymentTransaction. "
        "T-02 verifies Tourist ONLINE Visa approval sets Confirmed status and gateway reference. "
        "T-03 proves Cu Chi out-of-radius and Busy Hub 3 return eligible equals False with Hub 1 suggested and zero orders persisted. "
        "T-04 confirms SAIGON10 deducts 10,000 VND while expired, archived, below-minimum, and duplicate vouchers are rejected cleanly. "
        "T-05 proves the 10-minute PendingPayment hold, kitchen exclusion, approved retry, and timeout cancellation. Overall, all 34 out of 34 pytest assertions pass — 20 post-condition tests, 1 cross-UC E2E test, 2 Gate 1 tests, 5 NFR benchmarks, and 6 audit edge-case regressions."
    ),
    11: (
        "[08:30 – 09:20] Slide 11 — Model 3: Programming (O/R Mapping, 11-Table ERD & SQL DDL)\n"
        "Entering Model 3 — Programming — our Design Class Diagram maps into an 11-table normalized relational schema shown in the ERD on the left, "
        "with valid SQL DDL for orders and payment_transactions on the right. "
        "Foreign keys are enforced via PRAGMA foreign_keys equals ON, and database-level CHECK constraints enforce our exact eleven Order states and four Payment statuses. "
        "All currency columns use NUMERIC(12,2) to eliminate floating-point drift, and five composite indexes — including idx_orders_created_hub_status — accelerate UC1 checkout and UC4 reporting across 50,000 orders."
    ),
    12: (
        "[09:20 – 10:10] Slide 12 — Model 3: Programming (Modified Sequence & Derived Python Code)\n"
        "Here we demonstrate direct design-to-programming derivation. On the left, our UC1 Modified Sequence Diagram adds UML 2.5.1 activation bars and concrete SQL DAO calls, "
        "including PaymentDAO.insert_transaction and DatabaseManager.transaction. "
        "On the right are three Python implementations derived directly from those calls: "
        "Order.calculate_quotation enforces exact Decimal math, ceil rounding past 3 kilometers, and 5 percent quiet stacking; "
        "OrderController.submit_order runs the DR-01 two-phase ONLINE flow, persisting PendingPayment before gateway authorization; "
        "and DatabaseManager.transaction wraps multi-table writes inside atomic BEGIN IMMEDIATE, COMMIT, or ROLLBACK."
    ),
    13: (
        "[10:10 – 11:55] Slide 13 — Live System Demo Walkthrough (1 min 45 sec)\n"
        "[LIVE DEMO CUE — Switch to http://127.0.0.1:8000 (uvicorn running)]\n"
        "Let us now walk through the live SaigonBite platform running on FastAPI and SQLite across all four use cases.\n"
        "[LIVE DEMO CUE — Step 1: UC1 Storefront / (0:00 – 0:40)]\n"
        "First, in UC1 Storefront, I select Quiet Hub 1 at 2 of 20 load, add Special Rare and Brisket Beef Pho at 75,000 VND to meet the 50,000 VND voucher minimum, and open the Location Pill map modal to confirm Haversine distance is under 10 kilometers — activating the 5 percent Quiet discount. "
        "I click Review Total & Checkout, apply SAIGON10 for 10,000 VND off, and confirm a second voucher is rejected inline in #uc1-voucher-error. "
        "Keeping Local Resident selected, I choose Online Payment with VNPay — noting that switching to Tourist / Hotel unlocks VISA and Mastercard plus passport fields per DR-02 — and click Place Order, where the receipt modal confirms PendingKitchen.\n"
        "[LIVE DEMO CUE — Press Ctrl+Shift+D briefly to show Demo Drawer]\n"
        "With Ctrl+Shift+D, the Demo Drawer can also trigger out-of-radius Cu Chi, Busy Hub Q7, or a declined ONLINE payment with its 10-minute retry countdown.\n"
        "[LIVE DEMO CUE — Step 2: Footer Partner & Staff Portal -> Kitchen Staff — Hub Q1 (0:40 – 1:05)]\n"
        "Second, I click Partner & Staff Portal in the footer and use one-click Kitchen Staff — Hub Q1 sign-in to open the UC3 Obsidian Dark KDS. "
        "Our new Local order appears in PendingKitchen with masked phone (090****...) and Masked Street — while Tourist orders mask passport numbers like SG****23. "
        "Clicking Confirm Order atomically moves it to Preparing and increments Hub 1 load; clicking Mark Delivered completes fulfilment and releases load cleanly.\n"
        "[LIVE DEMO CUE — Step 3: Switch Role -> Administrator -> UC2 Hub Operations (1:05 – 1:25)]\n"
        "Third, I click Switch Role and choose Administrator to open UC2 Hub Operations, showing live 20-segment capacity load meters with Quiet, Active, and Busy dynamic thresholds, the active-order archive guard, and the immutable audit trail.\n"
        "[LIVE DEMO CUE — Step 4: Switch Role -> Operations Manager -> UC4 Executive BI (1:25 – 1:45)]\n"
        "Finally, I click Switch Role and choose Operations Manager, then click Generate Report. "
        "Our delivered order immediately updates net sales, Query Speed, Reconciliation Variance at VND 0.00, Chart.js Bar and Donut charts, and CSV and PDF exports.\n"
        "[LIVE DEMO CUE — Switch back to PowerPoint Slide 14]"
    ),
    14: (
        "[11:55 – 12:30] Slide 14 — Non-Functional Benchmarks (5/5 Proven)\n"
        "We empirically verified all five Non-Functional Requirements inside automated pytest benchmarks. "
        "NFR-01 measured 7.27 milliseconds p95 across 200 UC1 quotations — more than 206 times faster than the 1,500 millisecond target. "
        "NFR-02 aggregated 50,012 seeded orders in 161.83 milliseconds against a 3,000 millisecond ceiling. "
        "NFR-03 fault-injection proved atomic rollback of order status and hub load. "
        "NFR-04 confirmed zero raw PII leaks in UC3 payloads. "
        "And NFR-05 verified a VND 0.00 reconciliation delta across 4.506 billion VND, while our full E2E test ran in 0.103 seconds."
    ),
    15: (
        "[12:30 – 13:05] Slide 15 — Sprint 1–3 Delivery, Contribution & Academic Integrity\n"
        "Across Sprints 1 to 3, we delivered 44 out of 44 story points — 18 in Sprint 1, 21 in Sprint 2, and 5 in Sprint 3 — "
        "burning 112 planned hours to zero across 22 tasks, 14,990 lines of code across 40 files, 16 PlantUML and PNG diagrams, and 21 meaningful Git commits under student ID 522H0032. "
        "All Generative AI assistance for scaffolding, diagram checks, and QA auditing is transparently logged in our AI Usage Log, "
        "with every architectural refinement, test execution, and live flow manually verified by me."
    ),
    16: (
        "[13:05 – 13:30] Slide 16 — Conclusions, Limitations & Thank You\n"
        "In conclusion, SaigonBite demonstrates unbroken traceability from Analysis through Design, Figma UX, SQL, Python code, and 34 automated tests. "
        "We also acknowledge clear limitations: payment gateways and courier GPS are simulated locally, and production scale would move from SQLite to PostgreSQL with JWT RBAC. "
        "All artifacts on GitHub Release v2.0 and Figma are ready for review. Thank you very much for watching!"
    ),
}


# ---------------------------------------------------------------------------
# Low-level Shape, Card, Image & Table Helpers
# ---------------------------------------------------------------------------
def set_slide_bg(slide, color: RGBColor) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill_color: Optional[RGBColor] = WHITE,
    line_color: Optional[RGBColor] = None,
    line_pt: float = 1.0,
    rounded: bool = False,
    radius: float = 0.06,
):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded and len(shp.adjustments) > 0:
        shp.adjustments[0] = radius

    if fill_color is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_color
    else:
        shp.fill.background()

    if line_color is not None:
        shp.line.color.rgb = line_color
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()

    shp.shadow.inherit = False
    return shp


def add_textbox(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str = "",
    font_name: str = FONT_BODY,
    size_pt: float = 10.0,
    bold: bool = False,
    italic: bool = False,
    color: RGBColor = TEXT_DARK,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float = 1.15,
    margin_lr: float = 0.04,
    margin_tb: float = 0.02,
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin_lr)
    tf.margin_right = Inches(margin_lr)
    tf.margin_top = Inches(margin_tb)
    tf.margin_bottom = Inches(margin_tb)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return tb


def add_rich_paragraphs(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    items: Sequence[Tuple[str, ...]],
    default_font: str = FONT_BODY,
    default_size: float = 9.0,
    default_color: RGBColor = TEXT_BODY,
    space_after_pt: float = 4.0,
    line_spacing: float = 1.14,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.01)
    tf.margin_bottom = Inches(0.01)

    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after_pt)
        if len(item) >= 2:
            prefix, body = item[0], item[1]
            p_color = item[2] if len(item) > 2 else TEXT_DARK
            if prefix:
                r1 = p.add_run()
                r1.text = prefix
                r1.font.name = default_font
                r1.font.size = Pt(default_size)
                r1.font.bold = True
                r1.font.color.rgb = p_color
            if body:
                r2 = p.add_run()
                r2.text = body
                r2.font.name = default_font
                r2.font.size = Pt(default_size)
                r2.font.bold = False
                r2.font.color.rgb = default_color
        else:
            r = p.add_run()
            r.text = item[0]
            r.font.name = default_font
            r.font.size = Pt(default_size)
            r.font.color.rgb = default_color
    return tb


def add_pill(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    fill_color: RGBColor,
    text_color: RGBColor = WHITE,
    border_color: Optional[RGBColor] = None,
    size_pt: float = 8.0,
    font_name: str = FONT_BODY,
    bold: bool = True,
):
    shp = add_rect(
        slide,
        x,
        y,
        w,
        h,
        fill_color=fill_color,
        line_color=border_color,
        line_pt=0.8,
        rounded=True,
        radius=0.45,
    )
    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.0)
    tf.margin_bottom = Inches(0.0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = font_name
    r.font.size = Pt(size_pt)
    r.font.bold = bold
    r.font.color.rgb = text_color
    return shp


def add_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill_color: RGBColor = WHITE,
    border_color: RGBColor = BORDER,
    accent_top: Optional[RGBColor] = None,
    accent_left: Optional[RGBColor] = None,
    radius: float = 0.04,
):
    card = add_rect(
        slide,
        x,
        y,
        w,
        h,
        fill_color=fill_color,
        line_color=border_color,
        line_pt=0.9,
        rounded=True,
        radius=radius,
    )
    if accent_top is not None:
        add_rect(slide, x + 0.08, y, w - 0.16, 0.055, fill_color=accent_top)
    if accent_left is not None:
        add_rect(slide, x, y + 0.08, 0.06, h - 0.16, fill_color=accent_left)
    return card


def add_image_fit(
    slide,
    rel_path: str,
    x: float,
    y: float,
    w: float,
    h: float,
    pad: float = 0.08,
    frame_fill: Optional[RGBColor] = WHITE,
    frame_border: Optional[RGBColor] = BORDER,
    accent_top: Optional[RGBColor] = None,
    caption: Optional[str] = None,
    caption_color: RGBColor = TEXT_MUTED,
):
    img_path = PROJECT_ROOT / rel_path
    if not img_path.exists():
        raise FileNotFoundError(f"Missing slide image asset: {img_path}")

    if frame_fill is not None or frame_border is not None:
        add_card(
            slide,
            x,
            y,
            w,
            h,
            fill_color=frame_fill or WHITE,
            border_color=frame_border or BORDER,
            accent_top=accent_top,
            radius=0.03,
        )

    top_extra = 0.06 if accent_top is not None else 0.0
    cap_h = 0.27 if caption else 0.0
    avail_w = max(0.2, w - 2 * pad)
    avail_h = max(0.2, h - 2 * pad - cap_h - top_extra)

    with Image.open(img_path) as im:
        pw, ph = im.size

    scale = min(avail_w / pw, avail_h / ph)
    draw_w = pw * scale
    draw_h = ph * scale
    img_x = x + pad + (avail_w - draw_w) / 2.0
    img_y = y + pad + top_extra + (avail_h - draw_h) / 2.0

    slide.shapes.add_picture(
        str(img_path), Inches(img_x), Inches(img_y), width=Inches(draw_w), height=Inches(draw_h)
    )

    if caption:
        add_textbox(
            slide,
            x + 0.08,
            y + h - cap_h - 0.02,
            w - 0.16,
            cap_h,
            text=caption,
            font_name=FONT_BODY,
            size_pt=8.0,
            bold=True,
            color=caption_color,
            align=PP_ALIGN.CENTER,
            valign=MSO_ANCHOR.MIDDLE,
        )


def set_cell_border(cell, color_hex: str = "E2E8F0", width_emu: int = 6350) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for edge in ("lnL", "lnR", "lnT", "lnB"):
        existing = tcPr.find(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{edge}")
        if existing is not None:
            tcPr.remove(existing)
        ln = parse_xml(
            f'<a:{edge} {nsdecls("a")} w="{width_emu}" cap="flat" cmpd="sng" algn="ctr">'
            f'<a:solidFill><a:srgbClr val="{color_hex}"/></a:solidFill>'
            f'</a:{edge}>'
        )
        tcPr.append(ln)


def style_table_cell(
    cell,
    text: str,
    fill_color: RGBColor,
    text_color: RGBColor,
    size_pt: float = 8.2,
    bold: bool = False,
    font_name: str = FONT_BODY,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    border_hex: str = "E2E8F0",
) -> None:
    cell.fill.solid()
    cell.fill.fore_color.rgb = fill_color
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(0.07)
    cell.margin_right = Inches(0.07)
    cell.margin_top = Inches(0.035)
    cell.margin_bottom = Inches(0.035)
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = 1.08
    r = p.add_run()
    r.text = text
    r.font.name = font_name
    r.font.size = Pt(size_pt)
    r.font.bold = bold
    r.font.color.rgb = text_color
    set_cell_border(cell, color_hex=border_hex)


def add_chrome(
    slide,
    slide_num: int,
    eyebrow: str,
    title: str,
    subtitle: str,
    accent: RGBColor = EMERALD_PRI,
    right_tag: str = "FINAL PRESENTATION • TEAM A1",
    bg_color: RGBColor = CANVAS,
) -> None:
    set_slide_bg(slide, bg_color)

    # Top accent bar
    add_rect(slide, 0.0, 0.0, SLIDE_W, 0.055, fill_color=NAVY)
    add_rect(slide, 0.0, 0.0, 3.4, 0.055, fill_color=accent)

    # Eyebrow
    add_textbox(
        slide, 0.55, 0.16, 7.2, 0.24,
        text=eyebrow, font_name=FONT_BODY, size_pt=8.4, bold=True, color=accent,
    )

    # Top-right rubric badge
    add_pill(
        slide, 10.10, 0.15, 2.68, 0.25,
        text=right_tag, fill_color=WHITE, text_color=NAVY, border_color=accent, size_pt=7.6,
    )

    # Slide title & subtitle
    add_textbox(
        slide, 0.55, 0.40, 12.23, 0.44,
        text=title, font_name=FONT_DISPLAY, size_pt=21.5, bold=True, color=TEXT_DARK,
    )
    add_textbox(
        slide, 0.55, 0.85, 12.23, 0.30,
        text=subtitle, font_name=FONT_BODY, size_pt=10.0, color=TEXT_MUTED,
    )

    # Hairline header divider
    add_rect(slide, 0.55, 1.20, 12.23, 0.015, fill_color=BORDER)

    # Footer bar
    add_rect(slide, 0.55, 7.06, 12.23, 0.012, fill_color=BORDER)
    add_textbox(
        slide, 0.55, 7.12, 9.2, 0.24,
        text="SaigonBite OFDH  •  Team A1 (Le Trung Hung — 522H0032)  •  RAD Sem01_2627  •  Spotlight UC1 (3 Models)",
        font_name=FONT_BODY, size_pt=7.8, color=TEXT_MUTED,
    )
    add_textbox(
        slide, 11.40, 7.12, 1.38, 0.24,
        text=f"{slide_num:02d} / {TOTAL_SLIDES:02d}",
        font_name=FONT_MONO, size_pt=8.2, bold=True, color=accent, align=PP_ALIGN.RIGHT,
    )


def set_notes(slide, slide_num: int) -> None:
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = SLIDE_NOTES[slide_num]


# ---------------------------------------------------------------------------
# Slide 01 — Cover
# ---------------------------------------------------------------------------
def build_slide_01_cover(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, NAVY)

    # Left Emerald Vertical Bar + Right Obsidian Showcase Panel
    add_rect(slide, 0.0, 0.0, 0.16, SLIDE_H, fill_color=EMERALD_PRI)
    add_rect(slide, 7.55, 0.0, SLIDE_W - 7.55, SLIDE_H, fill_color=OBSIDIAN)
    add_rect(slide, 7.55, 0.0, 0.025, SLIDE_H, fill_color=BORDER_DARK)

    # Top badge
    add_pill(
        slide, 0.72, 0.62, 4.35, 0.32,
        text="RAD FINAL PROJECT PRESENTATION  •  30 MARKS",
        fill_color=NAVY_ELEV, text_color=EMERALD_LIGHT, border_color=EMERALD_PRI, size_pt=8.4,
    )

    # Hero Title
    add_textbox(
        slide, 0.72, 1.24, 6.45, 0.85,
        text="SaigonBite OFDH",
        font_name=FONT_DISPLAY, size_pt=44.0, bold=True, color=WHITE,
    )
    add_textbox(
        slide, 0.72, 2.12, 6.45, 0.64,
        text="Online Food Delivery Hub Platform for Ho Chi Minh City",
        font_name=FONT_DISPLAY, size_pt=17.5, bold=False, color=EMERALD_LIGHT,
    )
    add_textbox(
        slide, 0.72, 2.86, 6.35, 0.96,
        text=(
            "End-to-End Traceability of Spotlight Use Case UC1: Place an Order across all "
            "3 Models (Analysis -> Design -> Programming), backed by Figma UI Progression, "
            "34/34 Automated Tests, 5/5 Proven NFRs, and 14,990 LOC across 40 Files."
        ),
        font_name=FONT_BODY, size_pt=11.0, color=TEXT_ON_DARK, line_spacing=1.25,
    )

    # 3-Model Spotlight Pills
    pills = [
        ("Model 1: Analysis (6m)", EMERALD_PRI),
        ("Model 2: Design (6m)", TEAL),
        ("UI + Tests (9m)", COBALT),
        ("Model 3: Code (6m)", AMBER),
    ]
    px = 0.72
    for lbl, col in pills:
        add_pill(slide, px, 4.06, 1.56, 0.30, lbl, fill_color=NAVY_ELEV, text_color=WHITE, border_color=col, size_pt=8.0)
        px += 1.64

    # Presenter Identity Card
    add_card(slide, 0.72, 4.78, 6.42, 1.98, fill_color=NAVY_ELEV, border_color=BORDER_DARK, accent_left=EMERALD_PRI)
    add_textbox(slide, 0.96, 4.94, 5.95, 0.24, "TEAM & PRESENTER", font_name=FONT_BODY, size_pt=8.2, bold=True, color=EMERALD_LIGHT)
    add_textbox(slide, 0.96, 5.20, 5.95, 0.40, "Team A1  •  Le Trung Hung (522H0032)", font_name=FONT_DISPLAY, size_pt=16.5, bold=True, color=WHITE)
    add_textbox(
        slide, 0.96, 5.64, 5.95, 0.95,
        text=(
            "Course: Requirements Analysis & Design (RAD) — Semester 01 (2026–2027)\n"
            "Arrangement: Solo Full-Stack Contributor (UC1–UC4) • Release Tag v2.0\n"
            "Spotlight Use Case: UC1 Place an Order (Group a) • Duration Target: 13:30"
        ),
        font_name=FONT_BODY, size_pt=9.2, color=TEXT_ON_DARK, line_spacing=1.25,
    )

    # Right Side — Live Storefront Preview + 4 KPI Tiles
    add_textbox(slide, 7.92, 0.56, 4.95, 0.26, "LIVE SYSTEM PREVIEW — STOREFRONT v3.1 FRESH EMERALD", font_name=FONT_BODY, size_pt=8.4, bold=True, color=EMERALD_LIGHT)
    add_image_fit(
        slide,
        "docs/demo_screenshots/01_live_uc1_consumer_order.png",
        7.92, 0.90, 4.96, 3.25,
        pad=0.06, frame_fill=KDS_CARD, frame_border=EMERALD_PRI,
        caption="UC1 Consumer Checkout • 10 km HCMC Map • Quiet -5% • Single Voucher",
        caption_color=TEXT_ON_DARK,
    )

    kpis = [
        ("4 / 4 UCs", "Groups (a)-(d) Live", EMERALD_PRI, 7.92, 4.38),
        ("34 / 34", "Pytest Assertions PASS", TEAL, 10.48, 4.38),
        ("7.27 ms", "NFR-01 Quote p95", COBALT, 7.92, 5.66),
        ("44 / 44 pts", "Sprints 1-3 (112h->0h)", AMBER, 10.48, 5.66),
    ]
    for val, lbl, col, kx, ky in kpis:
        add_card(slide, kx, ky, 2.40, 1.10, fill_color=KDS_CARD, border_color=BORDER_DARK, accent_top=col)
        add_textbox(slide, kx + 0.14, ky + 0.18, 2.12, 0.44, val, font_name=FONT_DISPLAY, size_pt=20.0, bold=True, color=col)
        add_textbox(slide, kx + 0.14, ky + 0.68, 2.12, 0.30, lbl, font_name=FONT_BODY, size_pt=8.4, color=TEXT_ON_DARK)

    set_notes(slide, 1)


# ---------------------------------------------------------------------------
# Slide 02 — System Vision & 4-UC Scope
# ---------------------------------------------------------------------------
def build_slide_02_vision_scope(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 2,
        "01 / SYSTEM VISION & PROJECT SCOPE",
        "SaigonBite HCMC Cloud-Kitchen Problem & Integrated 4-UC Portfolio",
        "Solving kitchen overload, 10 km freshness bounds, and tourist payment friction across Groups (a)–(d).",
        accent=EMERALD_PRI,
        right_tag="OVERVIEW • 4 USE CASES",
    )

    # Top Problem -> Solution Strip (2 cards)
    add_card(slide, 0.55, 1.38, 6.00, 1.82, fill_color=WHITE, border_color=BORDER, accent_left=ROSE)
    add_textbox(slide, 0.78, 1.50, 5.60, 0.26, "BUSINESS PROBLEM IN HO CHI MINH CITY", font_name=FONT_BODY, size_pt=8.4, bold=True, color=ROSE)
    add_rich_paragraphs(
        slide, 0.78, 1.80, 5.60, 1.32,
        [
            ("• Kitchen Overload vs. Idle Hubs: ", "Central hubs hit peak bottlenecks while nearby quiet hubs stay under 30% capacity."),
            ("• Freshness Radius & Pricing Drift: ", "Orders beyond 10 km degrade quality; ad-hoc fees and stacked vouchers hurt margin."),
            ("• Tourist Friction & PII Exposure: ", "Foreign tourists need Visa/Mastercard & English UI; kitchens should never see raw phone/passport."),
        ],
        default_size=8.6, space_after_pt=4.0,
    )

    add_card(slide, 6.78, 1.38, 6.00, 1.82, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 7.02, 1.50, 5.60, 0.26, "WHY UC1: PLACE AN ORDER IS OUR 3-MODEL SPOTLIGHT", font_name=FONT_BODY, size_pt=8.4, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 7.02, 1.80, 5.60, 1.32,
        [
            ("• Highest Architectural Density: ", "Touches 7 domain entities, 4 DAOs, Haversine GPS, Quiet -5% pricing, Voucher & Gateway flows.", EMERALD_LIGHT),
            ("• Cross-UC Anchor: ", "Consumes UC2 hub capacity, dispatches verified orders to UC3 KDS, and feeds UC4 exact VND BI.", WHITE),
            ("• Full Rubric Coverage: ", "Traces seamlessly from Part 2 Analysis -> 3-Layer Design -> Figma SSD-to-UI -> Python/SQL -> T-01..T-05.", SKY),
        ],
        default_size=8.6, default_color=TEXT_ON_DARK, space_after_pt=4.0,
    )

    # 4-UC Portfolio Cards (Groups a-d)
    ucs = [
        (
            "UC1 ★ SPOTLIGHT", "Place an Order", "Group (a) • Ordering",
            "Customer (Local / Tourist)",
            "10 km Haversine check, Busy-Hub redirect, 5% Quiet discount, max-1 voucher, address lock, COD/ONLINE + 10m retry.",
            "T-01..T-05 PASS • NFR-01 (7.27ms)", EMERALD_PRI, EMERALD_SOFT, 0.55,
        ),
        (
            "UC2", "Manage Hubs & Capacity", "Group (c) • CRUD Admin",
            "Administrator",
            "Full CRUD, Suspend/Activate/Archive lifecycle on HCMC hubs & KitchenCapacity thresholds with active-order guard & audit logs.",
            "T-06..T-10 PASS • DR-04 Wired", TEAL, TEAL_SOFT, 3.66,
        ),
        (
            "UC3", "Confirm / Reject Order", "Group (b) • Fulfilment",
            "Kitchen Staff (Dark KDS)",
            "PII-masked kitchen queue, 5m SLA alert, atomic Confirm (BEGIN IMMEDIATE + load++), Reject + RefundPending, Fulfilment.",
            "T-11..T-15 PASS • NFR-03 & NFR-04", COBALT, COBALT_SOFT, 6.77,
        ),
        (
            "UC4", "Management Reports", "Group (d) • Reporting",
            "Operations Manager",
            "Date/Hub KPI aggregation (Sales, Acceptance, Peak Load, Delivery %), Archived hub retention, CSV BOM & PDF export.",
            "T-16..T-20 PASS • NFR-02 & NFR-05", AMBER, AMBER_SOFT, 9.88,
        ),
    ]

    for tag, title, grp, actor, desc, proof, col, soft, ux in ucs:
        fill_bg = EMERALD_SOFT if "SPOTLIGHT" in tag else WHITE
        add_card(slide, ux, 3.42, 2.90, 3.44, fill_color=fill_bg, border_color=col if "SPOTLIGHT" in tag else BORDER, accent_top=col)
        add_pill(slide, ux + 0.14, 3.58, 1.58, 0.25, tag, fill_color=col, text_color=WHITE, size_pt=8.0)
        add_textbox(slide, ux + 0.14, 3.89, 2.62, 0.34, title, font_name=FONT_DISPLAY, size_pt=13.0, bold=True, color=TEXT_DARK)
        add_textbox(slide, ux + 0.14, 4.23, 2.62, 0.36, f"{grp}  |  {actor}", font_name=FONT_BODY, size_pt=8.0, bold=True, color=col, line_spacing=1.12)
        add_rect(slide, ux + 0.14, 4.62, 2.62, 0.012, fill_color=BORDER)
        add_textbox(slide, ux + 0.14, 4.70, 2.62, 1.54, desc, font_name=FONT_BODY, size_pt=8.5, color=TEXT_BODY, line_spacing=1.2)
        add_pill(slide, ux + 0.14, 6.38, 2.62, 0.30, proof, fill_color=WHITE if "SPOTLIGHT" in tag else soft, text_color=col, border_color=col, size_pt=7.8)

    set_notes(slide, 2)


# ---------------------------------------------------------------------------
# Slide 03 — Model 1: Analysis — UC1 Spec & Domain Model Class Diagram (Fig 2.2)
# ---------------------------------------------------------------------------
def build_slide_03_m1_spec_domain(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 3,
        "02 / MODEL 1 — REQUIREMENTS ANALYSIS (6 MARKS)",
        "UC1 Specification, Pre/Post-Conditions & Domain Class Model (Fig 2.2)",
        "Formalizing actors, business rules, and the Domain Model Class Diagram governing UC1: Place an Order.",
        accent=EMERALD_PRI,
        right_tag="MODEL 1: ANALYSIS (6m)",
    )

    # Left-Top Card: UC1 Use Case Specification (Pre/Post/Exceptions)
    add_card(slide, 0.55, 1.36, 5.68, 4.38, fill_color=WHITE, border_color=BORDER, accent_top=EMERALD_PRI)
    add_textbox(slide, 0.74, 1.50, 5.32, 0.28, "UC1: Place an Order — Fully Developed Specification", font_name=FONT_DISPLAY, size_pt=12.0, bold=True, color=TEXT_DARK)
    add_textbox(slide, 0.74, 1.78, 5.32, 0.22, "Candidate #3 • Group (a) Customer Ordering • Author: Le Trung Hung (522H0032)", font_name=FONT_BODY, size_pt=8.0, color=TEXT_MUTED)

    add_rich_paragraphs(
        slide, 0.74, 2.04, 5.32, 3.60,
        [
            ("Actors: ", "Primary: Customer (LocalCustomer | ForeignTourist). Secondary: External Payment Gateway & 10-min System Timer.", EMERALD_DARK),
            ("Pre-Conditions: ", "1) Authenticated customer profile exists. 2) Selected Hub is non-archived. 3) Requested menu items are available at that hub.", TEXT_DARK),
            ("P1 (Success — COD): ", "Order + OrderLines persisted in PendingKitchen; delivery address locked; PaymentTransaction(COD, Pending) created.", TEAL),
            ("P2 (Success — ONLINE): ", "Persisted in PendingPayment first (DR-01); upon gateway approval transitions to PendingKitchen with PaymentStatus=Confirmed.", TEAL),
            ("P3 (Declined / Timeout): ", "Stays in PendingPayment for up to 10 min (hidden from UC3); moves to Cancelled if retry timeout expires.", AMBER),
            ("P4 (Ineligible Hub / Radius): ", "Zero orders persisted; returns error (>10 km or Busy) + alternative quiet hubs.", ROSE),
            ("Exceptions (E1–E3): ", "E1 Out-of-radius/Busy; E2 Invalid/Expired/Archived/Duplicate voucher leaves total unchanged; E3 Declined online retry.", TEXT_DARK),
        ],
        default_size=8.2, space_after_pt=4.0, line_spacing=1.13,
    )

    # Left-Bottom Card: Deterministic Pricing Formula Pill Box
    add_card(slide, 0.55, 5.84, 5.68, 1.06, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 0.76, 5.94, 5.32, 0.22, "DETERMINISTIC PRICING RULES (FR-04 / FR-05 / A-02)", font_name=FONT_BODY, size_pt=8.0, bold=True, color=EMERALD_LIGHT)
    add_textbox(
        slide, 0.76, 6.18, 5.32, 0.62,
        text="DeliveryFee = 15,000 VND (<=3 km) + ceil(km - 3.0) * 5,000 VND\nQuietDiscount = 5% * Subtotal (load <= 30%) -> <=1 Voucher (floor >= 0)",
        font_name=FONT_MONO, size_pt=8.0, color=WHITE, line_spacing=1.22,
    )

    # Right Card: Authentic Figure 2.2 Domain Model Class Diagram
    add_image_fit(
        slide,
        "docs/part2_extracts/fig2_2_domain_model.png",
        6.42, 1.36, 6.36, 5.54,
        pad=0.06, frame_fill=WHITE, frame_border=BORDER, accent_top=NAVY,
        caption="Figure 2.2 — Domain Model Class Diagram (p. 17: Customer, Order, OrderLine, Hub, KitchenCapacity, Voucher)",
        caption_color=NAVY,
    )

    set_notes(slide, 3)


# ---------------------------------------------------------------------------
# Slide 04 — Model 1: Analysis — Activity Diagram (Fig 2.3) & SSD (Fig 2.4)
# ---------------------------------------------------------------------------
def build_slide_04_m1_activity_ssd(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 4,
        "03 / MODEL 1 — REQUIREMENTS ANALYSIS (6 MARKS)",
        "UC1 Activity Diagram (Fig 2.3) & System Sequence Diagram (Fig 2.4)",
        "Authentic Part 2 behavioral models formalizing Haversine radius, Quiet -5%, Single Voucher & COD/ONLINE flows.",
        accent=EMERALD_PRI,
        right_tag="MODEL 1: ANALYSIS (6m)",
    )

    # Left: Fig 2.3 Activity Diagram
    add_image_fit(
        slide,
        "docs/part2_extracts/fig2_3_uc1_activity.png",
        0.55, 1.36, 6.00, 5.54,
        pad=0.08, frame_fill=WHITE, frame_border=BORDER, accent_top=EMERALD_PRI,
        caption="Figure 2.3 — Activity Diagram — UC1: Place an Order (Final Report, p. 20)",
        caption_color=NAVY,
    )

    # Right: Fig 2.4 SSD
    add_image_fit(
        slide,
        "docs/part2_extracts/fig2_4_uc1_ssd.png",
        6.78, 1.36, 6.00, 4.38,
        pad=0.08, frame_fill=WHITE, frame_border=BORDER, accent_top=TEAL,
        caption="Figure 2.4 — System Sequence Diagram (SSD) — UC1: Place an Order (Final Report, p. 21)",
        caption_color=NAVY,
    )

    # Bottom-Right: SSD Operations Summary Strip
    add_card(slide, 6.78, 5.86, 6.00, 1.04, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 6.98, 5.94, 5.65, 0.22, "3 SYSTEM OPERATIONS -> DIRECTLY DRIVE DESIGN & UI", font_name=FONT_BODY, size_pt=8.0, bold=True, color=EMERALD_LIGHT)
    add_textbox(
        slide, 6.98, 6.18, 5.68, 0.66,
        text=(
            "1) requestQuotation(hubId, items, addr)  [alt: >10km/Busy vs Quiet -5%]\n"
            "2) applyVoucher(voucherCode)  [opt: max 1; invalid keeps total]\n"
            "3) submitOrder(method, channel)  [alt: ONLINE Auth/10m vs COD Kitchen]"
        ),
        font_name=FONT_MONO, size_pt=8.0, color=TEXT_ON_DARK, line_spacing=1.18,
    )

    set_notes(slide, 4)


# ---------------------------------------------------------------------------
# Slide 05 — Model 1: Analysis — Order State Machine & Traceability
# ---------------------------------------------------------------------------
def build_slide_05_m1_statemachine(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 5,
        "04 / MODEL 1 — REQUIREMENTS ANALYSIS (6 MARKS)",
        "Order State Machine (Fig 2.5) & Post-Condition Traceability",
        "Explicit 1-to-1 mapping linking every UC1 Post-Condition to exact state transitions across the 11-state lifecycle.",
        accent=EMERALD_PRI,
        right_tag="POST-COND -> STATE MACHINE",
    )

    # Left: Fig 2.5 State Machine
    add_image_fit(
        slide,
        "docs/part2_extracts/fig2_5_order_state_machine.png",
        0.55, 1.36, 4.92, 5.54,
        pad=0.07, frame_fill=WHITE, frame_border=BORDER, accent_top=EMERALD_PRI,
        caption="Figure 2.5 — State Machine: Domain Object Order (Final Report, p. 22)",
        caption_color=NAVY,
    )

    # Right: Explicit Post-Condition -> State Machine Traceability Table
    add_card(slide, 5.68, 1.36, 7.10, 4.30, fill_color=WHITE, border_color=BORDER, accent_top=TEAL)
    add_textbox(slide, 5.88, 1.50, 6.72, 0.28, "Explicit UC1 Post-Condition -> State Transition Traceability", font_name=FONT_DISPLAY, size_pt=12.0, bold=True, color=TEXT_DARK)

    tbl_shape = slide.shapes.add_table(7, 4, Inches(5.84), Inches(1.84), Inches(6.78), Inches(3.68))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.42)
    tbl.columns[1].width = Inches(1.88)
    tbl.columns[2].width = Inches(2.00)
    tbl.columns[3].width = Inches(1.48)

    for c, h in enumerate(["UC1 Post-Condition", "Trigger / Guard", "State Transition", "Verified By"]):
        style_table_cell(tbl.cell(0, c), h, NAVY, WHITE, size_pt=8.0, bold=True)

    rows = [
        ("Eligible Quote", "requestQuotation() [<=10km]", "[*] -> Quoted", "T-01, T-02"),
        ("Voucher Applied", "applyVoucher() [valid, <=1]", "Quoted -> Quoted (self)", "T-04"),
        ("P1: COD Success", "submitOrder(COD) / lockAddr", "Quoted -> PendingKitchen", "T-01"),
        ("P2: ONLINE Auth", "submitOrder(ONLINE) -> ACK", "Quoted -> PendingPay -> Kitchen", "T-02"),
        ("P3: 10m Retry/Exp", "retry()[<=10m] | timeout[>10m]", "PendingPay -> self | Cancelled", "T-05"),
        ("Downstream UC3/4", "confirm -> deliver -> archive", "PendingKitchen -> Delivered", "T-12, T-15, E2E"),
    ]
    for idx, r in enumerate(rows, start=1):
        bg = WHITE if idx % 2 == 1 else ROW_ALT
        style_table_cell(tbl.cell(idx, 0), r[0], bg, TEXT_DARK, size_pt=8.0, bold=True)
        style_table_cell(tbl.cell(idx, 1), r[1], bg, TEXT_BODY, size_pt=7.8, font_name=FONT_MONO)
        style_table_cell(tbl.cell(idx, 2), r[2], bg, EMERALD_DARK, size_pt=8.0, bold=True)
        style_table_cell(tbl.cell(idx, 3), r[3], bg, COBALT, size_pt=8.0, bold=True, align=PP_ALIGN.CENTER)

    # Bottom-Right: Cross-Model Consistency Callout
    add_card(slide, 5.68, 5.82, 7.10, 1.08, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 5.90, 5.92, 6.72, 0.24, "MODEL 1 CONSISTENCY GUARANTEE (RUBRIC KEYWORD)", font_name=FONT_BODY, size_pt=8.0, bold=True, color=EMERALD_LIGHT)
    add_textbox(
        slide, 5.90, 6.18, 6.72, 0.62,
        text=(
            "• Every one of the 11 states in Fig 2.5 matches our SQL orders.order_status CHECK constraint verbatim.\n"
            "• Voucher validation is intentionally a self-transition on Quoted (not a separate state) so invalid vouchers never corrupt order status.\n"
            "• PendingPayment strictly isolates unpaid orders from the UC3 Kitchen Display queue until gateway ACK == Confirmed."
        ),
        font_name=FONT_BODY, size_pt=8.2, color=TEXT_ON_DARK, line_spacing=1.18,
    )

    set_notes(slide, 5)


# ---------------------------------------------------------------------------
# Slide 06 — Model 2: Design — 3-Layer Final DCD (Fig 3.2) & Package Architecture
# ---------------------------------------------------------------------------
def build_slide_06_m2_dcd_packages(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 6,
        "05 / MODEL 2 — OBJECT-ORIENTED DESIGN (6 MARKS)",
        "UC1 Three-Layer Final DCD (Fig 3.2) & Subsystem Package Architecture",
        "Strict top-down dependency separation across View, Controller, Domain, and Data Access layers.",
        accent=TEAL,
        right_tag="MODEL 2: DESIGN (6m)",
    )

    # Left: Fig 3.2 3-Layer Final DCD
    add_image_fit(
        slide,
        "docs/part2_extracts/fig3_2_uc1_3layer_dcd.png",
        0.55, 1.36, 5.45, 5.54,
        pad=0.07, frame_fill=WHITE, frame_border=BORDER, accent_top=TEAL,
        caption="Figure 3.2 — Final Three-Layer Design Class Diagram (DCD) — UC1 (Final Report, p. 41)",
        caption_color=NAVY,
    )

    # Top-Right: Subsystem Package Diagram
    add_image_fit(
        slide,
        "models/02_PackageDiagram.png",
        6.22, 1.36, 6.56, 3.28,
        pad=0.07, frame_fill=WHITE, frame_border=BORDER, accent_top=EMERALD_PRI,
        caption="Figure 4.2 — Integrated Four-Layer Subsystem Package Diagram (UC1–UC4)",
        caption_color=NAVY,
    )

    # Bottom-Right: Dependency Inversion & Layer Contracts Card
    add_card(slide, 6.22, 4.78, 6.56, 2.12, fill_color=NAVY, border_color=NAVY, accent_left=TEAL)
    add_textbox(slide, 6.44, 4.90, 6.18, 0.24, "ARCHITECTURAL SEPARATION & DEPENDENCY RULES", font_name=FONT_BODY, size_pt=8.2, bold=True, color=TEAL_SOFT)
    add_rich_paragraphs(
        slide, 6.44, 5.20, 6.18, 1.60,
        [
            ("1. View / API Layer (OrderPlacementForm / api/uc1_routes.py): ", "Collects inputs & renders DTOs; zero business math or SQL imports.", EMERALD_LIGHT),
            ("2. Controller Layer (OrderController): ", "Coordinates quotation, voucher lookup, DR-01 payment auth, and atomic DAO transactions.", SKY),
            ("3. Domain Layer (Order, OrderLine, Hub, KitchenCapacity, Voucher): ", "Pure Python business rules (Haversine, Decimal pricing, state transitions); zero DB coupling.", WHITE),
            ("4. Data Access Layer (HubDAO, OrderDAO, VoucherDAO, PaymentDAO): ", "Parameterized SQLite SQL via DatabaseManager; enforces FK & CHECK integrity.", AMBER_SOFT),
        ],
        default_size=8.2, default_color=TEXT_ON_DARK, space_after_pt=4.0, line_spacing=1.15,
    )

    set_notes(slide, 6)


# ---------------------------------------------------------------------------
# Slide 07 — Model 2: Design — OOD Sequence (Fig 3.1), CRC & DR-01..DR-03
# ---------------------------------------------------------------------------
def build_slide_07_m2_ood_crc(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 7,
        "06 / MODEL 2 — OBJECT-ORIENTED DESIGN (6 MARKS)",
        "UC1 OOD Multilayer Sequence (Fig 3.1), CRC Cards & Design Refinements",
        "Expanding black-box SSD messages into collaborating layer objects and logged Part 2 -> Part 3 refinements.",
        accent=TEAL,
        right_tag="MODEL 2: DESIGN (6m)",
    )

    # Left: Fig 3.1 OOD Multilayer Sequence Diagram (aspect 0.608 -> fits tall 4.30 x 5.54 frame cleanly)
    add_image_fit(
        slide,
        "docs/part2_extracts/fig3_1_uc1_ood_sequence.png",
        0.55, 1.36, 4.30, 5.54,
        pad=0.06, frame_fill=WHITE, frame_border=BORDER, accent_top=TEAL,
        caption="Fig 3.1 — OOD Sequence (p. 40, incl. PaymentGateway & DR-01)",
        caption_color=NAVY,
    )

    # Top-Right: Condensed CRC Responsibilities Table
    add_card(slide, 5.05, 1.36, 7.73, 2.84, fill_color=WHITE, border_color=BORDER, accent_top=NAVY)
    add_textbox(slide, 5.24, 1.48, 7.35, 0.26, "UC1 CRC Cards — Responsibilities & Collaborators (Sec 3.1.3)", font_name=FONT_DISPLAY, size_pt=11.5, bold=True, color=TEXT_DARK)

    tbl_shape = slide.shapes.add_table(6, 3, Inches(5.22), Inches(1.80), Inches(7.38), Inches(2.28))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.82)
    tbl.columns[1].width = Inches(3.92)
    tbl.columns[2].width = Inches(1.64)

    for c, h in enumerate(["Class (Layer)", "Responsibility (Doing / Knowing)", "Collaborators"]):
        style_table_cell(tbl.cell(0, c), h, NAVY, WHITE, size_pt=8.2, bold=True)

    crc_rows = [
        ("OrderPlacementForm", "Collect hub/cart/address/payment; render quote, warnings & receipt", "OrderController"),
        ("OrderController", "Orchestrate quote, voucher check, DR-01 payment auth & atomic DAO writes", "Order, DAOs, Gateway"),
        ("Order & OrderLine", "Compute Decimal quote, Quiet -5%, voucher, lock address, 11-state transitions", "Hub, Voucher"),
        ("Hub & KitchenCap.", "Calculate Haversine km, check <=10 km radius, Busy & Quiet <=30% load", "OrderController"),
        ("Order/Hub/PayDAO", "SQL CRUD for hubs, alt quiet hubs, vouchers, orders, lines & payment_tx", "DatabaseManager"),
    ]
    for i, r in enumerate(crc_rows, start=1):
        bg = WHITE if i % 2 == 1 else ROW_ALT
        style_table_cell(tbl.cell(i, 0), r[0], bg, TEAL, size_pt=8.0, bold=True, font_name=FONT_MONO)
        style_table_cell(tbl.cell(i, 1), r[1], bg, TEXT_BODY, size_pt=8.1)
        style_table_cell(tbl.cell(i, 2), r[2], bg, TEXT_DARK, size_pt=8.0, bold=True)

    # Bottom-Right: Traceable Design Refinements DR-01, DR-02, DR-03
    add_card(slide, 5.05, 4.34, 7.73, 2.56, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 5.26, 4.46, 7.35, 0.24, "LOGGED UC1 DESIGN REFINEMENTS (PART 2 -> PART 3 AUDIT)", font_name=FONT_BODY, size_pt=8.2, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 5.26, 4.76, 7.35, 2.02,
        [
            ("DR-01 (Pre-Gateway Payment Persistence): ", "Added PaymentTransaction entity, PaymentDAO & PaymentGateway lifeline so ONLINE orders persist in PendingPayment BEFORE gateway auth, enabling 10-min retry.", EMERALD_LIGHT),
            ("DR-02 (Local vs. Tourist Channels): ", "Propagated customer_type (LOCAL/TOURIST), channel rules (VNPAY/MOMO vs VISA/MASTERCARD+CASH), hotel/room fields & VI/EN bilingual menus.", SKY),
            ("DR-03 (Haversine GPS Distance): ", "Upgraded Hub.calculateDistanceKm(String) to numeric Haversine (lat, lng) against real Ho Chi Minh City hub coordinates.", AMBER_SOFT),
        ],
        default_size=8.4, default_color=TEXT_ON_DARK, space_after_pt=6.0, line_spacing=1.18,
    )

    set_notes(slide, 7)


# ---------------------------------------------------------------------------
# Slide 08 — User Interface: 4-Stage Figma Progression + Storefront v3.1
# ---------------------------------------------------------------------------
def build_slide_08_ui_figma(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 8,
        "07 / USER INTERFACE & UX PROGRESSION (5 MARKS + FIGMA BONUS)",
        "4-Stage Figma Design Progression -> Fresh Saigon Emerald Storefront v3.1",
        "From Lo-Fi Sketch and Mid-Fi Wireframe to Warm Coral Figma Prototype & Sprint 2 Fresh Emerald Live UI.",
        accent=COBALT,
        right_tag="UI + FIGMA BONUS (5m)",
    )

    # Top Row: 3 Figma Stages
    stages = [
        ("STAGE 1 • LO-FI SKETCH", "docs/ui_figma/screenshots/01_UC1_LoFi_Sketch.png", "Information Architecture & Flow", TEXT_MUTED, 0.55),
        ("STAGE 2 • MID-FI WIREFRAME", "docs/ui_figma/screenshots/02_UC1_MidFi_Wireframe.png", "SSD Operation Badges ①-④", TEAL, 4.70),
        ("STAGE 3 • HIGH-FI FIGMA", "docs/ui_figma/screenshots/03_UC1A_HighFi_Consumer.png", "Warm Coral (#E54826) Baseline Prototype", COBALT, 8.85),
    ]
    for label, img_rel, cap, col, sx in stages:
        add_pill(slide, sx, 1.36, 2.50, 0.25, label, fill_color=col, text_color=WHITE, size_pt=8.0)
        add_image_fit(
            slide, img_rel, sx, 1.67, 3.93, 2.51,
            pad=0.06, frame_fill=WHITE, frame_border=BORDER, accent_top=col,
            caption=cap, caption_color=TEXT_DARK,
        )

    # Bottom-Left: Stage 4 Live Storefront v3.1 Screenshot
    add_pill(slide, 0.55, 4.30, 3.80, 0.25, "STAGE 4 • SPRINT 2 LIVE: STOREFRONT v3.1", fill_color=EMERALD_PRI, text_color=WHITE, size_pt=8.0)
    add_image_fit(
        slide,
        "docs/demo_screenshots/01_live_uc1_consumer_order.png",
        0.55, 4.61, 4.55, 2.29,
        pad=0.05, frame_fill=WHITE, frame_border=EMERALD_PRI,
        caption="Live Deployed UC1 Storefront (Fresh Saigon Emerald #00B14F / #F7FAF8)",
        caption_color=EMERALD_DARK,
    )

    # Bottom-Right: Figma Interactive Prototype & Sprint 2 UX Iteration Rationale
    add_card(slide, 5.32, 4.30, 7.46, 2.60, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 5.54, 4.42, 7.05, 0.26, "INTERACTIVE PROTOTYPE & SPRINT 2 PALETTE EVOLUTION (SEC 4.3.3)", font_name=FONT_BODY, size_pt=8.4, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 5.54, 4.72, 7.05, 2.08,
        [
            ("• Figma 3-Page Design Kit (Warm Coral #E54826 Baseline): ", "Page 1 Design System Tokens, Page 2 Lo-Fi -> Mid-Fi Wireframes with SSD Badges, Page 3 Interactive Prototype (UC1-A/B/C/Mobile + UC2/UC3/UC4).", WHITE),
            ("• Sprint 2 Upgrade to Fresh Saigon Emerald (#00B14F): ", "Upgraded the live storefront from Warm Coral (#E54826) to Fresh Emerald (#00B14F / #F7FAF8) for higher contrast readability while keeping 100% parity across all 15 SSD operations.", EMERALD_LIGHT),
            ("• Role-Based Staff Portal Separation: ", "Isolated UC2 Hub Ops, UC3 Obsidian Dark KDS, and UC4 Executive BI behind 1-click Staff Sign-In so consumer UX stays zero-clutter.", SKY),
            ("• Hidden QA / Demo Drawer (Ctrl+Shift+D): ", "Provides 1-click Out-of-Radius Cu Chi, Busy Hub Q7, Expired OLD2025, Gateway Decline, and Reset Demo DB triggers during live demos.", AMBER_SOFT),
        ],
        default_size=8.2, default_color=TEXT_ON_DARK, space_after_pt=4.0, line_spacing=1.14,
    )

    set_notes(slide, 8)


# ---------------------------------------------------------------------------
# Slide 09 — User Interface: Explicit SSD-to-UI Transfer
# ---------------------------------------------------------------------------
def build_slide_09_ssd_to_ui(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 9,
        "08 / USER INTERFACE — EXPLICIT SSD-TO-UI TRANSFER (5 MARKS)",
        "Direct Traceability: UC1 SSD System Operations -> Live Storefront Controls",
        "Proving every message & return in Figure 2.4 maps 1-to-1 to live UI controls, REST endpoints, and guard rules.",
        accent=COBALT,
        right_tag="SSD-TO-UI TRANSFER (5m)",
    )

    # Left: 5-Row SSD-to-UI Traceability Table
    add_card(slide, 0.55, 1.36, 6.45, 5.54, fill_color=WHITE, border_color=BORDER, accent_top=COBALT)
    add_textbox(slide, 0.74, 1.48, 6.08, 0.26, "UC1 SSD-to-UI Traceability Matrix (docs/ui_figma/SSD_TO_UI_MAPPING.md)", font_name=FONT_DISPLAY, size_pt=11.0, bold=True, color=TEXT_DARK)

    tbl_shape = slide.shapes.add_table(6, 4, Inches(0.70), Inches(1.80), Inches(6.16), Inches(4.94))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(0.40)
    tbl.columns[1].width = Inches(1.74)
    tbl.columns[2].width = Inches(1.98)
    tbl.columns[3].width = Inches(2.04)

    for c, h in enumerate(["#", "UC1 SSD Operation", "Live UI Control (v3.1)", "Endpoint, Guard & Return"]):
        style_table_cell(tbl.cell(0, c), h, NAVY, WHITE, size_pt=8.0, bold=True)

    rows = [
        ("①", "requestQuotation(hubId, items, coords)", "Top-Left Location Pill + 10 km Leaflet Map + Dish Grid", "POST /api/uc1/quotations\nQuoteDTO (Quiet -5%, ceil km)"),
        ("②", "applyVoucher(orderId, voucherCode)", "Bag Promo Input + SAIGON10 Chip + #uc1-voucher-error", "POST /api/uc1/orders/{id}/voucher\nMax 1; invalid keeps total"),
        ("③", "submitOrder(orderId, method, channel)", "Review Total & Checkout -> Local/Tourist -> Place Order -> #receipt-modal", "POST /api/uc1/orders/{id}/submit\ncollectCashOnDelivery=true (COD) |\npaymentAuthorizationResult"),
        ("④", "retryOnlinePayment(orderId, channel)", "Top-Right Pending Payment Pill + 10m Countdown Modal", "POST /api/uc1/orders/{id}/retry-payment\nAPPROVED->Kitchen; >10m Cancel"),
        ("⑤", "Error Recovery (>10 km / Busy Hub)", "Guard Overlay Banner + 10 km Ring + 1-Click Quiet Hub", "200 QuoteDTO(eligible=False)\nBlocks CTA; suggests Hub Q1"),
    ]
    for idx, r in enumerate(rows, start=1):
        bg = WHITE if idx % 2 == 1 else ROW_ALT
        style_table_cell(tbl.cell(idx, 0), r[0], bg, EMERALD_PRI, size_pt=9.5, bold=True, align=PP_ALIGN.CENTER)
        style_table_cell(tbl.cell(idx, 1), r[1], bg, TEXT_DARK, size_pt=7.8, bold=True, font_name=FONT_MONO)
        style_table_cell(tbl.cell(idx, 2), r[2], bg, TEXT_BODY, size_pt=7.9)
        style_table_cell(tbl.cell(idx, 3), r[3], bg, COBALT, size_pt=7.5, font_name=FONT_MONO)

    # Right-Top: Live Storefront Screenshot with pixel-aligned visual badge callouts
    add_image_fit(
        slide,
        "docs/demo_screenshots/01_live_uc1_consumer_order.png",
        7.20, 1.36, 5.58, 3.88,
        pad=0.06, frame_fill=WHITE, frame_border=EMERALD_PRI, accent_top=EMERALD_PRI,
        caption="Live Fresh Emerald Storefront (http://127.0.0.1:8000)",
        caption_color=EMERALD_DARK,
    )

    # Pixel-verified overlay badges aligned directly to real UI elements on 01_live_uc1_consumer_order.png
    badge_coords = [
        ("①", 9.44, 1.48, EMERALD_PRI),  # Right of Top-Left Delivery Location Pill (-5% v)
        ("②", 10.70, 4.66, TEAL),        # Left of Promo Code / SAIGON10 input row (bottom-right bag)
        ("③", 10.70, 3.68, COBALT),      # Left of emerald Review Total & Checkout CTA / Order Summary
        ("④", 11.50, 1.68, AMBER),       # Anchored directly beneath top-right Pending Payment 1 pill
    ]
    for sym, bx, by, bcol in badge_coords:
        add_pill(slide, bx, by, 0.26, 0.26, sym, fill_color=bcol, text_color=WHITE, border_color=WHITE, size_pt=9.0)

    # Badge ⑤: Explicitly labeled inset guard callout docked cleanly above bag feedback zone
    add_pill(
        slide, 10.62, 2.38, 2.04, 0.22,
        text="⑤ Guard overlay (Busy / >10 km)",
        fill_color=ROSE, text_color=WHITE, border_color=WHITE, size_pt=7.4,
    )

    # Right-Bottom: Visual Key Card
    add_card(slide, 7.20, 5.38, 5.58, 1.52, fill_color=NAVY, border_color=NAVY, accent_left=COBALT)
    add_textbox(slide, 7.42, 5.48, 5.18, 0.24, "INTERACTIVE BADGE KEY & SSD RETURN MAPPING", font_name=FONT_BODY, size_pt=8.0, bold=True, color=SKY)
    add_rich_paragraphs(
        slide, 7.42, 5.74, 5.18, 1.10,
        [
            ("① Location/Map  •  ② Promo (#uc1-voucher-error)  •  ③ Checkout: ", "Zero-reload quote -> voucher -> #receipt-modal (COD collectCashOnDelivery=true & ONLINE paymentAuthorizationResult).", EMERALD_LIGHT),
            ("④ Pending Payment Pill  •  ⑤ Busy/Radius Guard Overlay: ", "Surfaces 10m retry countdowns & 1-click alternative Quiet Hub switching on busy/distance violation.", AMBER_SOFT),
            ("Responsive Mobile Ready: ", "Figma UC1-Mobile (390x844 iPhone 15) + CSS grid collapse preserve 48px tap targets.", WHITE),
        ],
        default_size=8.0, default_color=TEXT_ON_DARK, space_after_pt=3.0, line_spacing=1.13,
    )

    set_notes(slide, 9)


# ---------------------------------------------------------------------------
# Slide 10 — Test Cases (4 Marks): UC1 Post-Condition Derived Tests T-01..T-05
# ---------------------------------------------------------------------------
def build_slide_10_test_cases(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 10,
        "09 / TEST CASES & AUTOMATED VERIFICATION (4 MARKS)",
        "Post-Condition Derived UC1 Test Cases (T-01..T-05) & Full 34/34 Suite",
        "Every UC1 post-condition, exception, and audit edge-case regression is proven by repeatable pytest assertions.",
        accent=EMERALD_PRI,
        right_tag="TEST CASES: 34/34 PASS (4m)",
    )

    # Top: T-01..T-05 Matrix Table
    add_card(slide, 0.55, 1.36, 12.23, 4.18, fill_color=WHITE, border_color=BORDER, accent_top=EMERALD_PRI)
    add_textbox(slide, 0.76, 1.48, 11.80, 0.26, "UC1 Post-Condition Verification Matrix (docs/test_evidence/test_results.md • Author: 522H0032)", font_name=FONT_DISPLAY, size_pt=11.5, bold=True, color=TEXT_DARK)

    tbl_shape = slide.shapes.add_table(6, 5, Inches(0.74), Inches(1.82), Inches(11.85), Inches(3.56))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(0.72)
    tbl.columns[1].width = Inches(2.65)
    tbl.columns[2].width = Inches(3.38)
    tbl.columns[3].width = Inches(4.20)
    tbl.columns[4].width = Inches(0.90)

    for c, h in enumerate(["Test ID", "Input / Scenario Steps", "Expected Post-Condition Result", "Measured Actual Result (pytest)", "Status"]):
        style_table_cell(tbl.cell(0, c), h, NAVY, WHITE, size_pt=8.2, bold=True, align=PP_ALIGN.CENTER if c in (0, 4) else PP_ALIGN.LEFT)

    t_rows = [
        (
            "T-01",
            "Local COD @ Quiet Hub 1 (2/20)\nPOST /quotations (2x item 1) -> /submit (COD/CASH)",
            "Subtotal=150,000; Quiet -5%=7,500; Final=157,500; PendingKitchen; address locked",
            "Exact 7,500.00 VND quiet discount, is_address_locked=True, PendingKitchen & PaymentTransaction(COD, Pending)",
            "PASS",
        ),
        (
            "T-02",
            "Tourist ONLINE VISA Approved\nPOST /quotations (TOURIST, Hub 2) -> /submit (VISA)",
            "order_status=PendingKitchen; payment_status=Confirmed; gateway_ref set",
            "Persisted PendingKitchen, payment_status=Confirmed, address locked, GW-VISA-* reference stored",
            "PASS",
        ),
        (
            "T-03",
            "Out-of-Radius (Cu Chi >10km) & Busy Hub 3 (16/20)\nPOST /quotations for both cases",
            "eligible=False (OUT_OF_RADIUS / HUB_OVERLOADED); suggest Hub 1; 0 orders persisted",
            "Blocked both quotes cleanly, returned alternative_quiet_hubs=[Hub 1], orders count unchanged",
            "PASS",
        ),
        (
            "T-04",
            "Voucher Validation & Single-Voucher Rule\nApply OLD2025, ARCHIVED50, TOURIST20, SAIGON10, 2nd SAIGON10",
            "3 invalid + 2nd attempt rejected with total unchanged; SAIGON10 deducts 10,000.00 VND",
            "All 4 invalid/duplicate calls rejected without mutating total; SAIGON10 deducted exact 10,000.00 VND",
            "PASS",
        ),
        (
            "T-05",
            "ONLINE Declined -> 10m Retry & Timeout\nSubmit DECLINED -> check UC3 -> retry APPROVED / EXPIRED",
            "Held in PendingPayment (+10m), hidden from UC3; APPROVED->PendingKitchen; EXPIRED->Cancelled",
            "PendingPayment excluded from UC3 queue; retry APPROVED routed to kitchen; EXPIRED transitioned to Cancelled",
            "PASS",
        ),
    ]
    for i, r in enumerate(t_rows, start=1):
        bg = WHITE if i % 2 == 1 else ROW_ALT
        style_table_cell(tbl.cell(i, 0), r[0], bg, EMERALD_DARK, size_pt=8.2, bold=True, font_name=FONT_MONO, align=PP_ALIGN.CENTER)
        style_table_cell(tbl.cell(i, 1), r[1], bg, TEXT_DARK, size_pt=8.0)
        style_table_cell(tbl.cell(i, 2), r[2], bg, TEXT_BODY, size_pt=8.0)
        style_table_cell(tbl.cell(i, 3), r[3], bg, TEXT_DARK, size_pt=8.0)
        style_table_cell(tbl.cell(i, 4), r[4], EMERALD_SOFT, EMERALD_DARK, size_pt=8.2, bold=True, align=PP_ALIGN.CENTER)

    # Bottom Strip: Full 34/34 Pytest Suite Breakdown (6 exact categories = 5+15+1+2+5+6 = 34)
    cards = [
        ("5 / 5", "UC1 (T-01..T-05)", "Order, Quiet, Voucher, Retry", EMERALD_PRI, 0.55),
        ("15 / 15", "UC2–4 (T-06..20)", "Hubs CRUD, KDS PII, BI", TEAL, 2.61),
        ("1 / 1", "Full E2E Flow", "UC2->UC1->UC3->4 (0.103s)", COBALT, 4.67),
        ("2 / 2", "Gate 1 Core", "DDL, Seed & Domain Math", INDIGO, 6.73),
        ("5 / 5", "NFR Suite", "7.27ms, 161.83ms, Atomic", AMBER, 8.79),
        ("6 / 6", "Edge Regress.", "Audit Edge-Case Guards", ROSE, 10.85),
    ]
    for val, lbl, sub, col, cx in cards:
        add_card(slide, cx, 5.70, 1.93, 1.18, fill_color=NAVY, border_color=col, accent_top=col)
        add_textbox(slide, cx + 0.10, 5.80, 1.73, 0.34, f"{val} PASS", font_name=FONT_DISPLAY, size_pt=14.0, bold=True, color=col)
        add_textbox(slide, cx + 0.10, 6.16, 1.73, 0.24, lbl, font_name=FONT_BODY, size_pt=8.4, bold=True, color=WHITE)
        add_textbox(slide, cx + 0.10, 6.42, 1.73, 0.38, sub, font_name=FONT_BODY, size_pt=7.8, color=TEXT_ON_DARK)

    set_notes(slide, 10)


# ---------------------------------------------------------------------------
# Slide 11 — Model 3: Programming — O/R Mapping, 11-Table ERD & SQL DDL
# ---------------------------------------------------------------------------
def build_slide_11_m3_erd_sql(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 11,
        "10 / MODEL 3 — PROGRAMMING & DATABASE MAPPING (6 MARKS)",
        "Object-to-Relational Mapping, 11-Table ERD & Core SQL DDL",
        "Normalized SQLite schema (WAL + PRAGMA foreign_keys = ON) enforcing domain invariants at the database layer.",
        accent=AMBER,
        right_tag="MODEL 3: CODE & DB (6m)",
    )

    # Top-Left: 11-Table ERD
    add_image_fit(
        slide,
        "models/03_DatabaseERD.png",
        0.55, 1.36, 6.72, 4.18,
        pad=0.07, frame_fill=WHITE, frame_border=BORDER, accent_top=AMBER,
        caption="Figure 4.3 — 11-Table Relational Database ERD (sql/02_create_tables.sql)",
        caption_color=NAVY,
    )

    # Bottom-Left: O/R Mapping Principles
    add_card(slide, 0.55, 5.66, 6.72, 1.24, fill_color=WHITE, border_color=BORDER, accent_left=EMERALD_PRI)
    add_textbox(slide, 0.76, 5.74, 6.36, 0.22, "OBJECT-TO-RELATIONAL MAPPING RULES (DESIGN -> SQL)", font_name=FONT_BODY, size_pt=8.0, bold=True, color=EMERALD_DARK)
    add_rich_paragraphs(
        slide, 0.76, 5.98, 6.36, 0.86,
        [
            ("• 1:1 & 1:N Composition: ", "hubs <-> kitchen_capacity (1:1 RESTRICT); orders -> order_lines & payment_transactions (1:N CASCADE)."),
            ("• Exact Monetary Types: ", "All prices, fees, discounts & totals use NUMERIC(12,2) + Python Decimal('0.01') (NFR-05)."),
            ("• 5 Composite Indexes: ", "idx_orders_created_hub_status, idx_orders_hub_status_archived, order_lines, payment_tx, hubs."),
        ],
        default_size=8.0, space_after_pt=2.5, line_spacing=1.12,
    )

    # Right: Dark SQL DDL Code Card (100% valid SQLite DDL matching sql/02_create_tables.sql)
    add_card(slide, 7.46, 1.36, 5.32, 5.54, fill_color=OBSIDIAN, border_color=BORDER_DARK, accent_top=EMERALD_PRI)
    add_textbox(slide, 7.64, 1.48, 4.96, 0.24, "sql/02_create_tables.sql — Valid Core UC1 DDL & Index", font_name=FONT_MONO, size_pt=8.2, bold=True, color=EMERALD_LIGHT)

    sql_snippet = (
        "CREATE TABLE orders (\n"
        "  order_id          INTEGER PRIMARY KEY AUTOINCREMENT,\n"
        "  customer_type     VARCHAR(20) NOT NULL\n"
        "                    CHECK (customer_type IN ('LOCAL','TOURIST')),\n"
        "  hub_id            INTEGER NOT NULL REFERENCES hubs(hub_id),\n"
        "  is_address_locked INTEGER NOT NULL DEFAULT 0\n"
        "                    CHECK (is_address_locked IN (0,1)),\n"
        "  subtotal_amount   NUMERIC(12,2) CHECK (subtotal_amount >= 0),\n"
        "  delivery_fee      NUMERIC(12,2) CHECK (delivery_fee >= 0),\n"
        "  quiet_discount    NUMERIC(12,2) DEFAULT 0 CHECK (quiet_discount >= 0),\n"
        "  voucher_code      VARCHAR(40) REFERENCES vouchers(voucher_code),\n"
        "  final_total       NUMERIC(12,2) CHECK (final_total >= 0),\n"
        "  payment_method    VARCHAR(20) NOT NULL\n"
        "                    CHECK (payment_method IN ('COD','ONLINE')),\n"
        "  payment_status    VARCHAR(25) NOT NULL DEFAULT 'Pending'\n"
        "                    CHECK (payment_status IN (\n"
        "                      'Pending','Confirmed','Failed','RefundPending')),\n"
        "  order_status      VARCHAR(25) NOT NULL CHECK (order_status IN (\n"
        "                      'Quoted','PendingPayment','PendingKitchen',\n"
        "                      'Preparing','ReadyForPickup','Dispatched',\n"
        "                      'Delivered','Rejected','Cancelled',\n"
        "                      'DeliveryFailed','Archived')),\n"
        "  created_at        TEXT NOT NULL\n"
        ");\n\n"
        "CREATE TABLE payment_transactions ( -- DR-01\n"
        "  transaction_id  INTEGER PRIMARY KEY AUTOINCREMENT,\n"
        "  order_id        INTEGER NOT NULL REFERENCES orders(order_id),\n"
        "  payment_method  VARCHAR(20) CHECK (payment_method IN ('COD','ONLINE')),\n"
        "  payment_channel VARCHAR(40) NOT NULL,\n"
        "  amount          NUMERIC(12,2) CHECK (amount >= 0),\n"
        "  payment_status  VARCHAR(25) CHECK (payment_status IN (\n"
        "                    'Pending','Confirmed','Failed','RefundPending')),\n"
        "  gateway_ref     VARCHAR(80),\n"
        "  retry_deadline  TEXT\n"
        ");\n\n"
        "CREATE INDEX idx_orders_created_hub_status\n"
        "  ON orders (created_at, hub_id, order_status);"
    )
    add_textbox(
        slide, 7.62, 1.76, 5.02, 5.06,
        text=sql_snippet, font_name=FONT_MONO, size_pt=7.5, color=TEXT_ON_DARK, line_spacing=1.12,
    )

    set_notes(slide, 11)


# ---------------------------------------------------------------------------
# Slide 12 — Model 3: Programming — Modified Sequence & Derived Python Code
# ---------------------------------------------------------------------------
def build_slide_12_m3_code(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 12,
        "11 / MODEL 3 — PROGRAMMING DERIVATION (6 MARKS)",
        "Modified Sequence Diagram (UML Activation Bars) & Derived Python Code",
        "Direct 1-to-1 traceability from Model 2 Design -> SQL/DAO Sequence -> Production Python Implementation.",
        accent=AMBER,
        right_tag="DESIGN -> CODE DERIVATION",
    )

    # Left: Tall UC1 Modified Sequence Diagram (aspect 0.40 fits tall 3.20 x 5.54 frame at full height!)
    add_image_fit(
        slide,
        "UC1_PlaceOrder/UC1_ModifiedSequence.png",
        0.55, 1.36, 3.20, 5.54,
        pad=0.06, frame_fill=WHITE, frame_border=BORDER, accent_top=AMBER,
        caption="UC1_ModifiedSequence.png (UML 2.5.1)",
        caption_color=NAVY,
    )

    # Right: 3 Stacked Code Cards showing exact derived Python methods (8.0pt Menlo, wide 8.83 in cards)
    code_blocks = [
        (
            "1. DOMAIN LOGIC — src/domain/entities.py :: Order.calculate_quotation()",
            EMERALD_PRI,
            1.36, 1.82,
            (
                "def calculate_quotation(self, distance_km: float, is_quiet: bool, rate: float) -> Decimal:\n"
                "    self.subtotal_amount = to_money(sum((l.calculate_line_total() for l in self.order_lines), Decimal('0.00')))\n"
                "    extra_km = 0 if distance_km <= 3.0 else math.ceil(distance_km - 3.0)  # Rule A-02 / DR-06\n"
                "    self.delivery_fee = to_money(Decimal('15000') + Decimal(extra_km) * Decimal('5000'))\n"
                "    self.quiet_discount = to_money(self.subtotal_amount * Decimal(str(rate))) if is_quiet else Decimal('0.00')\n"
                "    self.final_total = to_money(max(Decimal('0.00'), self.subtotal_amount + self.delivery_fee - self.quiet_discount - self.voucher_discount))"
            ),
        ),
        (
            "2. CONTROLLER (DR-01 TWO-PHASE ONLINE) — src/controller/order_controller.py :: submit_order()",
            SKY,
            3.30, 2.00,
            (
                "order.lock_delivery_address()                                   # Post-condition: address immutable\n"
                "order.change_status(OrderStatusEnum.PENDING_PAYMENT)            # DR-01 Phase 1: persist BEFORE gateway\n"
                "with self.db.transaction() as conn:\n"
                "    self.order_dao.update_order_submission(order, conn=conn)\n"
                "    self.payment_dao.insert_transaction(tx, conn=conn)\n"
                "approved = (req.simulate_gateway_result == 'APPROVED')          # DR-01 Phase 2: gateway authorization\n"
                "order.confirm_online_payment(approved)                          # Approved->Kitchen | Failed->10m Retry\n"
                "with self.db.transaction() as conn:\n"
                "    self.order_dao.update_order_status(order.order_id, order.order_status.value, order.payment_status.value, conn=conn)"
            ),
        ),
        (
            "3. ATOMIC DATA ACCESS (NFR-03) — src/dao/db.py :: DatabaseManager.transaction()",
            AMBER,
            5.42, 1.48,
            (
                "@contextmanager\n"
                "def transaction(self) -> Iterator[sqlite3.Connection]:\n"
                "    conn = self.get_connection()                                # PRAGMA foreign_keys=ON; journal_mode=WAL\n"
                "    try:   conn.execute('BEGIN IMMEDIATE;'); yield conn; conn.execute('COMMIT;')\n"
                "    except Exception:\n"
                "        if conn.in_transaction: conn.execute('ROLLBACK;'); raise  # Verified via NFR-03 fault-injection"
            ),
        ),
    ]

    for hdr, col, cy, ch, code_txt in code_blocks:
        add_card(slide, 3.95, cy, 8.83, ch, fill_color=OBSIDIAN, border_color=BORDER_DARK, accent_left=col)
        add_textbox(slide, 4.14, cy + 0.08, 8.48, 0.22, hdr, font_name=FONT_MONO, size_pt=8.2, bold=True, color=col)
        add_textbox(slide, 4.14, cy + 0.32, 8.48, ch - 0.36, code_txt, font_name=FONT_MONO, size_pt=7.7, color=TEXT_ON_DARK, line_spacing=1.14)

    set_notes(slide, 12)


# ---------------------------------------------------------------------------
# Slide 13 — Live Demo Walkthrough (End-to-End Cross-UC Execution)
# ---------------------------------------------------------------------------
def build_slide_13_live_demo(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 13,
        "12 / MODEL 3 — LIVE SYSTEM WALKTHROUGH (6 MARKS)",
        "End-to-End Cross-UC Execution: UC1 -> UC3 -> UC2 -> UC4 Live Demo",
        "Demonstrating all 4 integrated use cases on FastAPI + SQLite (http://127.0.0.1:8000) with real-time DB persistence.",
        accent=EMERALD_PRI,
        right_tag="[LIVE DEMO CUE] 1m 45s",
    )

    # Top Row: 3 Live Staff Portal Screenshots (UC2, UC3, UC4)
    shots = [
        ("UC3 • OBSIDIAN DARK KDS (PII-MASKED)", "docs/demo_screenshots/03_live_uc3_dark_kds.png", "Kitchen Staff — Hub Q1 • Atomic Confirm & Fulfilment", COBALT, 0.55),
        ("UC2 • HUB OPERATIONS BENTO", "docs/demo_screenshots/02_live_uc2_admin_hubs.png", "Administrator • 20-Segment Load Meters & Audit Trail", TEAL, 4.70),
        ("UC4 • EXECUTIVE BI ANALYTICS", "docs/demo_screenshots/04_live_uc4_executive_bi.png", "Operations Manager • VND 0.00 Variance & CSV/PDF", AMBER, 8.85),
    ]
    for pill_txt, rel, cap, col, sx in shots:
        add_pill(slide, sx, 1.36, 3.20, 0.25, pill_txt, fill_color=col, text_color=WHITE, size_pt=7.8)
        add_image_fit(
            slide, rel, sx, 1.67, 3.93, 2.55,
            pad=0.05, frame_fill=WHITE, frame_border=BORDER, accent_top=col,
            caption=cap, caption_color=TEXT_DARK,
        )

    # Bottom Full-Width Dark Live Demo Cue Checklist
    add_card(slide, 0.55, 4.36, 12.23, 2.54, fill_color=NAVY, border_color=EMERALD_PRI, accent_top=EMERALD_PRI)
    add_pill(slide, 0.76, 4.49, 4.55, 0.26, "LIVE DEMO CUE — SWITCH TO http://127.0.0.1:8000", fill_color=EMERALD_PRI, text_color=WHITE, size_pt=8.0)
    add_textbox(
        slide, 5.42, 4.50, 7.18, 0.24,
        text="Ctrl+Shift+D Demo Drawer: Cu Chi (>25 km), Busy Hub Q7, OLD2025, Gateway Decline, Reset DB",
        font_name=FONT_MONO, size_pt=7.8, color=AMBER_SOFT, align=PP_ALIGN.RIGHT,
    )

    steps = [
        (
            "STEP 1 • UC1 STOREFRONT (/)",
            "Hub Q1 (2/20 Quiet -5%), add Special Rare & Brisket Beef Pho (75k), Map (<10 km), Review Total & Checkout, apply SAIGON10 (2nd blocked in #uc1-voucher-error), Local Resident -> Online Payment -> VNPay (note Tourist unlocks VISA/MC), Place Order -> PendingKitchen.",
            EMERALD_PRI, 0.76,
        ),
        (
            "STEP 2 • UC3 DARK KDS",
            "Footer -> Partner & Staff Portal -> 1-click Kitchen Staff — Hub Q1. Inspect PendingKitchen order with masked phone (090****...) & [Masked Street] (Tourist masks SG****23). Click ✓ Confirm Order -> ✓ Mark Delivered (load ++ / --).",
            COBALT, 3.78,
        ),
        (
            "STEP 3 • UC2 HUB OPS",
            "Click Switch Role -> Administrator. Inspect 20-segment capacity load meters (Quiet / Active / Busy dynamic thresholds), active-order archive guard, and immutable Admin Audit Trail.",
            TEAL, 6.80,
        ),
        (
            "STEP 4 • UC4 EXECUTIVE BI",
            "Click Switch Role -> Operations Manager -> Generate Report. Verify live Net Sales increment, Query Speed, Reconciliation Variance: VND 0.00, Chart.js Bar/Donut charts & CSV / PDF export.",
            AMBER, 9.82,
        ),
    ]
    for st_title, st_body, scol, stx in steps:
        add_card(slide, stx, 4.86, 2.86, 1.92, fill_color=KDS_CARD, border_color=scol, accent_left=scol)
        add_textbox(slide, stx + 0.14, 4.94, 2.62, 0.24, st_title, font_name=FONT_BODY, size_pt=8.2, bold=True, color=scol)
        add_textbox(slide, stx + 0.14, 5.20, 2.62, 1.54, st_body, font_name=FONT_BODY, size_pt=7.9, color=TEXT_ON_DARK, line_spacing=1.14)

    set_notes(slide, 13)


# ---------------------------------------------------------------------------
# Slide 14 — Non-Functional Benchmarks (5/5 Proven)
# ---------------------------------------------------------------------------
def build_slide_14_nfrs(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 14,
        "13 / NON-FUNCTIONAL VERIFICATION (5 / 5 PROVEN)",
        "Empirical NFR Benchmarks & Cross-UC Integration Performance",
        "Measured via automated pytest suite (tests/test_nfrs.py & tests/test_integration_e2e.py) — zero hand-waving.",
        accent=EMERALD_PRI,
        right_tag="5 / 5 NFRs PASS",
    )

    # Top Row: 5 NFR Metric Cards
    nfr_cards = [
        ("NFR-01", "7.27 ms", "Target < 1,500 ms", "200 UC1 quotes p95\n(>206x faster; p50=5.46ms)", EMERALD_PRI, 0.55),
        ("NFR-02", "161.83 ms", "Target < 3,000 ms", "50,012 historical orders\n(18.5x faster via indexes)", TEAL, 3.04),
        ("NFR-03", "ROLLBACK", "Atomic BEGIN IMM.", "Injected confirm fault\nrolled back Order & Load", COBALT, 5.53),
        ("NFR-04", "0 LEAKS", "Strict PII Shield", "Zero raw phone, passport\nor street in UC3 payloads", INDIGO, 8.02),
        ("NFR-05", "VND 0.00", "Exact Decimal", "0.00 delta across 50k\n(VND 4,505,785,000.00)", AMBER, 10.51),
    ]
    for code, val, tgt, desc, col, nx in nfr_cards:
        add_card(slide, nx, 1.38, 2.27, 2.02, fill_color=WHITE, border_color=BORDER, accent_top=col)
        add_pill(slide, nx + 0.14, 1.52, 0.90, 0.24, code, fill_color=col, text_color=WHITE, size_pt=8.0)
        add_pill(slide, nx + 1.42, 1.52, 0.70, 0.24, "PASS", fill_color=EMERALD_SOFT, text_color=EMERALD_DARK, border_color=EMERALD_PRI, size_pt=7.8)
        add_textbox(slide, nx + 0.14, 1.84, 2.00, 0.42, val, font_name=FONT_DISPLAY, size_pt=20.0, bold=True, color=col)
        add_textbox(slide, nx + 0.14, 2.28, 2.00, 0.24, tgt, font_name=FONT_MONO, size_pt=8.0, bold=True, color=TEXT_DARK)
        add_textbox(slide, nx + 0.14, 2.54, 2.00, 0.76, desc, font_name=FONT_BODY, size_pt=8.0, color=TEXT_BODY, line_spacing=1.18)

    # Bottom-Left: Native PowerPoint Bar Chart (Measured vs SLA Target % of Budget Used)
    add_card(slide, 0.55, 3.58, 7.10, 3.30, fill_color=WHITE, border_color=BORDER, accent_top=NAVY)
    add_textbox(slide, 0.76, 3.70, 6.68, 0.26, "Latency Benchmarks: Measured (ms) vs. SLA Target Ceiling (ms)", font_name=FONT_DISPLAY, size_pt=11.0, bold=True, color=TEXT_DARK)
    add_textbox(slide, 0.76, 3.96, 6.68, 0.22, "Both NFR-01 and NFR-02 consume under 5.4% of their allowed SLA latency budgets.", font_name=FONT_BODY, size_pt=8.2, color=TEXT_MUTED)

    cdata = CategoryChartData()
    cdata.categories = ["NFR-01: UC1 Quote p95\n(200 Requests)", "NFR-02: UC4 Report\n(50,012 Orders)"]
    cdata.add_series("Measured (ms)", (7.27, 161.83))
    cdata.add_series("SLA Target Ceiling (ms)", (1500.0, 3000.0))

    cframe = slide.shapes.add_chart(
        XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.75), Inches(4.22), Inches(6.70), Inches(2.52), cdata
    )
    chart = cframe.chart
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.legend.font.name = FONT_BODY
    chart.legend.font.size = Pt(8.5)

    plot = chart.plots[0]
    plot.has_data_labels = True
    plot.data_labels.font.name = FONT_MONO
    plot.data_labels.font.size = Pt(8.2)
    plot.data_labels.font.bold = True

    chart.series[0].format.fill.solid()
    chart.series[0].format.fill.fore_color.rgb = EMERALD_PRI
    chart.series[1].format.fill.solid()
    chart.series[1].format.fill.fore_color.rgb = BORDER

    chart.category_axis.tick_labels.font.name = FONT_BODY
    chart.category_axis.tick_labels.font.size = Pt(8.2)
    chart.category_axis.major_tick_mark = XL_TICK_MARK.NONE
    chart.value_axis.maximum_scale = 3400
    chart.value_axis.tick_labels.font.name = FONT_MONO
    chart.value_axis.tick_labels.font.size = Pt(8.0)
    chart.value_axis.major_gridlines.format.line.color.rgb = BORDER

    # Bottom-Right: Cross-UC E2E Integration Verification Card (0.103s)
    add_card(slide, 7.88, 3.58, 4.90, 3.30, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 8.10, 3.70, 4.48, 0.24, "E2E CROSS-UC INTEGRATION PROOF", font_name=FONT_BODY, size_pt=8.2, bold=True, color=EMERALD_LIGHT)
    add_textbox(slide, 8.10, 3.96, 4.48, 0.42, "0.103 s  —  Full 4-UC Lifecycle PASS", font_name=FONT_DISPLAY, size_pt=17.0, bold=True, color=WHITE)
    add_rich_paragraphs(
        slide, 8.10, 4.46, 4.48, 2.26,
        [
            ("1. UC2 Create Hub: ", "Added active Hub E2E - Sala (0/12 capacity).", TEAL_SOFT),
            ("2. UC1 Tourist Order: ", "145k subtotal -> 5% quiet (-7.25k) + TOURIST20 (-20k) + 15k fee = 132,750.00 VND (VISA APPROVED).", EMERALD_LIGHT),
            ("3. UC3 KDS & Deliver: ", "Verified masked PII (D*** M***, CA****91), confirmed (load 0->1), delivered (load 1->0).", SKY),
            ("4. UC4 BI & Export: ", "Filtered to new Hub -> 1 delivered, net 132,750.00 VND, delta 0.00, valid UTF-8 CSV & %PDF-.", AMBER_SOFT),
        ],
        default_size=8.2, default_color=TEXT_ON_DARK, space_after_pt=5.0, line_spacing=1.15,
    )

    set_notes(slide, 14)


# ---------------------------------------------------------------------------
# Slide 15 — Sprint 1–3 Delivery, Individual Contribution & Academic Integrity
# ---------------------------------------------------------------------------
def build_slide_15_sprints_integrity(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 15,
        "14 / PROJECT MANAGEMENT, CONTRIBUTION & INTEGRITY",
        "Sprint 1–3 Velocity (44/44 pts), Solo Ownership & AI Disclosure",
        "Complete 3-sprint burndown (112h -> 0h), 21 meaningful Git commits (522H0032), and transparent academic integrity.",
        accent=EMERALD_PRI,
        right_tag="SPRINTS 1–3: 100% DONE",
    )

    # Left Card: Full 3-Sprint Effort Burndown Native Chart (112h -> 0h)
    add_card(slide, 0.55, 1.38, 7.25, 5.50, fill_color=WHITE, border_color=BORDER, accent_top=EMERALD_PRI)
    add_textbox(slide, 0.78, 1.52, 6.80, 0.28, "Cumulative Project Burndown Across Sprints 1–3 (112h -> 0h)", font_name=FONT_DISPLAY, size_pt=11.5, bold=True, color=TEXT_DARK)
    add_textbox(slide, 0.78, 1.80, 6.80, 0.22, "Sprint 1: 40h (18 pts)  •  Sprint 2: 64h (21 pts)  •  Sprint 3: 8h (5 pts)  =  44/44 Story Points Done", font_name=FONT_BODY, size_pt=8.2, color=TEXT_MUTED)

    cdata = CategoryChartData()
    cdata.categories = [
        "Start\n(112h)",
        "S1 Mid\nPart 1",
        "S1 End\nPart 2",
        "S2 W1\nSQL/Core",
        "S2 W2\nUI/Figma",
        "S2 End\nTests/QA",
        "S3 Mid\nUML/Rpt",
        "Final\nTag v2.0",
    ]
    cdata.add_series("Ideal Burndown (hrs)", (112, 96, 72, 54, 34, 8, 4, 0))
    cdata.add_series("Actual Remaining (hrs)", (112, 92, 72, 48, 22, 8, 3, 0))

    cframe = slide.shapes.add_chart(
        XL_CHART_TYPE.LINE_MARKERS, Inches(0.76), Inches(2.12), Inches(6.85), Inches(4.52), cdata
    )
    chart = cframe.chart
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.legend.font.name = FONT_BODY
    chart.legend.font.size = Pt(8.8)

    plot = chart.plots[0]
    plot.has_data_labels = True
    plot.data_labels.font.name = FONT_MONO
    plot.data_labels.font.size = Pt(8.0)
    plot.data_labels.font.bold = True

    s_ideal = chart.series[0]
    s_ideal.format.line.color.rgb = TEXT_MUTED
    s_ideal.format.line.width = Pt(2.0)
    s_ideal.format.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    s_ideal.marker.size = 5
    s_ideal.data_labels.show_value = False

    s_actual = chart.series[1]
    s_actual.format.line.color.rgb = EMERALD_PRI
    s_actual.format.line.width = Pt(3.25)
    s_actual.marker.size = 8
    s_actual.marker.format.fill.solid()
    s_actual.marker.format.fill.fore_color.rgb = EMERALD_PRI
    s_actual.marker.format.line.color.rgb = WHITE
    s_actual.data_labels.show_value = True
    s_actual.data_labels.font.color.rgb = NAVY

    chart.category_axis.tick_labels.font.name = FONT_BODY
    chart.category_axis.tick_labels.font.size = Pt(8.0)
    chart.category_axis.major_tick_mark = XL_TICK_MARK.NONE
    chart.value_axis.maximum_scale = 120
    chart.value_axis.minimum_scale = 0
    chart.value_axis.major_unit = 20
    chart.value_axis.tick_labels.font.name = FONT_MONO
    chart.value_axis.tick_labels.font.size = Pt(8.0)
    chart.value_axis.major_gridlines.format.line.color.rgb = BORDER

    # Top-Right: 4 Velocity & Contribution Cards
    stats = [
        ("44 / 44", "Story Points (S1-S3)", EMERALD_PRI, 8.02, 1.38),
        ("112h -> 0h", "22/22 Tasks Done", TEAL, 10.48, 1.38),
        ("21", "Meaningful Commits", COBALT, 8.02, 2.52),
        ("100%", "Solo Ownership UC1-4", AMBER, 10.48, 2.52),
    ]
    for val, lbl, col, sx, sy in stats:
        add_card(slide, sx, sy, 2.30, 1.00, fill_color=WHITE, border_color=BORDER, accent_top=col)
        add_textbox(slide, sx + 0.14, sy + 0.16, 2.02, 0.42, val, font_name=FONT_DISPLAY, size_pt=19.0, bold=True, color=col)
        add_textbox(slide, sx + 0.14, sy + 0.62, 2.02, 0.30, lbl, font_name=FONT_BODY, size_pt=8.2, color=TEXT_BODY)

    # Bottom-Right: Self-Assessment & Academic Integrity (AI Disclosure)
    add_card(slide, 8.02, 3.68, 4.76, 3.20, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 8.24, 3.80, 4.35, 0.24, "SELF-ASSESSMENT & ACADEMIC INTEGRITY", font_name=FONT_BODY, size_pt=8.2, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 8.24, 4.10, 4.35, 2.68,
        [
            ("Individual Contribution (522H0032): ", "Sole author of 16 PlantUML+16 PNG UML models, 11-table SQL DDL, 14,990 LOC across 40 files, FastAPI v2.0.0, Storefront v3.1, Figma kit & 34 pytest tests.", WHITE),
            ("Sprint 3 Polish (US-10, 5 pts): ", "Added Executive Summary, Self-Assessment Marking Workbook, UML 2.5.1 activation bars across UC1-UC4, Final Slides/Transcript & GitHub Tag v2.0.", EMERALD_LIGHT),
            ("Transparent AI Disclosure: ", "Generative AI assisted with boilerplate scaffolding, PlantUML syntax checks, and QA auditing — fully logged in Workbook 'AI Usage Log' & Report Appendix.", SKY),
            ("Human Verification: ", "Every design refinement (DR-01..DR-06), SQL constraint, NFR run, and live UI flow was manually verified and signed by Le Trung Hung (522H0032).", AMBER_SOFT),
        ],
        default_size=8.0, default_color=TEXT_ON_DARK, space_after_pt=4.2, line_spacing=1.14,
    )

    set_notes(slide, 15)


# ---------------------------------------------------------------------------
# Slide 16 — Conclusions, Limitations & Thank You
# ---------------------------------------------------------------------------
def build_slide_16_conclusion(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, NAVY)

    add_rect(slide, 0.0, 0.0, 0.16, SLIDE_H, fill_color=EMERALD_PRI)
    add_rect(slide, 7.25, 0.0, SLIDE_W - 7.25, SLIDE_H, fill_color=OBSIDIAN)
    add_rect(slide, 7.25, 0.0, 0.025, SLIDE_H, fill_color=BORDER_DARK)

    # Left Column: Conclusions & Honest Limitations
    add_textbox(slide, 0.76, 0.56, 6.10, 0.26, "15 / CONCLUSIONS, LIMITATIONS & FUTURE ROADMAP", font_name=FONT_BODY, size_pt=8.8, bold=True, color=EMERALD_LIGHT)
    add_textbox(slide, 0.74, 0.88, 6.10, 0.72, "Thank you.", font_name=FONT_DISPLAY, size_pt=40.0, bold=True, color=WHITE)
    add_textbox(slide, 0.76, 1.64, 6.10, 0.36, "SaigonBite OFDH — Team A1 • Le Trung Hung (522H0032)", font_name=FONT_BODY, size_pt=13.0, color=TEXT_ON_DARK)

    add_card(slide, 0.76, 2.20, 6.12, 2.04, fill_color=NAVY_ELEV, border_color=BORDER_DARK, accent_left=EMERALD_PRI)
    add_textbox(slide, 0.98, 2.32, 5.70, 0.24, "KEY ACHIEVEMENTS", font_name=FONT_BODY, size_pt=8.2, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 0.98, 2.60, 5.70, 1.54,
        [
            ("• Unbroken 3-Model Traceability: ", "UC1 traced end-to-end across 16 PlantUML+16 PNG UML models, Figma SSD-to-UI, and 14,990 LOC / 40 files.", WHITE),
            ("• 100% Verification: ", "34/34 pytest PASS (T-01..T-20, E2E 0.103s, 6 edge regressions) & 5/5 NFRs (p95=7.27ms, 50k=161.83ms, VND 0.00 delta).", EMERALD_LIGHT),
            ("• Complete 4-UC Deployment: ", "Fresh Saigon Emerald Storefront v3.1 + Staff Portal live on FastAPI v2.0.0, 11 SQL tables & 21 Git commits.", SKY),
        ],
        default_size=8.4, default_color=TEXT_ON_DARK, space_after_pt=4.5, line_spacing=1.15,
    )

    add_card(slide, 0.76, 4.44, 6.12, 2.38, fill_color=NAVY_ELEV, border_color=BORDER_DARK, accent_left=AMBER)
    add_textbox(slide, 0.98, 4.56, 5.70, 0.24, "HONEST LIMITATIONS & FUTURE ROADMAP", font_name=FONT_BODY, size_pt=8.2, bold=True, color=AMBER_SOFT)
    add_rich_paragraphs(
        slide, 0.98, 4.84, 5.70, 1.88,
        [
            ("1. Simulated Payment & Fulfilment: ", "VNPay/MoMo/Visa gateway authorization and courier GPS events are simulated locally -> Next: live webhooks & shipper app.", WHITE),
            ("2. Single-Node SQLite WAL: ", "Ideal for deterministic local grading; production HCMC concurrency -> Next: PostgreSQL + PostGIS spatial queries.", TEXT_ON_DARK),
            ("3. Role-Based Auth Hardening: ", "1-click Staff Sign-In streamlines demo review -> Next: OAuth2 / JWT RBAC with salted password hashing & audit sessions.", TEXT_ON_DARK),
        ],
        default_size=8.3, default_color=TEXT_ON_DARK, space_after_pt=5.0, line_spacing=1.16,
    )

    # Right Column: Submission Links & Artifact Summary
    add_textbox(slide, 7.66, 0.66, 5.10, 0.26, "FINAL SUBMISSION LINKS & ARTIFACTS (TAG v2.0)", font_name=FONT_BODY, size_pt=8.8, bold=True, color=EMERALD_LIGHT)

    links = [
        ("GITHUB REPOSITORY & RELEASE v2.0", "https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1\nhttps://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1/releases/tag/v2.0", EMERALD_PRI),
        ("FIGMA DESIGN KIT & INTERACTIVE PROTOTYPE", "https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH\nhttps://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH?page-id=2%3A3&node-id=3-3&starting-point-node-id=3%3A3", COBALT),
        ("LIVE WEB APP & OPENAPI SWAGGER DOCS", "http://127.0.0.1:8000  (Storefront v3.1 + Staff Portal)\nhttp://127.0.0.1:8000/docs  (26 REST paths / 27 HTTP ops)", TEAL),
        ("FINAL SUBMISSION PACKAGE (submission/)", "TeamA1_BRS_SRS_for_SaigonBite.pdf • TeamA1_Presentation_for_SaigonBite.pptx\nTeamA1_Project_Transcript.txt • TeamA1_Model_Source_Files.zip (34 entries)", AMBER),
    ]
    ly = 1.08
    for hdr, body, col in links:
        add_card(slide, 7.66, ly, 5.12, 1.32, fill_color=KDS_CARD, border_color=BORDER_DARK, accent_left=col)
        add_textbox(slide, 7.88, ly + 0.10, 4.74, 0.24, hdr, font_name=FONT_BODY, size_pt=8.2, bold=True, color=col)
        add_textbox(slide, 7.88, ly + 0.36, 4.74, 0.88, body, font_name=FONT_MONO, size_pt=7.6, color=WHITE, line_spacing=1.20)
        ly += 1.46

    set_notes(slide, 16)


# ---------------------------------------------------------------------------
# Out-of-Bounds (OOB) Verification Helper
# ---------------------------------------------------------------------------
def check_out_of_bounds(prs: Presentation, tol_in: float = 0.02) -> list[str]:
    issues: list[str] = []
    max_w = SLIDE_W + tol_in
    max_h = SLIDE_H + tol_in
    for s_idx, slide in enumerate(prs.slides, start=1):
        for sh_idx, shp in enumerate(slide.shapes, start=1):
            left = shp.left / 914400.0
            top = shp.top / 914400.0
            right = (shp.left + shp.width) / 914400.0
            bottom = (shp.top + shp.height) / 914400.0
            if left < -tol_in or top < -tol_in or right > max_w or bottom > max_h:
                issues.append(
                    f"Slide {s_idx} Shape {sh_idx} ({shp.name}): "
                    f"L={left:.3f}, T={top:.3f}, R={right:.3f}, B={bottom:.3f}"
                )
    return issues


def build_deck() -> Path:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)

    builders = [
        build_slide_01_cover,
        build_slide_02_vision_scope,
        build_slide_03_m1_spec_domain,
        build_slide_04_m1_activity_ssd,
        build_slide_05_m1_statemachine,
        build_slide_06_m2_dcd_packages,
        build_slide_07_m2_ood_crc,
        build_slide_08_ui_figma,
        build_slide_09_ssd_to_ui,
        build_slide_10_test_cases,
        build_slide_11_m3_erd_sql,
        build_slide_12_m3_code,
        build_slide_13_live_demo,
        build_slide_14_nfrs,
        build_slide_15_sprints_integrity,
        build_slide_16_conclusion,
    ]
    for fn in builders:
        fn(prs)

    oob = check_out_of_bounds(prs)
    prs.save(str(OUTPUT_PATH))
    print(f"Generated final presentation: {OUTPUT_PATH} ({OUTPUT_PATH.stat().st_size / 1024:.1f} KB)")
    print(f"Total slides: {len(prs.slides)}")
    print(f"Out-of-bounds shapes: {len(oob)}")
    for msg in oob:
        print("  OOB:", msg)
    if oob:
        raise RuntimeError(f"Found {len(oob)} out-of-bounds shapes!")
    return OUTPUT_PATH


if __name__ == "__main__":
    build_deck()
