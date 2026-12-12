"""
Build SaigonBite OFDH Final Project Presentation (16 Widescreen Slides)
and Synchronized Narration Transcript.
Team A1 • Author: Le Trung Hung (522H0032)

Strictly aligned to the 30-mark Final Video Grading Rubric
(RAD Final Project Requirements, Pages 7 & 10–11), tracing
UC1: Place an Order across all 3 Models (Analysis -> Design -> Programming),
Figma UI + SSD-to-UI transfer, Post-Condition Test Cases, Live 4-UC Demo,
5 Proven NFRs, and Sprint 1–3 Agile Delivery.

Generates:
  - submission/TeamA1_Presentation_for_SaigonBite.pptx
  - submission/TeamA1_Project_Transcript.txt
Canvas: 13.333 x 7.5 in (16:9 widescreen)
Palette: Fresh Saigon Emerald (#00B14F / #009944 / #E6F9EE) + Midnight Navy (#0F172A) + Slate (#F7FAF8)
"""

from __future__ import annotations

import textwrap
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
TRANSCRIPT_PATH = PROJECT_ROOT / "submission" / "TeamA1_Project_Transcript.txt"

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
WHITE = RGBColor(0xFF, 0xFF, 0xFF)         # #FFFFFF Pure Paper White

EMERALD_PRI = RGBColor(0x00, 0xB1, 0x4F)   # #00B14F Fresh Saigon Emerald
EMERALD_DARK = RGBColor(0x00, 0x99, 0x44)  # #009944 Deep Emerald Accent
EMERALD_SOFT = RGBColor(0xE6, 0xF9, 0xEE)  # #E6F9EE Emerald Soft Tint
EMERALD_LIGHT = RGBColor(0x4A, 0xDE, 0x80) # #4ADE80 Emerald Light on Dark

TEAL = RGBColor(0x0D, 0x94, 0x88)          # #0D9488 Quiet Teal
TEAL_SOFT = RGBColor(0xCC, 0xFB, 0xF1)     # #CCFBF1 Mint Teal Tint
COBALT = RGBColor(0x25, 0x63, 0xEB)        # #2563EB Executive Cobalt
COBALT_SOFT = RGBColor(0xEF, 0xF6, 0xFF)   # #EFF6FF Cobalt Soft
SKY = RGBColor(0x38, 0xBD, 0xF8)           # #38BDF8 KDS Cyan
INDIGO = RGBColor(0x63, 0x66, 0xF1)        # #6366F1 PII Shield Indigo

AMBER = RGBColor(0xD9, 0x77, 0x06)         # #D97706 Amber Gold
AMBER_SOFT = RGBColor(0xFE, 0xF3, 0xC7)    # #FEF3C7 Amber Tint
ROSE = RGBColor(0xE1, 0x1D, 0x48)          # #E11D48 Busy/Error Crimson

TEXT_DARK = RGBColor(0x0F, 0x17, 0x2A)     # #0F172A Primary Ink
TEXT_BODY = RGBColor(0x33, 0x41, 0x55)     # #334155 Body Ink
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)    # #64748B Muted Ink
TEXT_ON_DARK = RGBColor(0xCB, 0xD5, 0xE1)  # #CBD5E1 Light Slate on Navy

BORDER = RGBColor(0xE2, 0xE8, 0xF0)        # #E2E8F0 Card Hairline
BORDER_DARK = RGBColor(0x33, 0x41, 0x55)   # #334155 Dark Card Border
ROW_ALT = RGBColor(0xF1, 0xF5, 0xF9)       # #F1F5F9 Table Alt Row

FONT_DISPLAY = "Aptos Display"
FONT_BODY = "Aptos"
FONT_MONO = "Menlo"


# ---------------------------------------------------------------------------
# Speaker Notes — Single Source of Truth for PPTX Notes & Project Transcript
# Target: ~880 spoken words (~6:50 speech @ 130 WPM + ~1:15 live demo = ~08:20)
# ---------------------------------------------------------------------------
SLIDE_RUBRIC_TAGS = {
    3: "Model 1 — Analysis · Pre/Post-Conditions & Domain Class Model",
    4: "Model 1 — Analysis · Activity Diagram & SSD Operations",
    5: "Model 1 — Analysis · Post-Condition -> State Machine",
    6: "Model 2 — Design · Three-Layer Architecture & Package Separation",
    7: "Model 2 — Design · OOD Multilayer Sequence, CRC & Core Decisions",
    8: "User Interface · 4-Stage Figma Process & Live Web App",
    9: "User Interface · Explicit SSD-to-UI Transfer",
    10: "Test Cases · Post-Condition Derived UC1 Tests & 34/34 Suite",
    11: "Model 3 — Programming · Object-to-Relational Mapping & SQL DDL",
    12: "Model 3 — Programming · Modified Sequence -> Python Derivation",
    13: "Model 3 — Programming · Live Cross-UC End-to-End Execution",
    14: "Non-Functional Requirements & Empirical Verification (5/5 Proven)",
    15: "Agile Execution, Solo Ownership & AI Disclosure",
    16: "Conclusions, Limitations & Project Links",
}

SLIDE_NOTES = {
    1: (
        "[00:00 – 00:20] Slide 1 — Cover & Introduction\n"
        "Hello everyone. I am Le Trung Hung, student ID 522H0032, presenting SaigonBite for Team A1. "
        "Over the next eight minutes, I will trace UC1: Place an Order across Analysis, Design, Figma UI, automated tests, code, and a live four-use-case demo."
    ),
    2: (
        "[00:20 – 00:45] Slide 2 — System Vision & 4-UC Scope\n"
        "SaigonBite solves three cloud-kitchen issues in Ho Chi Minh City: uneven hub load, ten-kilometer freshness limits, and tourist payment barriers. "
        "The platform integrates four use cases across all RAD groups: UC1 Place an Order, UC3 Kitchen Orders, UC2 Manage Hubs, and UC4 Management Reports."
    ),
    3: (
        "[00:45 – 01:20] Slide 3 — Model 1: Analysis (UC1 Spec & Domain Model)\n"
        "In Model 1, Analysis, UC1 serves LocalCustomer and ForeignTourist, with Payment Gateway and a 10-minute Timer as secondary actors. "
        "Pre-conditions require an active hub and available items. "
        "Post-conditions lock COD orders in PendingKitchen, hold ONLINE orders in PendingPayment with a 10-minute retry, and save zero orders on ineligible hubs. "
        "Figure 2.2 captures these domain classes."
    ),
    4: (
        "[01:20 – 01:55] Slide 4 — Model 1: Analysis (Activity Fig 2.3 & SSD Fig 2.4)\n"
        "Figure 2.3 shows the UC1 Activity Diagram and Figure 2.4 shows the SSD. "
        "Each quotation checks ten-kilometer Haversine distance and hub capacity, rejecting busy or distant hubs with quiet suggestions. "
        "Pricing charges 15,000 VND up to three kilometers, 5,000 VND per extra rounded-up kilometer, and a 5 percent quiet discount at or below 30 percent load. "
        "Figure 2.4 formalizes requestQuotation, applyVoucher, and submitOrder."
    ),
    5: (
        "[01:55 – 02:30] Slide 5 — Model 1: Analysis (Order State Machine Fig 2.5)\n"
        "Figure 2.5 links every UC1 post-condition directly to our 11-state Order State Machine. "
        "Eligible quotes enter Quoted, and applyVoucher runs a self-transition on Quoted. "
        "COD locks the address and enters PendingKitchen directly. "
        "ONLINE enters PendingPayment for up to ten minutes of retry before cancelling, while confirmed payments move to PendingKitchen and through UC3 fulfilment to Delivered and Archived."
    ),
    6: (
        "[02:30 – 03:00] Slide 6 — Model 2: Design (3-Layer DCD Fig 3.2 & Packages)\n"
        "In Model 2, Design, Figure 3.2 and our Package Diagram enforce strict top-down layering. "
        "OrderPlacementForm calls only OrderController, which coordinates domain entities — Order, Hub, KitchenCapacity, and Voucher — and delegates SQL persistence to the DAO layer. "
        "Neither View nor Domain imports database code."
    ),
    7: (
        "[03:00 – 03:35] Slide 7 — Model 2: Design (OOD Sequence Fig 3.1 & CRC)\n"
        "Figure 3.1 expands the SSD across View, Controller, Domain, Data Access, and PaymentGateway, aligned with our CRC responsibilities. "
        "Three core decisions anchor the design: two-phase persistence saves PendingPayment before gateway authorization; "
        "Local and Tourist channels separate VNPay and MoMo from Visa and Mastercard with bilingual menus; "
        "and Haversine GPS enforces the ten-kilometer radius."
    ),
    8: (
        "[03:35 – 04:05] Slide 8 — UI/UX Design: 4-Stage Figma Process & Web App\n"
        "For User Interface Design, we progressed through four Figma stages: low-fidelity sketch, mid-fidelity wireframe with SSD badges, "
        "high-fidelity interactive prototype, and our live responsive web app. "
        "Customers order through the storefront with an interactive map, while UC2, UC3, and UC4 sit behind one-click Role-Based Staff Sign-In."
    ),
    9: (
        "[04:05 – 04:40] Slide 9 — UI/UX Design: Explicit SSD-to-UI Transfer\n"
        "This slide maps Figure 2.4 one-to-one onto the live storefront. "
        "Operation 1, requestQuotation, binds to the Location Pill, Map Modal, and dish grid. "
        "Operation 2, applyVoucher, connects to the Promo Code Box and Inline Error Alert. "
        "Operation 3, submitOrder, drives checkout into the Order Receipt Modal. "
        "Operations 4 and 5 power the Pending Payment 10-Min Timer and Busy-Hub Alternative Selector."
    ),
    10: (
        "[04:40 – 05:15] Slide 10 — Test Cases: Post-Condition UC1 Tests & 34/34 Suite\n"
        "Five automated tests — T-01 through T-05 — derive directly from UC1 post-conditions. "
        "T-01 verifies Local COD with the 5 percent quiet discount; T-02 verifies Tourist Visa approval; "
        "T-03 blocks out-of-radius and busy hubs with zero saved orders; T-04 validates SAIGON10 while rejecting invalid codes; "
        "and T-05 verifies 10-minute retry and timeout. All 34 automated pytest tests pass."
    ),
    11: (
        "[05:15 – 05:45] Slide 11 — Model 3: Programming (ERD & SQL DDL)\n"
        "In Model 3, Programming, our design maps to an 11-table normalized SQLite schema with foreign keys enabled. "
        "Database CHECK constraints enforce all eleven Order states and four Payment statuses. "
        "Currency columns use NUMERIC(12,2) to prevent rounding drift, and five composite indexes keep 50,000-order queries fast."
    ),
    12: (
        "[05:45 – 06:15] Slide 12 — Model 3: Programming (Modified Sequence & Python)\n"
        "On the left, the UC1 Modified Sequence Diagram adds UML 2.5.1 activation bars and exact SQL DAO calls. "
        "On the right, three Python methods implement it directly: Order.calculate_quotation enforces exact Decimal pricing, "
        "OrderController.submit_order runs two-phase ONLINE persistence, and DatabaseManager.transaction guarantees atomic BEGIN IMMEDIATE commits and rollbacks."
    ),
    13: (
        "[06:15 – 07:30] Slide 13 — Live System Demo Walkthrough (1 min 15 sec)\n"
        "[LIVE DEMO CUE — Switch to http://127.0.0.1:8000 (uvicorn running)]\n"
        "Now let us see all four use cases running live on FastAPI and SQLite.\n"
        "[LIVE DEMO CUE — Step 1: UC1 Storefront (0:00 – 0:30)]\n"
        "In UC1 Storefront, I choose Quiet Hub Q1, add Special Rare & Brisket Beef Pho at 75,000 VND, and open the Location Pill to confirm distance under ten kilometers for the 5 percent quiet discount. "
        "I click Review Total & Checkout, apply SAIGON10 for 10,000 VND off, confirm a second voucher is rejected, select Local Resident with VNPay — noting Tourist / Hotel supports VISA and Mastercard — and click Place Order to confirm PendingKitchen.\n"
        "[LIVE DEMO CUE — Step 2: UC3 Dark KDS (0:30 – 0:47)]\n"
        "Next, I open Partner & Staff Portal as Kitchen Staff — Hub Q1. The dark KDS masks customer PII. Clicking Confirm Order starts Preparing and increments load, and Mark Delivered completes fulfilment.\n"
        "[LIVE DEMO CUE — Step 3: UC2 Hub Operations (0:47 – 1:00)]\n"
        "Switching to Administrator opens UC2 Hub Operations with 20-segment load meters, archive protection, and the audit trail.\n"
        "[LIVE DEMO CUE — Step 4: UC4 Executive BI (1:00 – 1:15)]\n"
        "Finally, switching to Operations Manager and clicking Generate Report updates net sales, query speed, VND 0.00 variance, charts, and CSV or PDF exports.\n"
        "[LIVE DEMO CUE — Switch back to PowerPoint Slide 14]"
    ),
    14: (
        "[07:30 – 07:50] Slide 14 — Non-Functional Benchmarks (5/5 Proven)\n"
        "All five NFRs pass in pytest: NFR-01 runs at 7.27 milliseconds p95; NFR-02 aggregates 50,012 orders in 161.83 milliseconds; "
        "NFR-03 proves atomic rollback; NFR-04 confirms zero PII leaks; and NFR-05 verifies VND 0.00 variance across 4.506 billion VND, with full E2E in 0.103 seconds."
    ),
    15: (
        "[07:50 – 08:05] Slide 15 — Sprint 1–3 Delivery & AI Transparency\n"
        "Across Sprints 1 to 3, I completed all 44 story points and 112 planned hours across 14,990 lines of code, 16 UML models, and 23 Git commits under ID 522H0032. "
        "All Generative AI support is transparently logged in our AI Usage Log and manually verified."
    ),
    16: (
        "[08:05 – 08:20] Slide 16 — Conclusions, Limitations & Thank You\n"
        "In conclusion, SaigonBite delivers end-to-end traceability from Analysis to 34 passing tests. "
        "Current stubs for gateways and GPS would scale to live webhooks, PostgreSQL, and JWT RBAC in production. "
        "All GitHub and Figma links are ready for review. Thank you for watching!"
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
    size_pt: float = 10.5,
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
    default_size: float = 10.0,
    default_color: RGBColor = TEXT_BODY,
    space_after_pt: float = 5.0,
    line_spacing: float = 1.18,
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
    size_pt: float = 8.6,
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
            size_pt=8.8,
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
    size_pt: float = 8.8,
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
    p.line_spacing = 1.10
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
    right_tag: str = "TEAM A1",
    bg_color: RGBColor = CANVAS,
) -> None:
    set_slide_bg(slide, bg_color)

    add_rect(slide, 0.0, 0.0, SLIDE_W, 0.055, fill_color=NAVY)
    add_rect(slide, 0.0, 0.0, 3.4, 0.055, fill_color=accent)

    add_textbox(
        slide, 0.55, 0.16, 7.2, 0.24,
        text=eyebrow, font_name=FONT_BODY, size_pt=9.0, bold=True, color=accent,
    )
    add_pill(
        slide, 10.30, 0.15, 2.48, 0.26,
        text=right_tag, fill_color=WHITE, text_color=NAVY, border_color=accent, size_pt=8.2,
    )

    add_textbox(
        slide, 0.55, 0.40, 12.23, 0.44,
        text=title, font_name=FONT_DISPLAY, size_pt=22.5, bold=True, color=TEXT_DARK,
    )
    add_textbox(
        slide, 0.55, 0.86, 12.23, 0.28,
        text=subtitle, font_name=FONT_BODY, size_pt=10.8, color=TEXT_MUTED,
    )
    add_rect(slide, 0.55, 1.20, 12.23, 0.015, fill_color=BORDER)

    add_rect(slide, 0.55, 7.06, 12.23, 0.012, fill_color=BORDER)
    add_textbox(
        slide, 0.55, 7.12, 8.8, 0.24,
        text="SaigonBite OFDH • Team A1 (522H0032)",
        font_name=FONT_BODY, size_pt=8.4, color=TEXT_MUTED,
    )
    add_textbox(
        slide, 11.40, 7.12, 1.38, 0.24,
        text=f"{slide_num:02d}/{TOTAL_SLIDES:02d}",
        font_name=FONT_MONO, size_pt=8.6, bold=True, color=accent, align=PP_ALIGN.RIGHT,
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

    add_rect(slide, 0.0, 0.0, 0.16, SLIDE_H, fill_color=EMERALD_PRI)
    add_rect(slide, 7.55, 0.0, SLIDE_W - 7.55, SLIDE_H, fill_color=OBSIDIAN)
    add_rect(slide, 7.55, 0.0, 0.025, SLIDE_H, fill_color=BORDER_DARK)

    add_pill(
        slide, 0.72, 0.62, 3.60, 0.34,
        text="RAD FINAL PROJECT • TEAM A1",
        fill_color=NAVY_ELEV, text_color=EMERALD_LIGHT, border_color=EMERALD_PRI, size_pt=9.2,
    )

    add_textbox(
        slide, 0.72, 1.24, 6.45, 0.85,
        text="SaigonBite OFDH",
        font_name=FONT_DISPLAY, size_pt=46.0, bold=True, color=WHITE,
    )
    add_textbox(
        slide, 0.72, 2.14, 6.45, 0.56,
        text="Online Food Delivery Hub — HCMC",
        font_name=FONT_DISPLAY, size_pt=19.0, bold=False, color=EMERALD_LIGHT,
    )
    add_textbox(
        slide, 0.72, 2.86, 6.35, 0.88,
        text="Spotlight UC1: Place an Order across Analysis, Design & Programming — with Figma UX, 34 tests & 5 proven NFRs.",
        font_name=FONT_BODY, size_pt=12.5, color=TEXT_ON_DARK, line_spacing=1.28,
    )

    pills = [
        ("M1: Analysis", EMERALD_PRI),
        ("M2: Design", TEAL),
        ("UI & Tests", COBALT),
        ("M3: Code", AMBER),
    ]
    px = 0.72
    for lbl, col in pills:
        add_pill(slide, px, 4.02, 1.56, 0.32, lbl, fill_color=NAVY_ELEV, text_color=WHITE, border_color=col, size_pt=9.0)
        px += 1.64

    add_card(slide, 0.72, 4.74, 6.42, 1.98, fill_color=NAVY_ELEV, border_color=BORDER_DARK, accent_left=EMERALD_PRI)
    add_textbox(slide, 0.96, 4.90, 5.95, 0.24, "PRESENTER", font_name=FONT_BODY, size_pt=9.0, bold=True, color=EMERALD_LIGHT)
    add_textbox(slide, 0.96, 5.18, 5.95, 0.42, "Team A1 • Le Trung Hung (522H0032)", font_name=FONT_DISPLAY, size_pt=18.0, bold=True, color=WHITE)
    add_textbox(
        slide, 0.96, 5.68, 5.95, 0.88,
        text="RAD Semester 01 (2026–2027) • Solo Contributor (UC1–UC4)",
        font_name=FONT_BODY, size_pt=11.0, color=TEXT_ON_DARK,
    )

    add_textbox(slide, 7.92, 0.56, 4.95, 0.26, "LIVE WEB STOREFRONT — UC1", font_name=FONT_BODY, size_pt=9.0, bold=True, color=EMERALD_LIGHT)
    add_image_fit(
        slide,
        "docs/demo_screenshots/01_live_uc1_consumer_order.png",
        7.92, 0.90, 4.96, 3.25,
        pad=0.06, frame_fill=KDS_CARD, frame_border=EMERALD_PRI,
        caption="10 km Map • Quiet -5% • Single Voucher",
        caption_color=TEXT_ON_DARK,
    )

    kpis = [
        ("4 / 4 UCs", "Groups (a)–(d)", EMERALD_PRI, 7.92, 4.38),
        ("34 / 34", "Pytest PASS", TEAL, 10.48, 4.38),
        ("7.27 ms", "Quote p95", COBALT, 7.92, 5.66),
        ("44 / 44 pts", "Sprints 1–3", AMBER, 10.48, 5.66),
    ]
    for val, lbl, col, kx, ky in kpis:
        add_card(slide, kx, ky, 2.40, 1.10, fill_color=KDS_CARD, border_color=BORDER_DARK, accent_top=col)
        add_textbox(slide, kx + 0.14, ky + 0.16, 2.12, 0.44, val, font_name=FONT_DISPLAY, size_pt=21.5, bold=True, color=col)
        add_textbox(slide, kx + 0.14, ky + 0.66, 2.12, 0.30, lbl, font_name=FONT_BODY, size_pt=10.0, color=TEXT_ON_DARK)

    set_notes(slide, 1)


# ---------------------------------------------------------------------------
# Slide 02 — System Vision & 4-UC Scope
# ---------------------------------------------------------------------------
def build_slide_02_vision_scope(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 2,
        "01 / SYSTEM VISION",
        "HCMC Cloud-Kitchen Problem & 4-UC Platform",
        "Balancing hub load, 10 km freshness & tourist payments across Groups (a)–(d).",
        accent=EMERALD_PRI,
        right_tag="4 USE CASES",
    )

    add_card(slide, 0.55, 1.38, 6.00, 1.86, fill_color=WHITE, border_color=BORDER, accent_left=ROSE)
    add_textbox(slide, 0.78, 1.50, 5.60, 0.26, "HCMC BUSINESS CHALLENGES", font_name=FONT_BODY, size_pt=9.5, bold=True, color=ROSE)
    add_rich_paragraphs(
        slide, 0.78, 1.84, 5.60, 1.28,
        [
            ("• Uneven Load: ", "Central hubs overload; quiet hubs sit <30%."),
            ("• Freshness Radius: ", "Deliveries >10 km cool down; stacked promos erode margin."),
            ("• Tourist & PII: ", "Tourists need Visa/EN UI; kitchens hide raw PII."),
        ],
        default_size=10.2, space_after_pt=5.5,
    )

    add_card(slide, 6.78, 1.38, 6.00, 1.86, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 7.02, 1.50, 5.60, 0.26, "WHY UC1 IS OUR SPOTLIGHT", font_name=FONT_BODY, size_pt=9.5, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 7.02, 1.84, 5.60, 1.28,
        [
            ("• Richest Domain: ", "7 entities, 4 DAOs, GPS, Quiet -5% & Payment.", EMERALD_LIGHT),
            ("• Cross-UC Core: ", "Reads UC2 load, feeds UC3 KDS & UC4 BI.", WHITE),
            ("• Full Trace: ", "Analysis → Design → Figma → Code → Tests.", SKY),
        ],
        default_size=10.2, default_color=TEXT_ON_DARK, space_after_pt=5.5,
    )

    ucs = [
        ("UC1 ★ SPOTLIGHT", "Place an Order", "Group (a) • Customer", "10 km GPS, Quiet -5%, max-1 voucher, COD/ONLINE + 10m retry.", "T-01..T-05 • 7.27ms", EMERALD_PRI, EMERALD_SOFT, 0.55),
        ("UC2", "Manage Hubs", "Group (c) • Admin", "Hub CRUD, Suspend/Archive guard, capacity thresholds & audit trail.", "T-06..T-10 • Audit", TEAL, TEAL_SOFT, 3.66),
        ("UC3", "Kitchen Orders", "Group (b) • Kitchen", "PII-masked KDS, 5m SLA, atomic Confirm (load++), Reject & Deliver.", "T-11..T-15 • Atomic", COBALT, COBALT_SOFT, 6.77),
        ("UC4", "BI Reports", "Group (d) • Ops Mgr", "Date/Hub KPIs, archived history, VND 0.00 variance, CSV & PDF.", "T-16..T-20 • 161.8ms", AMBER, AMBER_SOFT, 9.88),
    ]

    for tag, title, grp, desc, proof, col, soft, ux in ucs:
        fill_bg = EMERALD_SOFT if "SPOTLIGHT" in tag else WHITE
        add_card(slide, ux, 3.46, 2.90, 3.40, fill_color=fill_bg, border_color=col if "SPOTLIGHT" in tag else BORDER, accent_top=col)
        add_pill(slide, ux + 0.14, 3.62, 1.62, 0.28, tag, fill_color=col, text_color=WHITE, size_pt=8.8)
        add_textbox(slide, ux + 0.14, 3.98, 2.62, 0.36, title, font_name=FONT_DISPLAY, size_pt=14.5, bold=True, color=TEXT_DARK)
        add_textbox(slide, ux + 0.14, 4.36, 2.62, 0.28, grp, font_name=FONT_BODY, size_pt=9.5, bold=True, color=col)
        add_rect(slide, ux + 0.14, 4.70, 2.62, 0.012, fill_color=BORDER)
        add_textbox(slide, ux + 0.14, 4.84, 2.62, 1.38, desc, font_name=FONT_BODY, size_pt=10.2, color=TEXT_BODY, line_spacing=1.24)
        add_pill(slide, ux + 0.14, 6.36, 2.62, 0.32, proof, fill_color=WHITE if "SPOTLIGHT" in tag else soft, text_color=col, border_color=col, size_pt=8.8)

    set_notes(slide, 2)


# ---------------------------------------------------------------------------
# Slide 03 — Model 1: Analysis — UC1 Spec & Domain Class Model (Fig 2.2)
# ---------------------------------------------------------------------------
def build_slide_03_m1_spec_domain(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 3,
        "02 / MODEL 1 — ANALYSIS",
        "UC1 Specification & Domain Class Model (Fig 2.2)",
        "Actors, pre/post-conditions, pricing formula & domain entities.",
        accent=EMERALD_PRI,
        right_tag="MODEL 1 · ANALYSIS",
    )

    add_card(slide, 0.55, 1.36, 5.68, 4.38, fill_color=WHITE, border_color=BORDER, accent_top=EMERALD_PRI)
    add_textbox(slide, 0.74, 1.50, 5.32, 0.30, "UC1: Place an Order", font_name=FONT_DISPLAY, size_pt=13.5, bold=True, color=TEXT_DARK)

    add_rich_paragraphs(
        slide, 0.74, 1.90, 5.32, 3.72,
        [
            ("Actors: ", "Customer (Local | Tourist); Payment Gateway; 10-min Timer.", EMERALD_DARK),
            ("Pre: ", "Authenticated profile; active Hub; available menu items.", TEXT_DARK),
            ("P1 (COD): ", "Locked address → PendingKitchen + COD tx.", TEAL),
            ("P2 (ONLINE): ", "PendingPayment first → PendingKitchen on ACK.", TEAL),
            ("P3 (Declined): ", "10-min retry hold (hidden from KDS) → Cancelled.", AMBER),
            ("P4 (Blocked): ", ">10 km or Busy → 0 saved + quiet hubs.", ROSE),
            ("Exceptions: ", "Invalid or duplicate voucher keeps total unchanged.", TEXT_DARK),
        ],
        default_size=10.0, space_after_pt=6.0, line_spacing=1.20,
    )

    add_card(slide, 0.55, 5.84, 5.68, 1.06, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 0.76, 5.93, 5.32, 0.24, "PRICING FORMULA", font_name=FONT_BODY, size_pt=9.0, bold=True, color=EMERALD_LIGHT)
    add_textbox(
        slide, 0.76, 6.20, 5.32, 0.62,
        text="Fee = 15,000 (<=3 km) + ceil(km - 3) * 5,000 VND\nQuiet = 5% Subtotal (load <= 30%) | Max 1 Voucher",
        font_name=FONT_MONO, size_pt=8.8, color=WHITE, line_spacing=1.24,
    )

    add_image_fit(
        slide,
        "docs/part2_extracts/fig2_2_domain_model.png",
        6.42, 1.36, 6.36, 5.54,
        pad=0.06, frame_fill=WHITE, frame_border=BORDER, accent_top=NAVY,
        caption="Figure 2.2 — Domain Model Class Diagram",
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
        "03 / MODEL 1 — ANALYSIS",
        "UC1 Activity Diagram (Fig 2.3) & SSD (Fig 2.4)",
        "Behavioral workflow and 3 system operations for UC1.",
        accent=EMERALD_PRI,
        right_tag="MODEL 1 · ANALYSIS",
    )

    add_image_fit(
        slide,
        "docs/part2_extracts/fig2_3_uc1_activity.png",
        0.55, 1.36, 6.00, 5.54,
        pad=0.08, frame_fill=WHITE, frame_border=BORDER, accent_top=EMERALD_PRI,
        caption="Figure 2.3 — UC1 Activity Diagram",
        caption_color=NAVY,
    )

    add_image_fit(
        slide,
        "docs/part2_extracts/fig2_4_uc1_ssd.png",
        6.78, 1.36, 6.00, 4.38,
        pad=0.08, frame_fill=WHITE, frame_border=BORDER, accent_top=TEAL,
        caption="Figure 2.4 — UC1 System Sequence Diagram (SSD)",
        caption_color=NAVY,
    )

    add_card(slide, 6.78, 5.86, 6.00, 1.04, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 6.98, 5.93, 5.65, 0.24, "3 SYSTEM OPERATIONS", font_name=FONT_BODY, size_pt=9.0, bold=True, color=EMERALD_LIGHT)
    add_textbox(
        slide, 6.98, 6.18, 5.68, 0.66,
        text=(
            "1) requestQuotation(hubId, items, addr) [Quiet -5%]\n"
            "2) applyVoucher(code)                  [max 1]\n"
            "3) submitOrder(method, channel)        [COD | ONLINE]"
        ),
        font_name=FONT_MONO, size_pt=8.6, color=TEXT_ON_DARK, line_spacing=1.20,
    )

    set_notes(slide, 4)


# ---------------------------------------------------------------------------
# Slide 05 — Model 1: Analysis — Order State Machine & Traceability
# ---------------------------------------------------------------------------
def build_slide_05_m1_statemachine(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 5,
        "04 / MODEL 1 — ANALYSIS",
        "Order State Machine (Fig 2.5) & Post-Condition Mapping",
        "1-to-1 mapping from UC1 post-conditions to the 11-state lifecycle.",
        accent=EMERALD_PRI,
        right_tag="POST-COND → STATES",
    )

    add_image_fit(
        slide,
        "docs/part2_extracts/fig2_5_order_state_machine.png",
        0.55, 1.36, 4.92, 5.54,
        pad=0.07, frame_fill=WHITE, frame_border=BORDER, accent_top=EMERALD_PRI,
        caption="Figure 2.5 — Order State Machine",
        caption_color=NAVY,
    )

    add_card(slide, 5.68, 1.36, 7.10, 4.30, fill_color=WHITE, border_color=BORDER, accent_top=TEAL)
    add_textbox(slide, 5.88, 1.50, 6.72, 0.28, "Post-Condition → Transition Traceability", font_name=FONT_DISPLAY, size_pt=13.0, bold=True, color=TEXT_DARK)

    tbl_shape = slide.shapes.add_table(7, 4, Inches(5.84), Inches(1.88), Inches(6.78), Inches(3.64))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.42)
    tbl.columns[1].width = Inches(1.94)
    tbl.columns[2].width = Inches(2.04)
    tbl.columns[3].width = Inches(1.38)

    for c, h in enumerate(["Outcome", "Trigger", "Transition", "Test"]):
        style_table_cell(tbl.cell(0, c), h, NAVY, WHITE, size_pt=9.0, bold=True)

    rows = [
        ("Quote", "requestQuotation [<=10km]", "[*] → Quoted", "T-01, T-02"),
        ("Voucher", "applyVoucher [<=1]", "Quoted → Quoted", "T-04"),
        ("P1: COD", "submitOrder(COD)", "Quoted → PendingKitchen", "T-01"),
        ("P2: ONLINE", "submitOrder(ONLINE)", "PendingPay → Kitchen", "T-02"),
        ("P3: Retry", "retry | timeout >10m", "PendingPay → Cancel", "T-05"),
        ("Fulfilment", "confirm → deliver", "Kitchen → Archived", "T-12, E2E"),
    ]
    for idx, r in enumerate(rows, start=1):
        bg = WHITE if idx % 2 == 1 else ROW_ALT
        style_table_cell(tbl.cell(idx, 0), r[0], bg, TEXT_DARK, size_pt=9.0, bold=True)
        style_table_cell(tbl.cell(idx, 1), r[1], bg, TEXT_BODY, size_pt=8.4, font_name=FONT_MONO)
        style_table_cell(tbl.cell(idx, 2), r[2], bg, EMERALD_DARK, size_pt=9.0, bold=True)
        style_table_cell(tbl.cell(idx, 3), r[3], bg, COBALT, size_pt=8.8, bold=True, align=PP_ALIGN.CENTER)

    add_card(slide, 5.68, 5.82, 7.10, 1.08, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 5.90, 5.92, 6.72, 0.24, "CONSISTENCY GUARANTEE", font_name=FONT_BODY, size_pt=9.0, bold=True, color=EMERALD_LIGHT)
    add_textbox(
        slide, 5.90, 6.20, 6.72, 0.62,
        text="All 11 states match SQL CHECK verbatim; PendingPayment isolates unpaid orders from UC3.",
        font_name=FONT_BODY, size_pt=10.2, color=TEXT_ON_DARK, line_spacing=1.22,
    )

    set_notes(slide, 5)


# ---------------------------------------------------------------------------
# Slide 06 — Model 2: Design — 3-Layer Final DCD (Fig 3.2) & Package Architecture
# ---------------------------------------------------------------------------
def build_slide_06_m2_dcd_packages(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 6,
        "05 / MODEL 2 — DESIGN",
        "Three-Layer Final DCD (Fig 3.2) & Packages",
        "Strict top-down separation across View, Controller, Domain & Data Access.",
        accent=TEAL,
        right_tag="MODEL 2 · DESIGN",
    )

    add_image_fit(
        slide,
        "docs/part2_extracts/fig3_2_uc1_3layer_dcd.png",
        0.55, 1.36, 5.45, 5.54,
        pad=0.07, frame_fill=WHITE, frame_border=BORDER, accent_top=TEAL,
        caption="Figure 3.2 — UC1 Final DCD",
        caption_color=NAVY,
    )

    add_image_fit(
        slide,
        "models/02_PackageDiagram.png",
        6.22, 1.36, 6.56, 3.28,
        pad=0.07, frame_fill=WHITE, frame_border=BORDER, accent_top=EMERALD_PRI,
        caption="Four-Layer Package Architecture",
        caption_color=NAVY,
    )

    add_card(slide, 6.22, 4.78, 6.56, 2.12, fill_color=NAVY, border_color=NAVY, accent_left=TEAL)
    add_textbox(slide, 6.44, 4.90, 6.18, 0.24, "LAYER CONTRACTS", font_name=FONT_BODY, size_pt=9.2, bold=True, color=TEAL_SOFT)
    add_rich_paragraphs(
        slide, 6.44, 5.20, 6.18, 1.62,
        [
            ("1. View / API: ", "Renders DTOs; zero math or SQL.", EMERALD_LIGHT),
            ("2. Controller: ", "Coordinates quotes, vouchers, payment & transactions.", SKY),
            ("3. Domain: ", "Haversine, Decimal pricing & 11-state rules.", WHITE),
            ("4. Data Access: ", "Parameterized SQLite DAOs with FK & CHECK.", AMBER_SOFT),
        ],
        default_size=10.0, default_color=TEXT_ON_DARK, space_after_pt=5.0, line_spacing=1.18,
    )

    set_notes(slide, 6)


# ---------------------------------------------------------------------------
# Slide 07 — Model 2: Design — OOD Sequence (Fig 3.1), CRC & Core Decisions
# ---------------------------------------------------------------------------
def build_slide_07_m2_ood_crc(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 7,
        "06 / MODEL 2 — DESIGN",
        "UC1 OOD Sequence (Fig 3.1), CRC & Core Decisions",
        "Collaborating layer objects and key architectural decisions.",
        accent=TEAL,
        right_tag="MODEL 2 · DESIGN",
    )

    add_image_fit(
        slide,
        "docs/part2_extracts/fig3_1_uc1_ood_sequence.png",
        0.55, 1.36, 4.30, 5.54,
        pad=0.06, frame_fill=WHITE, frame_border=BORDER, accent_top=TEAL,
        caption="Figure 3.1 — OOD Multilayer Sequence",
        caption_color=NAVY,
    )

    add_card(slide, 5.05, 1.36, 7.73, 2.86, fill_color=WHITE, border_color=BORDER, accent_top=NAVY)
    add_textbox(slide, 5.24, 1.48, 7.35, 0.28, "UC1 CRC Responsibilities", font_name=FONT_DISPLAY, size_pt=12.5, bold=True, color=TEXT_DARK)

    tbl_shape = slide.shapes.add_table(6, 3, Inches(5.22), Inches(1.82), Inches(7.38), Inches(2.26))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.85)
    tbl.columns[1].width = Inches(3.85)
    tbl.columns[2].width = Inches(1.68)

    for c, h in enumerate(["Class", "Responsibility", "Collaborators"]):
        style_table_cell(tbl.cell(0, c), h, NAVY, WHITE, size_pt=8.8, bold=True)

    crc_rows = [
        ("OrderPlacementForm", "Collect cart & payment; render receipt", "OrderController"),
        ("OrderController", "Orchestrate quote, voucher & payment", "Order, DAOs, GW"),
        ("Order & OrderLine", "Decimal pricing, lock address & states", "Hub, Voucher"),
        ("Hub & KitchenCap.", "Haversine <=10 km & Quiet <=30%", "OrderController"),
        ("Order/Hub/PayDAO", "SQL CRUD for orders, hubs & payments", "DatabaseManager"),
    ]
    for i, r in enumerate(crc_rows, start=1):
        bg = WHITE if i % 2 == 1 else ROW_ALT
        style_table_cell(tbl.cell(i, 0), r[0], bg, TEAL, size_pt=8.5, bold=True, font_name=FONT_MONO)
        style_table_cell(tbl.cell(i, 1), r[1], bg, TEXT_BODY, size_pt=8.8)
        style_table_cell(tbl.cell(i, 2), r[2], bg, TEXT_DARK, size_pt=8.6, bold=True)

    add_card(slide, 5.05, 4.36, 7.73, 2.54, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 5.26, 4.48, 7.35, 0.24, "CORE DESIGN DECISIONS", font_name=FONT_BODY, size_pt=9.2, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 5.26, 4.82, 7.35, 1.96,
        [
            ("• Two-Phase Payment Persistence: ", "Persist PendingPayment before gateway auth for safe 10-min retry.", EMERALD_LIGHT),
            ("• Local vs. Tourist Channels: ", "VNPay/MoMo (Local) vs. VISA/MC + Cash (Tourist) with VI/EN menus.", SKY),
            ("• Haversine GPS Distance: ", "Exact HCMC lat/lng distance enforces the 10 km freshness radius.", AMBER_SOFT),
        ],
        default_size=10.0, default_color=TEXT_ON_DARK, space_after_pt=7.0, line_spacing=1.20,
    )

    set_notes(slide, 7)


# ---------------------------------------------------------------------------
# Slide 08 — UI/UX Design: 4-Stage Figma Process & Live Web App
# ---------------------------------------------------------------------------
def build_slide_08_ui_figma(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 8,
        "07 / UI & UX DESIGN",
        "4-Stage Figma Process & Live Web App",
        "Seamless progression from sketch to interactive prototype and live app.",
        accent=COBALT,
        right_tag="UI & FIGMA",
    )

    stages = [
        ("1 • LO-FI SKETCH", "docs/ui_figma/screenshots/01_UC1_LoFi_Sketch.png", "Information Architecture", TEXT_MUTED, 0.55),
        ("2 • MID-FI WIREFRAME", "docs/ui_figma/screenshots/02_UC1_MidFi_Wireframe.png", "SSD Badges ①–④", TEAL, 4.70),
        ("3 • HIGH-FI PROTOTYPE", "docs/ui_figma/screenshots/03_UC1A_HighFi_Consumer.png", "Interactive Figma Flows", COBALT, 8.85),
    ]
    for label, img_rel, cap, col, sx in stages:
        add_pill(slide, sx, 1.36, 2.50, 0.27, label, fill_color=col, text_color=WHITE, size_pt=8.6)
        add_image_fit(
            slide, img_rel, sx, 1.69, 3.93, 2.49,
            pad=0.06, frame_fill=WHITE, frame_border=BORDER, accent_top=col,
            caption=cap, caption_color=TEXT_DARK,
        )

    add_pill(slide, 0.55, 4.30, 3.10, 0.27, "4 • LIVE WEB APPLICATION", fill_color=EMERALD_PRI, text_color=WHITE, size_pt=8.6)
    add_image_fit(
        slide,
        "docs/demo_screenshots/01_live_uc1_consumer_order.png",
        0.55, 4.63, 4.55, 2.27,
        pad=0.05, frame_fill=WHITE, frame_border=EMERALD_PRI,
        caption="Responsive Storefront & Staff Portal",
        caption_color=EMERALD_DARK,
    )

    add_card(slide, 5.32, 4.30, 7.46, 2.60, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 5.54, 4.44, 7.05, 0.26, "DESIGN-TO-CODE HIGHLIGHTS", font_name=FONT_BODY, size_pt=9.2, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 5.54, 4.80, 7.05, 1.98,
        [
            ("• 3-Page Figma Kit: ", "Tokens, SSD wireframes & desktop/mobile (390×844) flows.", WHITE),
            ("• Consumer Storefront: ", "Dish cards, 10 km Leaflet map, Quiet -5% & sticky bag.", EMERALD_LIGHT),
            ("• Staff Portal: ", "UC2 Hub Ops, UC3 Dark KDS & UC4 BI behind 1-click sign-in.", SKY),
        ],
        default_size=10.2, default_color=TEXT_ON_DARK, space_after_pt=8.0, line_spacing=1.22,
    )

    set_notes(slide, 8)


# ---------------------------------------------------------------------------
# Slide 09 — User Interface: Explicit SSD-to-UI Transfer
# ---------------------------------------------------------------------------
def build_slide_09_ssd_to_ui(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 9,
        "08 / SSD-TO-UI TRANSFER",
        "Explicit SSD-to-UI Transfer: Fig 2.4 → Storefront",
        "1-to-1 binding from UC1 SSD operations to live UI controls & APIs.",
        accent=COBALT,
        right_tag="SSD → UI",
    )

    add_card(slide, 0.55, 1.36, 6.45, 5.54, fill_color=WHITE, border_color=BORDER, accent_top=COBALT)
    add_textbox(slide, 0.74, 1.48, 6.08, 0.28, "SSD Operation → Live UI Widget", font_name=FONT_DISPLAY, size_pt=12.5, bold=True, color=TEXT_DARK)

    tbl_shape = slide.shapes.add_table(6, 4, Inches(0.70), Inches(1.84), Inches(6.16), Inches(4.90))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(0.40)
    tbl.columns[1].width = Inches(1.66)
    tbl.columns[2].width = Inches(2.14)
    tbl.columns[3].width = Inches(1.96)

    for c, h in enumerate(["#", "SSD Operation", "UI Widget", "API Endpoint"]):
        style_table_cell(tbl.cell(0, c), h, NAVY, WHITE, size_pt=8.8, bold=True)

    rows = [
        ("①", "requestQuotation()", "Location Pill & Map Modal", "POST /api/uc1/quotations"),
        ("②", "applyVoucher()", "Promo Code Box & Inline Error Alert", "POST .../voucher"),
        ("③", "submitOrder()", "Review Total & Place Order → Order Receipt Modal", "POST .../submit"),
        ("④", "retryOnlinePayment()", "Pending Payment Pill & 10-Min Timer", "POST .../retry-payment"),
        ("⑤", "Ineligible Guard", "Busy-Hub Alternative Selector", "eligible=False → Quiet Hub"),
    ]
    for idx, r in enumerate(rows, start=1):
        bg = WHITE if idx % 2 == 1 else ROW_ALT
        style_table_cell(tbl.cell(idx, 0), r[0], bg, EMERALD_PRI, size_pt=10.5, bold=True, align=PP_ALIGN.CENTER)
        style_table_cell(tbl.cell(idx, 1), r[1], bg, TEXT_DARK, size_pt=8.4, bold=True, font_name=FONT_MONO)
        style_table_cell(tbl.cell(idx, 2), r[2], bg, TEXT_BODY, size_pt=9.0)
        style_table_cell(tbl.cell(idx, 3), r[3], bg, COBALT, size_pt=8.2, font_name=FONT_MONO)

    # Preserved exact image frame & pixel-aligned ①–⑤ badge coordinates
    add_image_fit(
        slide,
        "docs/demo_screenshots/01_live_uc1_consumer_order.png",
        7.20, 1.36, 5.58, 3.88,
        pad=0.06, frame_fill=WHITE, frame_border=EMERALD_PRI, accent_top=EMERALD_PRI,
        caption="Live Storefront (http://127.0.0.1:8000)",
        caption_color=EMERALD_DARK,
    )

    badge_coords = [
        ("①", 9.44, 1.48, EMERALD_PRI),
        ("②", 10.70, 4.66, TEAL),
        ("③", 10.70, 3.68, COBALT),
        ("④", 11.50, 1.68, AMBER),
    ]
    for sym, bx, by, bcol in badge_coords:
        add_pill(slide, bx, by, 0.26, 0.26, sym, fill_color=bcol, text_color=WHITE, border_color=WHITE, size_pt=9.0)

    add_pill(
        slide, 10.62, 2.38, 2.04, 0.22,
        text="⑤ Busy / >10 km selector",
        fill_color=ROSE, text_color=WHITE, border_color=WHITE, size_pt=7.6,
    )

    add_card(slide, 7.20, 5.38, 5.58, 1.52, fill_color=NAVY, border_color=NAVY, accent_left=COBALT)
    add_textbox(slide, 7.42, 5.48, 5.18, 0.24, "BADGE KEY", font_name=FONT_BODY, size_pt=9.0, bold=True, color=SKY)
    add_rich_paragraphs(
        slide, 7.42, 5.78, 5.18, 1.04,
        [
            ("①–③ Checkout: ", "Quote, inline promo alert & Order Receipt Modal.", EMERALD_LIGHT),
            ("④–⑤ Recovery: ", "10-min retry timer & Busy-Hub selector.", AMBER_SOFT),
        ],
        default_size=9.8, default_color=TEXT_ON_DARK, space_after_pt=6.0, line_spacing=1.20,
    )

    set_notes(slide, 9)


# ---------------------------------------------------------------------------
# Slide 10 — Test Cases (4 Marks): Post-Condition Derived UC1 Tests & 34/34 Suite
# ---------------------------------------------------------------------------
def build_slide_10_test_cases(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 10,
        "09 / TEST CASES",
        "Post-Condition UC1 Tests (T-01..T-05) & 34/34 Suite",
        "Automated input, expected post-condition & verified pytest pass results.",
        accent=EMERALD_PRI,
        right_tag="34/34 PYTEST PASS",
    )

    add_card(slide, 0.55, 1.36, 12.23, 4.18, fill_color=WHITE, border_color=BORDER, accent_top=EMERALD_PRI)
    add_textbox(slide, 0.76, 1.48, 11.80, 0.28, "UC1 Post-Condition Matrix (pytest)", font_name=FONT_DISPLAY, size_pt=12.5, bold=True, color=TEXT_DARK)

    tbl_shape = slide.shapes.add_table(6, 5, Inches(0.74), Inches(1.84), Inches(11.85), Inches(3.54))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(0.74)
    tbl.columns[1].width = Inches(2.75)
    tbl.columns[2].width = Inches(3.60)
    tbl.columns[3].width = Inches(3.86)
    tbl.columns[4].width = Inches(0.90)

    for c, h in enumerate(["ID", "Input", "Expected Post-Condition", "Actual Result", "Status"]):
        style_table_cell(tbl.cell(0, c), h, NAVY, WHITE, size_pt=9.0, bold=True, align=PP_ALIGN.CENTER if c in (0, 4) else PP_ALIGN.LEFT)

    t_rows = [
        ("T-01", "Local COD @ Quiet Hub 1", "Quiet -5% (7,500), locked, PendingKitchen", "7,500 off; locked; COD tx saved", "PASS"),
        ("T-02", "Tourist ONLINE VISA", "PendingKitchen, Confirmed, gateway_ref", "Confirmed + GW-VISA-* ref", "PASS"),
        ("T-03", "Cu Chi (>10 km) & Busy Hub 3", "eligible=False, Hub 1, 0 saved", "Blocked; Hub 1 suggested; 0 saved", "PASS"),
        ("T-04", "Invalid + SAIGON10 + 2nd", "Bad/2nd rejected; SAIGON10 -10,000", "4 rejected; exact 10,000 off", "PASS"),
        ("T-05", "ONLINE Declined → Retry/Exp", "PendingPay 10m; Retry→Kitchen / Cancel", "Hidden UC3; Retry/Cancel OK", "PASS"),
    ]
    for i, r in enumerate(t_rows, start=1):
        bg = WHITE if i % 2 == 1 else ROW_ALT
        style_table_cell(tbl.cell(i, 0), r[0], bg, EMERALD_DARK, size_pt=9.0, bold=True, font_name=FONT_MONO, align=PP_ALIGN.CENTER)
        style_table_cell(tbl.cell(i, 1), r[1], bg, TEXT_DARK, size_pt=9.0)
        style_table_cell(tbl.cell(i, 2), r[2], bg, TEXT_BODY, size_pt=9.0)
        style_table_cell(tbl.cell(i, 3), r[3], bg, TEXT_DARK, size_pt=9.0)
        style_table_cell(tbl.cell(i, 4), r[4], EMERALD_SOFT, EMERALD_DARK, size_pt=9.0, bold=True, align=PP_ALIGN.CENTER)

    cards = [
        ("20 / 20", "Post-Condition", "T-01..T-20", EMERALD_PRI, 0.55),
        ("1 / 1", "Cross-UC E2E", "0.103s Full Flow", COBALT, 3.04),
        ("2 / 2", "Core Foundation", "Schema & Math", INDIGO, 5.53),
        ("5 / 5", "NFR Benchmarks", "Speed, Atomic, PII", AMBER, 8.02),
        ("6 / 6", "Edge & Validation", "Boundary Guards", TEAL, 10.51),
    ]
    for val, lbl, sub, col, cx in cards:
        add_card(slide, cx, 5.70, 2.27, 1.18, fill_color=NAVY, border_color=col, accent_top=col)
        add_textbox(slide, cx + 0.12, 5.78, 2.02, 0.36, val, font_name=FONT_DISPLAY, size_pt=17.0, bold=True, color=col)
        add_textbox(slide, cx + 0.12, 6.18, 2.02, 0.24, lbl, font_name=FONT_BODY, size_pt=9.6, bold=True, color=WHITE)
        add_textbox(slide, cx + 0.12, 6.46, 2.02, 0.32, sub, font_name=FONT_BODY, size_pt=8.8, color=TEXT_ON_DARK)

    set_notes(slide, 10)


# ---------------------------------------------------------------------------
# Slide 11 — Model 3: Programming — O/R Mapping, 11-Table ERD & SQL DDL
# ---------------------------------------------------------------------------
SQL_SLIDE_11_DDL = (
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
    "  payment_method    VARCHAR(20) CHECK (payment_method IN ('COD','ONLINE')),\n"
    "  payment_status    VARCHAR(25) DEFAULT 'Pending'\n"
    "                    CHECK (payment_status IN (\n"
    "                      'Pending','Confirmed','Failed','RefundPending')),\n"
    "  order_status      VARCHAR(25) NOT NULL CHECK (order_status IN (\n"
    "                      'Quoted','PendingPayment','PendingKitchen','Preparing',\n"
    "                      'ReadyForPickup','Dispatched','Delivered','Rejected',\n"
    "                      'Cancelled','DeliveryFailed','Archived')),\n"
    "  created_at        TEXT NOT NULL\n"
    ");\n\n"
    "CREATE TABLE payment_transactions (\n"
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


def build_slide_11_m3_erd_sql(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 11,
        "10 / MODEL 3 — DATABASE",
        "O/R Mapping, 11-Table ERD & Core SQL DDL",
        "SQLite WAL + Foreign Keys ON enforcing domain invariants in SQL.",
        accent=AMBER,
        right_tag="MODEL 3 · DATABASE",
    )

    add_image_fit(
        slide,
        "models/03_DatabaseERD.png",
        0.55, 1.36, 6.28, 4.18,
        pad=0.07, frame_fill=WHITE, frame_border=BORDER, accent_top=AMBER,
        caption="11-Table Relational Database ERD",
        caption_color=NAVY,
    )

    add_card(slide, 0.55, 5.66, 6.28, 1.24, fill_color=WHITE, border_color=BORDER, accent_left=EMERALD_PRI)
    add_textbox(slide, 0.76, 5.74, 5.95, 0.24, "O/R MAPPING HIGHLIGHTS", font_name=FONT_BODY, size_pt=9.2, bold=True, color=EMERALD_DARK)
    add_rich_paragraphs(
        slide, 0.76, 6.02, 5.95, 0.82,
        [
            ("• Keys: ", "1:1 hubs↔capacity; 1:N orders→lines & payments."),
            ("• Currency: ", "NUMERIC(12,2) paired with Python Decimal."),
            ("• Indexes: ", "5 composite indexes for 50k-order BI speed."),
        ],
        default_size=9.5, space_after_pt=3.0, line_spacing=1.15,
    )

    add_card(slide, 7.02, 1.36, 5.76, 5.54, fill_color=OBSIDIAN, border_color=BORDER_DARK, accent_top=EMERALD_PRI)
    add_textbox(slide, 7.22, 1.48, 5.38, 0.24, "sql/02_create_tables.sql — Valid DDL & Index", font_name=FONT_MONO, size_pt=8.8, bold=True, color=EMERALD_LIGHT)
    add_textbox(
        slide, 7.20, 1.78, 5.44, 5.02,
        text=SQL_SLIDE_11_DDL, font_name=FONT_MONO, size_pt=8.0, color=TEXT_ON_DARK, line_spacing=1.12,
    )

    set_notes(slide, 11)


# ---------------------------------------------------------------------------
# Slide 12 — Model 3: Programming — Modified Sequence & Derived Python Code
# ---------------------------------------------------------------------------
def build_slide_12_m3_code(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 12,
        "11 / MODEL 3 — CODE",
        "Modified Sequence (UML 2.5.1) & Derived Python",
        "Direct 1-to-1 derivation from DAO sequence calls to Python.",
        accent=AMBER,
        right_tag="DESIGN → CODE",
    )

    add_image_fit(
        slide,
        "UC1_PlaceOrder/UC1_ModifiedSequence.png",
        0.55, 1.36, 3.20, 5.54,
        pad=0.06, frame_fill=WHITE, frame_border=BORDER, accent_top=AMBER,
        caption="UC1 Modified Sequence",
        caption_color=NAVY,
    )

    code_blocks = [
        (
            "1. DOMAIN — Order.calculate_quotation()",
            EMERALD_PRI,
            1.36, 1.82,
            (
                "def calculate_quotation(self, dist_km: float, is_quiet: bool, rate: float):\n"
                "    self.subtotal_amount = to_money(sum(l.calculate_line_total() for l in self.order_lines))\n"
                "    extra_km = 0 if dist_km <= 3.0 else math.ceil(dist_km - 3.0)  # 15k + 5k/extra km\n"
                "    self.delivery_fee = to_money(Decimal('15000') + Decimal(extra_km) * Decimal('5000'))\n"
                "    self.quiet_discount = to_money(self.subtotal_amount * Decimal(str(rate))) if is_quiet else Decimal('0.00')\n"
                "    self.final_total = to_money(max(Decimal('0.00'), self.subtotal_amount + self.delivery_fee - self.quiet_discount - self.voucher_discount))"
            ),
        ),
        (
            "2. CONTROLLER — OrderController.submit_order()",
            SKY,
            3.30, 2.00,
            (
                "order.lock_delivery_address()\n"
                "order.change_status(OrderStatusEnum.PENDING_PAYMENT)  # Phase 1: persist before gateway\n"
                "with self.db.transaction() as conn:\n"
                "    self.order_dao.update_order_submission(order, conn=conn)\n"
                "    self.payment_dao.insert_transaction(tx, conn=conn)\n"
                "# Phase 2: gateway authorization result -> confirm_online_payment()\n"
                "order.confirm_online_payment(approved)\n"
                "with self.db.transaction() as conn:\n"
                "    self.order_dao.update_order_status(order.order_id, order.order_status.value, order.payment_status.value, conn=conn)"
            ),
        ),
        (
            "3. DATA ACCESS — DatabaseManager.transaction()",
            AMBER,
            5.42, 1.48,
            (
                "@contextmanager\n"
                "def transaction(self) -> Iterator[sqlite3.Connection]:\n"
                "    conn = self.get_connection()  # WAL + foreign_keys=ON\n"
                "    try:   conn.execute('BEGIN IMMEDIATE;'); yield conn; conn.execute('COMMIT;')\n"
                "    except Exception:\n"
                "        if conn.in_transaction: conn.execute('ROLLBACK;'); raise"
            ),
        ),
    ]

    for hdr, col, cy, ch, code_txt in code_blocks:
        add_card(slide, 3.95, cy, 8.83, ch, fill_color=OBSIDIAN, border_color=BORDER_DARK, accent_left=col)
        add_textbox(slide, 4.14, cy + 0.08, 8.48, 0.24, hdr, font_name=FONT_MONO, size_pt=8.8, bold=True, color=col)
        add_textbox(slide, 4.14, cy + 0.34, 8.48, ch - 0.38, code_txt, font_name=FONT_MONO, size_pt=8.2, color=TEXT_ON_DARK, line_spacing=1.13)

    set_notes(slide, 12)


# ---------------------------------------------------------------------------
# Slide 13 — Live System Demo Walkthrough (1 min 30 sec)
# ---------------------------------------------------------------------------
def build_slide_13_live_demo(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 13,
        "12 / LIVE DEMO",
        "Live Cross-UC Walkthrough: UC1 → UC3 → UC2 → UC4",
        "FastAPI + SQLite live execution at http://127.0.0.1:8000 (1m 15s).",
        accent=EMERALD_PRI,
        right_tag="LIVE DEMO • 1m 15s",
    )

    shots = [
        ("UC3 • DARK KDS", "docs/demo_screenshots/03_live_uc3_dark_kds.png", "Kitchen Staff — Hub Q1", COBALT, 0.55),
        ("UC2 • HUB OPS", "docs/demo_screenshots/02_live_uc2_admin_hubs.png", "Administrator Load Meters", TEAL, 4.70),
        ("UC4 • EXECUTIVE BI", "docs/demo_screenshots/04_live_uc4_executive_bi.png", "Operations Manager BI", AMBER, 8.85),
    ]
    for pill_txt, rel, cap, col, sx in shots:
        add_pill(slide, sx, 1.36, 2.30, 0.26, pill_txt, fill_color=col, text_color=WHITE, size_pt=8.6)
        add_image_fit(
            slide, rel, sx, 1.68, 3.93, 2.54,
            pad=0.05, frame_fill=WHITE, frame_border=BORDER, accent_top=col,
            caption=cap, caption_color=TEXT_DARK,
        )

    add_card(slide, 0.55, 4.36, 12.23, 2.54, fill_color=NAVY, border_color=EMERALD_PRI, accent_top=EMERALD_PRI)
    add_pill(slide, 0.76, 4.49, 4.10, 0.27, "LIVE APP — http://127.0.0.1:8000", fill_color=EMERALD_PRI, text_color=WHITE, size_pt=8.8)

    steps = [
        (
            "1 • UC1 STOREFRONT",
            "Special Rare & Brisket Beef Pho (75,000 VND) → Location Pill → Review Total & Checkout → SAIGON10 → Local Resident + Online Payment (VNPay) [Tourist: VISA/MC] → Place Order.",
            EMERALD_PRI, 0.76,
        ),
        (
            "2 • UC3 DARK KDS",
            "Footer Partner & Staff Portal → Kitchen Staff — Hub Q1 → masked PII → ✓ Confirm Order → ✓ Mark Delivered.",
            COBALT, 3.78,
        ),
        (
            "3 • UC2 HUB OPS",
            "Switch Role → Administrator → 20-segment load meters, archive guard & immutable audit trail.",
            TEAL, 6.80,
        ),
        (
            "4 • UC4 EXECUTIVE BI",
            "Switch Role → Operations Manager → Generate Report → net sales, VND 0.00 variance & CSV/PDF.",
            AMBER, 9.82,
        ),
    ]
    for st_title, st_body, scol, stx in steps:
        add_card(slide, stx, 4.86, 2.86, 1.92, fill_color=KDS_CARD, border_color=scol, accent_left=scol)
        add_textbox(slide, stx + 0.14, 4.94, 2.62, 0.26, st_title, font_name=FONT_BODY, size_pt=9.4, bold=True, color=scol)
        add_textbox(slide, stx + 0.14, 5.24, 2.62, 1.48, st_body, font_name=FONT_BODY, size_pt=9.2, color=TEXT_ON_DARK, line_spacing=1.18)

    set_notes(slide, 13)


# ---------------------------------------------------------------------------
# Slide 14 — Non-Functional Benchmarks (5/5 Proven)
# ---------------------------------------------------------------------------
def build_slide_14_nfrs(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 14,
        "13 / NFR BENCHMARKS",
        "Empirical NFR Performance & E2E Proof",
        "5/5 NFRs verified via automated pytest benchmarks.",
        accent=EMERALD_PRI,
        right_tag="5/5 NFRs PASS",
    )

    nfr_cards = [
        ("NFR-01", "7.27 ms", "< 1,500 ms", "200 quotes p95", EMERALD_PRI, 0.55),
        ("NFR-02", "161.83 ms", "< 3,000 ms", "50,012 orders", TEAL, 3.04),
        ("NFR-03", "ROLLBACK", "BEGIN IMM.", "Fault rollback OK", COBALT, 5.53),
        ("NFR-04", "0 LEAKS", "PII Shield", "Masked in UC3", INDIGO, 8.02),
        ("NFR-05", "VND 0.00", "Decimal", "4.506B VND exact", AMBER, 10.51),
    ]
    for code, val, tgt, desc, col, nx in nfr_cards:
        add_card(slide, nx, 1.38, 2.27, 2.02, fill_color=WHITE, border_color=BORDER, accent_top=col)
        add_pill(slide, nx + 0.14, 1.52, 0.90, 0.25, code, fill_color=col, text_color=WHITE, size_pt=8.6)
        add_pill(slide, nx + 1.42, 1.52, 0.70, 0.25, "PASS", fill_color=EMERALD_SOFT, text_color=EMERALD_DARK, border_color=EMERALD_PRI, size_pt=8.4)
        add_textbox(slide, nx + 0.14, 1.88, 2.00, 0.44, val, font_name=FONT_DISPLAY, size_pt=21.0, bold=True, color=col)
        add_textbox(slide, nx + 0.14, 2.36, 2.00, 0.26, tgt, font_name=FONT_MONO, size_pt=8.8, bold=True, color=TEXT_DARK)
        add_textbox(slide, nx + 0.14, 2.66, 2.00, 0.56, desc, font_name=FONT_BODY, size_pt=9.8, color=TEXT_BODY)

    add_card(slide, 0.55, 3.58, 7.10, 3.30, fill_color=WHITE, border_color=BORDER, accent_top=NAVY)
    add_textbox(slide, 0.76, 3.70, 6.68, 0.28, "Latency: Measured vs. SLA Ceiling (ms)", font_name=FONT_DISPLAY, size_pt=12.5, bold=True, color=TEXT_DARK)

    cdata = CategoryChartData()
    cdata.categories = ["NFR-01 Quote p95", "NFR-02 50k BI"]
    cdata.add_series("Measured (ms)", (7.27, 161.83))
    cdata.add_series("SLA Ceiling (ms)", (1500.0, 3000.0))

    cframe = slide.shapes.add_chart(
        XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.75), Inches(4.06), Inches(6.70), Inches(2.68), cdata
    )
    chart = cframe.chart
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.legend.font.name = FONT_BODY
    chart.legend.font.size = Pt(9.2)

    plot = chart.plots[0]
    plot.has_data_labels = True
    plot.data_labels.font.name = FONT_MONO
    plot.data_labels.font.size = Pt(8.8)
    plot.data_labels.font.bold = True

    chart.series[0].format.fill.solid()
    chart.series[0].format.fill.fore_color.rgb = EMERALD_PRI
    chart.series[1].format.fill.solid()
    chart.series[1].format.fill.fore_color.rgb = BORDER

    chart.category_axis.tick_labels.font.name = FONT_BODY
    chart.category_axis.tick_labels.font.size = Pt(9.2)
    chart.category_axis.major_tick_mark = XL_TICK_MARK.NONE
    chart.value_axis.maximum_scale = 3400
    chart.value_axis.tick_labels.font.name = FONT_MONO
    chart.value_axis.tick_labels.font.size = Pt(8.4)
    chart.value_axis.major_gridlines.format.line.color.rgb = BORDER

    add_card(slide, 7.88, 3.58, 4.90, 3.30, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 8.10, 3.70, 4.48, 0.24, "CROSS-UC E2E", font_name=FONT_BODY, size_pt=9.2, bold=True, color=EMERALD_LIGHT)
    add_textbox(slide, 8.10, 3.98, 4.48, 0.42, "0.103 s — 4-UC PASS", font_name=FONT_DISPLAY, size_pt=18.5, bold=True, color=WHITE)
    add_rich_paragraphs(
        slide, 8.10, 4.52, 4.48, 2.20,
        [
            ("1. UC2: ", "Created Hub Sala (0/12).", TEAL_SOFT),
            ("2. UC1: ", "Tourist VISA = 132,750 VND.", EMERALD_LIGHT),
            ("3. UC3: ", "Masked PII; load 0→1→0.", SKY),
            ("4. UC4: ", "VND 0.00 delta + CSV/PDF.", AMBER_SOFT),
        ],
        default_size=10.2, default_color=TEXT_ON_DARK, space_after_pt=7.0, line_spacing=1.20,
    )

    set_notes(slide, 14)


# ---------------------------------------------------------------------------
# Slide 15 — Sprint 1–3 Delivery, Solo Ownership & AI Transparency
# ---------------------------------------------------------------------------
def build_slide_15_sprints_integrity(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 15,
        "14 / AGILE DELIVERY",
        "Sprint 1–3 Delivery, Ownership & AI Transparency",
        "Planned Agile velocity (112h → 0h) & transparent AI Usage Log.",
        accent=EMERALD_PRI,
        right_tag="44/44 PTS DONE",
    )

    add_card(slide, 0.55, 1.38, 7.25, 5.50, fill_color=WHITE, border_color=BORDER, accent_top=EMERALD_PRI)
    add_textbox(slide, 0.78, 1.52, 6.80, 0.28, "Effort Burndown (112h → 0h)", font_name=FONT_DISPLAY, size_pt=13.0, bold=True, color=TEXT_DARK)
    add_textbox(slide, 0.78, 1.82, 6.80, 0.22, "S1: 18 pts (40h) • S2: 21 pts (64h) • S3: 5 pts (8h)", font_name=FONT_BODY, size_pt=9.5, color=TEXT_MUTED)

    cdata = CategoryChartData()
    cdata.categories = ["Start", "S1 Mid", "S1 End", "S2 W1", "S2 W2", "S2 End", "S3 Mid", "Final"]
    cdata.add_series("Ideal (hrs)", (112, 96, 72, 54, 34, 8, 4, 0))
    cdata.add_series("Actual (hrs)", (112, 92, 72, 48, 22, 8, 3, 0))

    cframe = slide.shapes.add_chart(
        XL_CHART_TYPE.LINE_MARKERS, Inches(0.76), Inches(2.14), Inches(6.85), Inches(4.50), cdata
    )
    chart = cframe.chart
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.legend.font.name = FONT_BODY
    chart.legend.font.size = Pt(9.2)

    plot = chart.plots[0]
    plot.has_data_labels = True
    plot.data_labels.font.name = FONT_MONO
    plot.data_labels.font.size = Pt(8.6)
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
    chart.category_axis.tick_labels.font.size = Pt(9.0)
    chart.category_axis.major_tick_mark = XL_TICK_MARK.NONE
    chart.value_axis.maximum_scale = 120
    chart.value_axis.minimum_scale = 0
    chart.value_axis.major_unit = 20
    chart.value_axis.tick_labels.font.name = FONT_MONO
    chart.value_axis.tick_labels.font.size = Pt(8.4)
    chart.value_axis.major_gridlines.format.line.color.rgb = BORDER

    stats = [
        ("44 / 44", "Story Points", EMERALD_PRI, 8.02, 1.38),
        ("112h → 0h", "22 Tasks Done", TEAL, 10.48, 1.38),
        ("23", "Git Commits", COBALT, 8.02, 2.52),
        ("14,990", "LOC / 40 Files", AMBER, 10.48, 2.52),
    ]
    for val, lbl, col, sx, sy in stats:
        add_card(slide, sx, sy, 2.30, 1.00, fill_color=WHITE, border_color=BORDER, accent_top=col)
        add_textbox(slide, sx + 0.14, sy + 0.14, 2.02, 0.42, val, font_name=FONT_DISPLAY, size_pt=20.0, bold=True, color=col)
        add_textbox(slide, sx + 0.14, sy + 0.62, 2.02, 0.30, lbl, font_name=FONT_BODY, size_pt=9.5, color=TEXT_BODY)

    add_card(slide, 8.02, 3.68, 4.76, 3.20, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD_PRI)
    add_textbox(slide, 8.24, 3.82, 4.35, 0.24, "OWNERSHIP & INTEGRITY", font_name=FONT_BODY, size_pt=9.2, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 8.24, 4.18, 4.35, 2.58,
        [
            ("• Solo Ownership: ", "16 UML models, 11 tables, FastAPI, web UI & 34 tests.", WHITE),
            ("• Planned Sprints: ", "S1 Analysis/Design → S2 Code/UI/Tests → S3 Docs.", EMERALD_LIGHT),
            ("• AI Transparency: ", "Logged in AI Usage Log; all outputs manually verified.", SKY),
        ],
        default_size=10.0, default_color=TEXT_ON_DARK, space_after_pt=9.0, line_spacing=1.22,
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

    add_textbox(slide, 0.76, 0.56, 6.10, 0.26, "15 / CONCLUSIONS", font_name=FONT_BODY, size_pt=9.5, bold=True, color=EMERALD_LIGHT)
    add_textbox(slide, 0.74, 0.88, 6.10, 0.72, "Thank you.", font_name=FONT_DISPLAY, size_pt=44.0, bold=True, color=WHITE)
    add_textbox(slide, 0.76, 1.66, 6.10, 0.36, "SaigonBite OFDH • Le Trung Hung (522H0032)", font_name=FONT_BODY, size_pt=14.0, color=TEXT_ON_DARK)

    add_card(slide, 0.76, 2.22, 6.12, 2.02, fill_color=NAVY_ELEV, border_color=BORDER_DARK, accent_left=EMERALD_PRI)
    add_textbox(slide, 0.98, 2.34, 5.70, 0.24, "KEY ACHIEVEMENTS", font_name=FONT_BODY, size_pt=9.2, bold=True, color=EMERALD_LIGHT)
    add_rich_paragraphs(
        slide, 0.98, 2.66, 5.70, 1.48,
        [
            ("• 3-Model Traceability: ", "16 UML models, Figma UX & 14,990 LOC.", WHITE),
            ("• Automated Proof: ", "34/34 pytest PASS, 5/5 NFRs & 0.103s E2E.", EMERALD_LIGHT),
            ("• Unified 4-UC App: ", "Storefront + Staff Portal on FastAPI & SQLite.", SKY),
        ],
        default_size=10.2, default_color=TEXT_ON_DARK, space_after_pt=7.0, line_spacing=1.20,
    )

    add_card(slide, 0.76, 4.44, 6.12, 2.38, fill_color=NAVY_ELEV, border_color=BORDER_DARK, accent_left=AMBER)
    add_textbox(slide, 0.98, 4.56, 5.70, 0.24, "LIMITATIONS & NEXT STEPS", font_name=FONT_BODY, size_pt=9.2, bold=True, color=AMBER_SOFT)
    add_rich_paragraphs(
        slide, 0.98, 4.88, 5.70, 1.82,
        [
            ("1. Local Stubs: ", "Simulated gateways & GPS → live webhooks.", WHITE),
            ("2. SQLite WAL: ", "Local DB → PostgreSQL + PostGIS scale.", TEXT_ON_DARK),
            ("3. Role Sign-In: ", "Session-based → OAuth2 / JWT RBAC.", TEXT_ON_DARK),
        ],
        default_size=10.2, default_color=TEXT_ON_DARK, space_after_pt=7.5, line_spacing=1.20,
    )

    add_textbox(slide, 7.66, 0.66, 5.10, 0.26, "SUBMISSION LINKS", font_name=FONT_BODY, size_pt=9.5, bold=True, color=EMERALD_LIGHT)

    links = [
        (
            "GITHUB REPOSITORY & RELEASE",
            "https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1\n"
            "https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1/releases/tag/v2.0",
            EMERALD_PRI,
        ),
        (
            "FIGMA DESIGN KIT & PROTOTYPE",
            "https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH\n"
            "https://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH?page-id=2%3A3&node-id=3-3&starting-point-node-id=3%3A3",
            COBALT,
        ),
        (
            "LIVE WEB APP & SWAGGER",
            "http://127.0.0.1:8000\n"
            "http://127.0.0.1:8000/docs",
            TEAL,
        ),
        (
            "SUBMISSION ARTIFACTS",
            "BRS/SRS PDF • Presentation PPTX\n"
            "Transcript TXT • Model Sources ZIP",
            AMBER,
        ),
    ]
    ly = 1.08
    for hdr, body, col in links:
        add_card(slide, 7.66, ly, 5.12, 1.32, fill_color=KDS_CARD, border_color=BORDER_DARK, accent_left=col)
        add_textbox(slide, 7.88, ly + 0.12, 4.74, 0.24, hdr, font_name=FONT_BODY, size_pt=9.2, bold=True, color=col)
        add_textbox(slide, 7.88, ly + 0.40, 4.74, 0.84, body, font_name=FONT_MONO, size_pt=8.2, color=WHITE, line_spacing=1.24)
        ly += 1.46

    set_notes(slide, 16)


# ---------------------------------------------------------------------------
# Transcript Generator — 100% 1:1 Verbatim Parity with SLIDE_NOTES
# ---------------------------------------------------------------------------
def build_transcript() -> Path:
    lines: list[str] = [
        "=" * 80,
        "SAIGONBITE — ONLINE FOOD DELIVERY HUB PLATFORM (OFDH)",
        "FINAL PROJECT PRESENTATION & VIDEO NARRATION TRANSCRIPT",
        "=" * 80,
        "Course:          Requirements Analysis and Design (RAD) — Semester 01 (2026–2027)",
        "Team:            Team A1 (Lecturer-approved solo arrangement)",
        "Presenter:       Le Trung Hung (Student ID: 522H0032)",
        "Spotlight UC:    UC1: Place an Order (Group a) — Traced Across All 3 Models",
        "Integrated App:  UC1 (Ordering), UC2 (Hubs), UC3 (Kitchen KDS), UC4 (BI Reports)",
        "Slide Deck:      submission/TeamA1_Presentation_for_SaigonBite.pptx (16 Slides)",
        "Target Duration: ~08 minutes 20 seconds (Safely under the 15-minute maximum)",
        "GitHub Release:  https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1/releases/tag/v2.0",
        "Figma Prototype: https://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH?page-id=2%3A3&node-id=3-3&starting-point-node-id=3%3A3",
        "Live Local URL:  http://127.0.0.1:8000 (Swagger API: http://127.0.0.1:8000/docs)",
        "=" * 80,
        "",
        "PRESENTATION SECTION INDEX (16 SLIDES · 3-MODEL UC1 TRACE)",
        "- Model 1 — Analysis:       Slides 3, 4, 5    [00:45 – 02:30]",
        "- Model 2 — Design:         Slides 6, 7       [02:30 – 03:35]",
        "- User Interface & Figma:   Slides 8, 9       [03:35 – 04:40]",
        "- Test Cases:               Slide 10          [04:40 – 05:15]",
        "- Model 3 — Programming:    Slides 11, 12, 13 [05:15 – 07:30]",
        "- NFRs, Sprints & Summary:  Slides 14, 15, 16 [07:30 – 08:20]",
        "",
        "=" * 80,
        "NARRATION SCRIPT (SPEAK AT ~130 WPM + 1m 15s LIVE DEMO; TARGET ~08:20)",
        "=" * 80,
        "",
    ]

    for slide_num in range(1, TOTAL_SLIDES + 1):
        note_lines = SLIDE_NOTES[slide_num].splitlines()
        header = note_lines[0]
        body_lines = note_lines[1:]
        lines.append(header)
        if slide_num in SLIDE_RUBRIC_TAGS:
            lines.append(f"[RUBRIC FOCUS: {SLIDE_RUBRIC_TAGS[slide_num]}]")
        lines.append("-" * 80)

        for bl in body_lines:
            stripped = bl.strip()
            if stripped.startswith("["):
                lines.append(stripped)
            else:
                lines.extend(textwrap.wrap(stripped, width=80, break_long_words=False, break_on_hyphens=False))
        lines.append("")
        lines.append("")

    lines.append("=" * 80)
    lines.append("END OF TRANSCRIPT — TOTAL ESTIMATED RUNTIME: ~08:20 (UNDER 15:00 LIMIT)")
    lines.append("=" * 80)

    TRANSCRIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    TRANSCRIPT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated synchronized transcript: {TRANSCRIPT_PATH} ({TRANSCRIPT_PATH.stat().st_size / 1024:.1f} KB)")
    return TRANSCRIPT_PATH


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

    build_transcript()
    return OUTPUT_PATH


if __name__ == "__main__":
    build_deck()
