"""
Build SaigonBite OFDH Part 3 / Sprint 2 Review Presentation (14 Widescreen Slides).
Team A1 • Author: Le Trung Hung (522H0032)

Generates: submission/TeamA1_Presentation_for_SaigonBite.pptx
Canvas: 13.333 x 7.5 in (16:9 widescreen)
Visual System: SaigonBite Culinary OS v2.0 + Team A1 Part 2 Presentation Palette
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional, Sequence, Tuple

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

# ---------------------------------------------------------------------------
# Color Palette — Team A1 Culinary OS v2.0
# ---------------------------------------------------------------------------
NAVY = RGBColor(0x0F, 0x17, 0x2A)         # #0F172A Deep Midnight Navy
NAVY_ELEV = RGBColor(0x1E, 0x29, 0x3B)    # #1E293B Elevated Dark Card
OBSIDIAN = RGBColor(0x0B, 0x11, 0x20)     # #0B1120 KDS Obsidian Canvas
KDS_CARD = RGBColor(0x13, 0x1C, 0x31)     # #131C31 KDS Card
CANVAS = RGBColor(0xF8, 0xFA, 0xFC)       # #F8FAFC Cool Cloud Canvas
CANVAS_WARM = RGBColor(0xFA, 0xF7, 0xF2)  # #FAF7F2 Alabaster Warm
WHITE = RGBColor(0xFF, 0xFF, 0xFF)        # #FFFFFF Pure Paper White

CORAL = RGBColor(0xE5, 0x48, 0x26)        # #E54826 Vermilion Coral
CORAL_SOFT = RGBColor(0xFF, 0xF1, 0xED)   # #FFF1ED Coral Tint
CORAL_LIGHT = RGBColor(0xFF, 0x9B, 0x85)  # #FF9B85 Coral Light on Dark

TEAL = RGBColor(0x0D, 0x94, 0x88)         # #0D9488 Quiet Teal
JADE = RGBColor(0x0F, 0x76, 0x6E)         # #0F766E Deep Quiet Jade
TEAL_SOFT = RGBColor(0xCC, 0xFB, 0xF1)    # #CCFBF1 Mint BG
EMERALD = RGBColor(0x10, 0xB9, 0x81)      # #10B981 Confirm Emerald
EMERALD_SOFT = RGBColor(0xEC, 0xFD, 0xF5) # #ECFDF5 Emerald Soft

COBALT = RGBColor(0x25, 0x63, 0xEB)       # #2563EB Executive Cobalt
COBALT_SOFT = RGBColor(0xEF, 0xF6, 0xFF)  # #EFF6FF Cobalt Tint
SKY = RGBColor(0x38, 0xBD, 0xF8)          # #38BDF8 KDS Cyan
INDIGO = RGBColor(0x81, 0x8C, 0xF8)       # #818CF8 PII Shield Indigo

AMBER = RGBColor(0xD9, 0x77, 0x06)        # #D97706 Amber Gold
AMBER_SOFT = RGBColor(0xFE, 0xF3, 0xC7)   # #FEF3C7 Amber Tint
ROSE = RGBColor(0xE1, 0x1D, 0x48)         # #E11D48 Busy Crimson
ROSE_SOFT = RGBColor(0xFF, 0xE4, 0xE6)    # #FFE4E6 Rose Tint

TEXT_DARK = RGBColor(0x0F, 0x17, 0x2A)    # #0F172A Primary Ink
TEXT_BODY = RGBColor(0x33, 0x41, 0x55)    # #334155 Body Ink
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)   # #64748B Muted Ink
TEXT_ON_DARK = RGBColor(0xCB, 0xD5, 0xE1) # #CBD5E1 Light Slate on Navy
TEXT_DIM_DARK = RGBColor(0x94, 0xA3, 0xB8)# #94A3B8 Dim Slate on Navy

BORDER = RGBColor(0xE2, 0xE8, 0xF0)       # #E2E8F0 Card Hairline
BORDER_WARM = RGBColor(0xEC, 0xE7, 0xDF)  # #ECE7DF Warm Hairline
BORDER_DARK = RGBColor(0x33, 0x41, 0x55)  # #334155 Dark Card Border
ROW_ALT = RGBColor(0xF1, 0xF5, 0xF9)      # #F1F5F9 Table Alt Row

FONT_DISPLAY = "Aptos Display"
FONT_BODY = "Aptos"
FONT_MONO = "Menlo"


# ---------------------------------------------------------------------------
# Low-level Shape & Typography Helpers
# ---------------------------------------------------------------------------
def set_slide_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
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
    shp = slide.shapes.add_shape(
        shape_type, Inches(x), Inches(y), Inches(w), Inches(h)
    )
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
    default_size: float = 9.5,
    default_color: RGBColor = TEXT_BODY,
    space_after_pt: float = 4.0,
    line_spacing: float = 1.15,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
):
    """
    items: sequence of paragraphs. Each paragraph is a list/tuple of runs OR
    a 2-tuple (bold_prefix, regular_body, [prefix_color]).
    """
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
            prefix = item[0]
            body = item[1]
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
        line_pt=0.75,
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
    caption: Optional[str] = None,
    caption_color: RGBColor = TEXT_MUTED,
):
    """Embed an image inside a clean card while strictly preserving aspect ratio."""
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
            radius=0.03,
        )

    cap_h = 0.26 if caption else 0.0
    avail_w = max(0.2, w - 2 * pad)
    avail_h = max(0.2, h - 2 * pad - cap_h)

    with Image.open(img_path) as im:
        pw, ph = im.size

    scale = min(avail_w / pw, avail_h / ph)
    draw_w = pw * scale
    draw_h = ph * scale
    img_x = x + pad + (avail_w - draw_w) / 2.0
    img_y = y + pad + (avail_h - draw_h) / 2.0

    slide.shapes.add_picture(
        str(img_path), Inches(img_x), Inches(img_y), width=Inches(draw_w), height=Inches(draw_h)
    )

    if caption:
        add_textbox(
            slide,
            x + 0.1,
            y + h - cap_h - 0.02,
            w - 0.2,
            cap_h,
            text=caption,
            font_name=FONT_BODY,
            size_pt=8.2,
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
    size_pt: float = 8.4,
    bold: bool = False,
    font_name: str = FONT_BODY,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    border_hex: str = "E2E8F0",
) -> None:
    cell.fill.solid()
    cell.fill.fore_color.rgb = fill_color
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(0.08)
    cell.margin_right = Inches(0.08)
    cell.margin_top = Inches(0.04)
    cell.margin_bottom = Inches(0.04)
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = 1.1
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
    accent: RGBColor = CORAL,
    right_tag: str = "PART 3 • SPRINT 2 REVIEW",
    bg_color: RGBColor = CANVAS,
) -> None:
    """Apply consistent Team A1 header, divider, and footer chrome on content slides."""
    set_slide_bg(slide, bg_color)

    # Top accent bar (thin 0.05 in strip)
    add_rect(slide, 0.0, 0.0, SLIDE_W, 0.055, fill_color=NAVY)
    add_rect(slide, 0.0, 0.0, 3.2, 0.055, fill_color=accent)

    # Eyebrow tag
    add_textbox(
        slide,
        0.55,
        0.18,
        5.5,
        0.24,
        text=eyebrow,
        font_name=FONT_BODY,
        size_pt=8.5,
        bold=True,
        color=accent,
    )

    # Top-right tag pill
    add_pill(
        slide,
        10.35,
        0.17,
        2.43,
        0.25,
        text=right_tag,
        fill_color=WHITE,
        text_color=TEXT_MUTED,
        border_color=BORDER,
        size_pt=7.5,
    )

    # Main Title & Subtitle
    add_textbox(
        slide,
        0.55,
        0.41,
        12.23,
        0.46,
        text=title,
        font_name=FONT_DISPLAY,
        size_pt=20.5,
        bold=True,
        color=TEXT_DARK,
    )
    add_textbox(
        slide,
        0.55,
        0.86,
        12.2,
        0.28,
        text=subtitle,
        font_name=FONT_BODY,
        size_pt=10.0,
        color=TEXT_MUTED,
    )

    # Divider line
    add_rect(slide, 0.55, 1.20, 12.23, 0.015, fill_color=BORDER)

    # Footer bar
    add_rect(slide, 0.55, 7.06, 12.23, 0.012, fill_color=BORDER)
    add_textbox(
        slide,
        0.55,
        7.12,
        7.5,
        0.24,
        text="TEAM A1  •  SAIGONBITE OFDH  •  LE TRUNG HUNG (522H0032)",
        font_name=FONT_BODY,
        size_pt=7.8,
        bold=True,
        color=TEXT_MUTED,
    )
    add_textbox(
        slide,
        9.4,
        7.12,
        2.6,
        0.24,
        text="RAD Sem 01 (2026–2027)  •  30 Nov 2026",
        font_name=FONT_BODY,
        size_pt=7.8,
        color=TEXT_MUTED,
        align=PP_ALIGN.RIGHT,
    )
    add_pill(
        slide,
        12.15,
        7.11,
        0.63,
        0.24,
        text=f"{slide_num:02d} / 14",
        fill_color=NAVY,
        text_color=WHITE,
        size_pt=7.8,
    )


def set_notes(slide, text: str) -> None:
    slide.notes_slide.notes_text_frame.text = text.strip()


# ---------------------------------------------------------------------------
# Slide Builders (1 to 14)
# ---------------------------------------------------------------------------
def build_slide_01_cover(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, NAVY)

    # Subtle geometric background accents
    add_rect(slide, 0.0, 0.0, 0.14, SLIDE_H, fill_color=CORAL)
    add_rect(slide, 7.55, 0.0, SLIDE_W - 7.55, SLIDE_H, fill_color=OBSIDIAN)
    add_rect(slide, 7.55, 0.0, 0.02, SLIDE_H, fill_color=BORDER_DARK)

    # Left Hero Column
    add_pill(
        slide,
        0.72,
        0.68,
        4.65,
        0.34,
        text="SAIGONBITE  •  ONLINE FOOD DELIVERY HUB PLATFORM (OFDH)",
        fill_color=NAVY_ELEV,
        text_color=CORAL_LIGHT,
        border_color=CORAL,
        size_pt=8.2,
    )

    add_textbox(
        slide,
        0.72,
        1.48,
        6.5,
        0.40,
        text="PART 3 / SPRINT 2 REVIEW",
        font_name=FONT_BODY,
        size_pt=12.5,
        bold=True,
        color=TEAL_SOFT,
    )
    add_textbox(
        slide,
        0.70,
        1.90,
        6.6,
        1.78,
        text="Implementation,\nTesting & Live Demo",
        font_name=FONT_DISPLAY,
        size_pt=35.0,
        bold=True,
        color=WHITE,
        line_spacing=1.08,
    )
    add_textbox(
        slide,
        0.72,
        3.78,
        6.45,
        0.90,
        text=(
            "End-to-end 4-layer FastAPI + SQLite implementation of UC1–UC4, "
            "SaigonBite Culinary OS v2.0 multi-persona UI, 3-page Figma kit, "
            "and 28/28 verified tests with 5 measured NFRs."
        ),
        font_name=FONT_BODY,
        size_pt=12.0,
        color=TEXT_ON_DARK,
        line_spacing=1.28,
    )

    # Highlight chips on cover
    chips = [
        ("11 SQL Tables", TEAL),
        ("4-Layer OOP", COBALT),
        ("28/28 Tests PASS", EMERALD),
        ("5/5 NFRs Proven", CORAL),
    ]
    cx = 0.72
    for label, col in chips:
        add_pill(
            slide,
            cx,
            4.86,
            1.52,
            0.30,
            text=label,
            fill_color=NAVY_ELEV,
            text_color=WHITE,
            border_color=col,
            size_pt=8.2,
        )
        cx += 1.62

    # Presenter / Review Metadata Card
    add_card(
        slide,
        0.72,
        5.55,
        6.35,
        1.28,
        fill_color=NAVY_ELEV,
        border_color=BORDER_DARK,
        accent_left=CORAL,
    )
    add_textbox(
        slide,
        0.95,
        5.68,
        3.5,
        0.24,
        text="TEAM A1  •  SOLO CONTRIBUTOR",
        font_name=FONT_BODY,
        size_pt=8.5,
        bold=True,
        color=CORAL_LIGHT,
    )
    add_textbox(
        slide,
        0.95,
        5.94,
        5.9,
        0.34,
        text="Le Trung Hung  •  Student ID: 522H0032",
        font_name=FONT_DISPLAY,
        size_pt=15.0,
        bold=True,
        color=WHITE,
    )
    add_textbox(
        slide,
        0.95,
        6.34,
        5.9,
        0.30,
        text="30 November 2026  •  7:00 AM Offline Review  •  RAD Sem 01 (2026–2027)",
        font_name=FONT_BODY,
        size_pt=9.5,
        color=TEXT_ON_DARK,
    )

    # Right 2x2 Subsystem Cards
    add_textbox(
        slide,
        7.95,
        0.72,
        4.8,
        0.30,
        text="INTEGRATED 4-USE-CASE SUBSYSTEM",
        font_name=FONT_BODY,
        size_pt=9.0,
        bold=True,
        color=TEXT_DIM_DARK,
    )

    uc_cards = [
        ("01", "UC1 • Place an Order", "Customer (Local / Tourist)", "Haversine 10km • Quiet -5% • Retry 10m", CORAL, 7.95, 1.25),
        ("02", "UC2 • Manage Hubs", "Administrator", "Segmented Load 30/80% • Audit • Archive", TEAL, 10.45, 1.25),
        ("03", "UC3 • Kitchen Decision", "Kitchen Staff", "Obsidian Dark KDS • PII Mask • Atomic +1", COBALT, 7.95, 3.65),
        ("04", "UC4 • Management Reports", "Manager", "50k < 3s • Delta VND 0.00 • CSV / PDF", AMBER, 10.45, 3.65),
    ]
    for num, title, actor, desc, col, rx, ry in uc_cards:
        add_card(
            slide,
            rx,
            ry,
            2.30,
            2.18,
            fill_color=KDS_CARD,
            border_color=BORDER_DARK,
            accent_top=col,
            radius=0.05,
        )
        add_textbox(
            slide,
            rx + 0.16,
            ry + 0.18,
            0.8,
            0.34,
            text=num,
            font_name=FONT_MONO,
            size_pt=16.0,
            bold=True,
            color=col,
        )
        add_textbox(
            slide,
            rx + 0.16,
            ry + 0.56,
            1.98,
            0.54,
            text=title,
            font_name=FONT_DISPLAY,
            size_pt=12.0,
            bold=True,
            color=WHITE,
        )
        add_textbox(
            slide,
            rx + 0.16,
            ry + 1.15,
            1.98,
            0.24,
            text=actor,
            font_name=FONT_BODY,
            size_pt=8.8,
            bold=True,
            color=TEXT_ON_DARK,
        )
        add_textbox(
            slide,
            rx + 0.16,
            ry + 1.44,
            1.98,
            0.60,
            text=desc,
            font_name=FONT_BODY,
            size_pt=8.4,
            color=TEXT_DIM_DARK,
        )

    # Bottom Right Live Endpoint Card
    add_card(
        slide,
        7.95,
        6.04,
        4.80,
        0.79,
        fill_color=NAVY_ELEV,
        border_color=TEAL,
        radius=0.05,
    )
    add_textbox(
        slide,
        8.12,
        6.12,
        4.45,
        0.24,
        text="LIVE SERVER & RELEASE",
        font_name=FONT_BODY,
        size_pt=7.8,
        bold=True,
        color=TEAL_SOFT,
    )
    add_textbox(
        slide,
        8.12,
        6.36,
        4.45,
        0.34,
        text="http://127.0.0.1:8000  •  /docs  •  GitHub v1.0",
        font_name=FONT_MONO,
        size_pt=9.5,
        bold=True,
        color=WHITE,
    )

    set_notes(
        slide,
        "Good morning lecturer. I am Le Trung Hung (522H0032), Team A1. Today is our Part 3 / Sprint 2 Review "
        "for the SaigonBite Online Food Delivery Hub Platform (OFDH). In this 10-minute session, I will walk through "
        "our Sprint 2 implementation, design refinements DR-01 through DR-06, UML & SQL models, Figma UI/UX progression, "
        "run a 4-minute live end-to-end demo on http://127.0.0.1:8000, and present our 28/28 verified tests and 5 measured NFRs."
    )


def build_slide_02_goal_dr(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        2,
        "01 / SPRINT 2 GOAL & EVOLUTION",
        "Sprint 2 Delivery & Disciplined Design Refinements (DR-01–DR-06)",
        "From Part 2 SRS & OOD baseline to a working 4-layer subsystem with transparent architectural refinements.",
        accent=CORAL,
        right_tag="ITERATIONS 5 & 6",
    )

    # Left Column: Sprint 2 Scope Dark Card
    add_card(slide, 0.55, 1.38, 3.85, 5.50, fill_color=NAVY, border_color=NAVY, accent_top=CORAL)
    add_textbox(slide, 0.78, 1.56, 3.4, 0.24, "SPRINT 2 GOAL", size_pt=8.5, bold=True, color=CORAL_LIGHT)
    add_textbox(
        slide,
        0.78,
        1.84,
        3.4,
        0.85,
        "Build, test, and verify a production-grade 4-UC subsystem.",
        font_name=FONT_DISPLAY,
        size_pt=16.5,
        bold=True,
        color=WHITE,
        line_spacing=1.12,
    )

    # KPI pills inside dark card
    kpis = [
        ("11 Tables + 5 Indexes", "SQLite 3 WAL • NUMERIC(12,2)", TEAL),
        ("4-Layer Python OOP", "domain • dto • dao • controller • api", COBALT),
        ("Culinary OS v2.0 + Figma", "3 Personas • 3 Figma Pages • 19 Frames", CORAL),
        ("28 / 28 Pytest PASS", "20 Post-Conditions + E2E + 5 NFRs", EMERALD),
    ]
    ky = 2.86
    for head, sub, col in kpis:
        add_card(slide, 0.76, ky, 3.43, 0.78, fill_color=NAVY_ELEV, border_color=BORDER_DARK, accent_left=col)
        add_textbox(slide, 0.94, ky + 0.10, 3.15, 0.28, head, font_name=FONT_DISPLAY, size_pt=11.5, bold=True, color=WHITE)
        add_textbox(slide, 0.94, ky + 0.40, 3.15, 0.26, sub, font_name=FONT_BODY, size_pt=8.4, color=TEXT_ON_DARK)
        ky += 0.90

    add_textbox(
        slide,
        0.78,
        6.18,
        3.4,
        0.58,
        "Part 2 Baseline: 4-UC Actor Portfolio · 3-Layer DCD/CRC · Sprint 1 (18 pts / 40h Done)\nSingle Source of Truth: docs/CONTRACTS.md",
        font_name=FONT_MONO,
        size_pt=7.3,
        color=TEAL_SOFT,
        line_spacing=1.18,
    )

    # Right Column: DR-01 to DR-06 Table
    add_textbox(
        slide,
        4.62,
        1.36,
        8.15,
        0.28,
        "Design Refinement Log (Part 2 Baseline → Part 3 Implementation)",
        font_name=FONT_DISPLAY,
        size_pt=12.5,
        bold=True,
        color=TEXT_DARK,
    )

    rows = [
        ("ID", "Area", "Part 2 Gap / Open Item", "Part 3 Refinement & Rationale"),
        ("DR-01", "PaymentTransaction & PaymentDAO", "Present in Domain/Activity; omitted in UC1 DCD (Sec 2.3.5).", "Added payment_transactions + PaymentDAO; persist BEFORE gateway so declined ONLINE stays in PendingPayment (10m retry)."),
        ("DR-02", "Local vs Tourist & Bilingual Menu", "Modeled in Actor generalization only.", "Added customer_type (LOCAL/TOURIST), channel rules (VNPAY/MOMO vs VISA/MC+CASH), hotel/room & EN/VI catalog."),
        ("DR-03", "Haversine Radial Distance", "Hub.calculateDistanceKm(String) lacked GPS coords.", "Updated to calculate_distance_km(lat, lng) using GPS Haversine formula with real HCMC Hub coordinates."),
        ("DR-04", "UC2 Lifecycle & Audit Trail", "suspendHub()/activateHub() only on Hub entity.", "Wired suspend_hub(id, reason) & activate_hub(id) across all 4 layers + admin_audit_logs table."),
        ("DR-05", "Entity Signatures & Fulfilment", "incrementLoad() void vs int mismatch; no delivery path.", "Unified KitchenCapacity (increment/decrement -> int), added A-06 5m SLA alert badge + Fulfilment Simulator."),
        ("DR-06", "Rule A-02 Finalization", "Partial-km rounding & discount stacking open.", "Locked deterministic rules: ceil partial km > 3.0 km; Quiet 5% applies first, then <= 1 Voucher (finalTotal >= 0)."),
    ]

    tbl_shape = slide.shapes.add_table(len(rows), 4, Inches(4.62), Inches(1.70), Inches(8.16), Inches(5.16))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(0.68)
    tbl.columns[1].width = Inches(1.78)
    tbl.columns[2].width = Inches(2.25)
    tbl.columns[3].width = Inches(3.45)

    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            if r_idx == 0:
                style_table_cell(cell, val, NAVY, WHITE, size_pt=8.6, bold=True, align=PP_ALIGN.CENTER if c_idx == 0 else PP_ALIGN.LEFT)
            else:
                bg = WHITE if r_idx % 2 == 1 else ROW_ALT
                fc = CORAL if c_idx == 0 else (TEXT_DARK if c_idx == 1 else TEXT_BODY)
                fn = FONT_MONO if c_idx == 0 else FONT_BODY
                style_table_cell(
                    cell,
                    val,
                    bg,
                    fc,
                    size_pt=8.1,
                    bold=(c_idx in (0, 1)),
                    font_name=fn,
                    align=PP_ALIGN.CENTER if c_idx == 0 else PP_ALIGN.LEFT,
                )

    set_notes(
        slide,
        "In Sprint 2 (Iterations 5 and 6), our goal was to translate the Part 2 baseline into a fully runnable, tested, "
        "and traceable 4-layer subsystem. To prevent drift across backend, frontend, and UML models, we froze all contracts in CONTRACTS.md. "
        "On the right, DR-01 through DR-06 log six transparent refinements from Part 2—most notably DR-01 closing the PaymentTransaction persistence "
        "gap with persist-before-gateway so declined online orders genuinely stay in PendingPayment for the 10-minute retry window, DR-03 adding real "
        "HCMC GPS Haversine coordinates, and DR-05 adding the Fulfilment Simulator to test the full UC1-to-UC3-to-UC4 loop live."
    )


def build_slide_03_demo_roadmap(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        3,
        "02 / LIVE SYSTEM DEMONSTRATION ROADMAP",
        "4-Minute End-to-End Live Walkthrough (@ http://127.0.0.1:8000)",
        "A single continuous data journey connecting UC2 Hub Setup → UC1 Tourist Checkout → UC3 Dark KDS → UC4 BI & Exports.",
        accent=TEAL,
        right_tag="LIVE DEMO FLOW • 4 MINS",
    )

    steps = [
        (
            "STEP 1 • 0:45",
            "UC2: Admin Hub Ops",
            "Executive Bento Ops",
            TEAL,
            [
                ("• Live Hub Cards: ", "Inspect 30% Quiet (Hub Q1: 2/20) & 80% Busy (Hub Q7: 16/20) 20-slot load meters."),
                ("• Create Hub: ", "Add SaigonBite Hub Binh Thanh (0/20, Active) + CREATE_HUB audit row."),
                ("• Archive Guard: ", "Attempt Archive Hub Q1 -> blocked (400 ACTIVE_ORDERS_EXIST guard); audit logged."),
            ],
            "Tab: UC2 Admin Hubs",
        ),
        (
            "STEP 2 • 1:15",
            "UC1: Tourist Checkout",
            "Consumer Culinary Warm",
            CORAL,
            [
                ("• Bilingual & Tourist: ", "Toggle VI/EN dish cards; switch Foreign Tourist (VISA/MC + CASH only)."),
                ("• Map & Guards: ", "Cu Chi (>25 km) -> OUT_OF_RADIUS; Ben Thanh + Hub Q7 -> HUB_OVERLOADED + 1-click Hub Q1."),
                ("• Quote & Submit: ", "Quiet -5% + reject OLD2025 + apply TOURIST20 -> submit VISA APPROVED + check #1012 Retry."),
            ],
            "Tab: UC1 Customer Order",
        ),
        (
            "STEP 3 • 1:15",
            "UC3: Dark KDS & PII",
            "Obsidian Dark KDS",
            COBALT,
            [
                ("• A-06 SLA & Notes: ", "Inspect #1006 (SLA > 5m Alert Only, yellow allergy note)."),
                ("• NFR-04 PII Proof: ", "Show E*** W***, UK****11, [Masked Street] in UI + Swagger /docs JSON."),
                ("• NFR-03 Atomic +1/-1: ", "Confirm Order (load 2→3), then Mark Delivered (load 3→2 → feeds UC4)."),
            ],
            "Tab: UC3 Kitchen Queue",
        ),
        (
            "STEP 4 • 0:45",
            "UC4: BI & Exports",
            "Executive Bento BI",
            AMBER,
            [
                ("• Generate Report: ", "Run Comprehensive report → Net Sales reflects just-delivered order."),
                ("• NFR Proof Strip: ", "Query latency < 5ms (NFR-02) + Reconciliation Delta VND 0.00 (NFR-05)."),
                ("• Guards & Export: ", "Demo EmptyDataset (safe 0.0%) + download UTF-8 BOM CSV & %PDF- PDF."),
            ],
            "Tab: UC4 Manager Reports",
        ),
    ]

    card_w = 2.86
    gap = 0.26
    sx = 0.55
    for idx, (step_tag, title, persona, col, bullets, tab_lbl) in enumerate(steps):
        add_card(slide, sx, 1.44, card_w, 4.46, fill_color=WHITE, border_color=BORDER, accent_top=col)
        add_pill(slide, sx + 0.16, 1.62, 1.25, 0.25, step_tag, fill_color=col, text_color=WHITE, size_pt=7.8)
        add_textbox(slide, sx + 0.16, 1.94, card_w - 0.32, 0.34, title, font_name=FONT_DISPLAY, size_pt=12.5, bold=True, color=TEXT_DARK)
        add_textbox(slide, sx + 0.16, 2.28, card_w - 0.32, 0.22, persona, font_name=FONT_BODY, size_pt=8.4, bold=True, color=col)
        add_rect(slide, sx + 0.16, 2.58, card_w - 0.32, 0.015, fill_color=BORDER)

        add_rich_paragraphs(
            slide,
            sx + 0.16,
            2.70,
            card_w - 0.32,
            2.65,
            bullets,
            default_size=8.7,
            space_after_pt=6.0,
            line_spacing=1.18,
        )

        add_pill(
            slide,
            sx + 0.16,
            5.48,
            card_w - 0.32,
            0.27,
            tab_lbl,
            fill_color=ROW_ALT,
            text_color=TEXT_DARK,
            border_color=BORDER,
            size_pt=8.0,
            font_name=FONT_MONO,
        )

        if idx < 3:
            add_textbox(
                slide,
                sx + card_w + 0.01,
                3.40,
                gap - 0.02,
                0.40,
                "→",
                font_name=FONT_DISPLAY,
                size_pt=18.0,
                bold=True,
                color=col,
                align=PP_ALIGN.CENTER,
                valign=MSO_ANCHOR.MIDDLE,
            )
        sx += card_w + gap

    # Bottom Live Environment & Contingency Bar
    add_card(slide, 0.55, 6.08, 12.23, 0.80, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD)
    add_textbox(
        slide,
        0.78,
        6.16,
        11.8,
        0.24,
        "LIVE DEMO ENVIRONMENT & CONTINGENCY READINESS",
        font_name=FONT_BODY,
        size_pt=8.2,
        bold=True,
        color=EMERALD,
    )
    add_textbox(
        slide,
        0.78,
        6.42,
        11.8,
        0.34,
        "App: http://127.0.0.1:8000  •  Swagger: /docs  •  1-Click Reset Demo DB  •  Offline Backup: docs/demo_screenshots/01..05.png + docs/PART3_DEMO_SCRIPT.md",
        font_name=FONT_MONO,
        size_pt=8.8,
        color=WHITE,
    )

    set_notes(
        slide,
        "Here is our 4-minute live demo roadmap. Rather than clicking random screens, every step passes live data to the next: "
        "we start in UC2 managing Hub capacities and audit guards; move to UC1 to place a Foreign Tourist order with Haversine validation, "
        "Quiet -5% discount, and TOURIST20 voucher; transition that exact order into UC3 Obsidian Dark KDS to verify masked PII in both UI and Swagger /docs "
        "and run atomic Confirm plus Mark Delivered; and finish in UC4 where the delivered order reconciles immediately with a VND 0.00 delta and exports to CSV and PDF."
    )


def build_slide_04_architecture(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        4,
        "03 / PROGRAMMING MODEL — ARCHITECTURE",
        "Strict 4-Layer Architecture & Subsystem Package Diagram",
        "Zero upward coupling: Presentation → FastAPI Boundary → Application Controllers → Rich Domain & DTOs → SQLite DAOs.",
        accent=COBALT,
        right_tag="FIGURE 4.2 • CODEBASE",
    )

    add_image_fit(
        slide,
        "models/02_PackageDiagram.png",
        0.55,
        1.38,
        7.85,
        5.50,
        pad=0.10,
        frame_fill=WHITE,
        frame_border=BORDER,
        caption="Figure 4.2 — Subsystem Architecture Package Diagram (models/02_PackageDiagram.png)",
    )

    # Right Stack: 5 Layer Cards
    layers = [
        ("1. Presentation  (src/view/)", "3 files", "index.html, app.js, styles.css — 3-Persona Culinary OS v2.0 SPA with Leaflet OpenStreetMap & Chart.js.", CORAL),
        ("2. FastAPI Boundary  (src/api/)", "5 files", "main.py + uc1..uc4_routes.py — 26 REST paths (27 HTTP ops), OpenAPI /docs, SQLite error handler.", COBALT),
        ("3. Controllers  (src/controller/)", "4 files", "Order, Hub, Kitchen & Report Controllers — UC orchestration, PII masking & CSV/PDF generation.", TEAL),
        ("4. Domain & DTOs  (domain/, dto/)", "3 files", "entities.py, enums.py, schemas.py — Decimal math, Haversine, state guards; zero DAO/API imports.", AMBER),
        ("5. Persistence  (src/dao/ + sql/)", "10 files", "6 DAOs + db.py (BEGIN IMMEDIATE WAL) + 11 SQL tables & relative seed data + 28 automated pytest cases.", NAVY),
    ]
    ly = 1.38
    for title, meta, desc, col in layers:
        add_card(slide, 8.60, ly, 4.18, 1.00, fill_color=WHITE, border_color=BORDER, accent_left=col)
        add_textbox(slide, 8.76, ly + 0.08, 2.84, 0.24, title, font_name=FONT_DISPLAY, size_pt=9.3, bold=True, color=TEXT_DARK)
        add_pill(slide, 11.64, ly + 0.08, 1.02, 0.22, meta, fill_color=ROW_ALT, text_color=col, size_pt=7.2, font_name=FONT_MONO)
        add_textbox(slide, 8.76, ly + 0.36, 3.88, 0.56, desc, font_name=FONT_BODY, size_pt=8.3, color=TEXT_BODY, line_spacing=1.12)
        ly += 1.12

    set_notes(
        slide,
        "Figure 4.2 shows our strict top-down layered package architecture across 13,149 lines of code, SQL, UI, and tests. "
        "Notice that src/domain/ has zero outward dependencies on FastAPI, the web view, or SQLite DAOs—business rules like "
        "Haversine distance, 5% Quiet Kitchen incentives, and Decimal pricing live cleanly in domain entities and are unit-tested independently."
    )


def build_slide_05_erd(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        5,
        "04 / PROGRAMMING MODEL — DATABASE DESIGN",
        "Relational Database ERD: 11 Tables, Foreign Keys & 5 Composite Indexes",
        "Mapped 1:1 from Domain Model (Sec 4.3.1) to sql/02_create_tables.sql with strict SQLite WAL and NUMERIC(12,2) precision.",
        accent=TEAL,
        right_tag="FIGURE 4.3 • SQLITE DDL",
    )

    add_image_fit(
        slide,
        "models/03_DatabaseERD.png",
        0.55,
        1.38,
        8.05,
        5.50,
        pad=0.10,
        frame_fill=WHITE,
        frame_border=BORDER,
        caption="Figure 4.3 — Relational Database ERD (11 Tables • sql/02_create_tables.sql)",
    )

    # Right 3 Pillar Cards
    pillars = [
        (
            "11 Normalized Tables + FK Integrity",
            TEAL,
            [
                ("• Core Network: ", "hubs (1:1) kitchen_capacity, virtual_brands, menu_items, hub_menu_availability."),
                ("• Commerce: ", "vouchers, orders, order_lines (CASCADE), payment_transactions (DR-01)."),
                ("• Governance: ", "admin_audit_logs (DR-04) & report_audit_logs (UC4) with PRAGMA foreign_keys = ON."),
            ],
        ),
        (
            "NFR-05 Exact Decimal Monetary Columns",
            CORAL,
            [
                ("• Zero Float Drift: ", "NUMERIC(12,2) enforced on unit_price, subtotal_amount, delivery_fee, quiet_discount, voucher_discount & final_total."),
                ("• Deterministic: ", "Integer xu / Decimal('0.01') rounding guarantees VND 0.00 delta."),
            ],
        ),
        (
            "NFR-02 Composite Indexing (< 3.0s @ 50k)",
            COBALT,
            [
                ("• 5 Targeted Indexes: ", "idx_orders_created_hub_status, idx_orders_hub_status_archived, idx_order_lines_order_id, idx_payment_tx_order_id, idx_hubs_status_archived."),
                ("• Result: ", "50,012 orders aggregated in 154.39 ms."),
            ],
        ),
    ]

    py = 1.38
    for title, col, bullets in pillars:
        add_card(slide, 8.80, py, 3.98, 1.72, fill_color=WHITE, border_color=BORDER, accent_top=col)
        add_textbox(slide, 8.96, py + 0.14, 3.66, 0.28, title, font_name=FONT_DISPLAY, size_pt=10.8, bold=True, color=TEXT_DARK)
        add_rich_paragraphs(slide, 8.96, py + 0.44, 3.66, 1.20, bullets, default_size=8.4, space_after_pt=3.5, line_spacing=1.12)
        py += 1.89

    set_notes(
        slide,
        "Figure 4.3 presents our 11-table relational schema implemented in sql/02_create_tables.sql. "
        "Three highlights: first, payment_transactions closes our Part 2 gap DR-01 so each payment attempt and retry deadline is persisted independently; "
        "second, every monetary column uses NUMERIC(12,2) to uphold NFR-05 exact reconciliation; and third, five composite indexes power UC4 analytics across 50,000+ rows in under 150 milliseconds."
    )


def build_slide_06_sequences(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        6,
        "05 / PROGRAMMING MODEL — DATA ACCESS & ATOMICITY",
        "Modified Multilayer Sequences: Atomic Confirm (NFR-03) & Persist-First (DR-01)",
        "Explicit DAO methods, parameterized SQLite statements, and transaction boundaries across UC1–UC4 (Figures 4.4–4.7).",
        accent=COBALT,
        right_tag="FIGURE 4.6 • NFR-03 & DR-01",
    )

    # Tall portrait image on left
    add_image_fit(
        slide,
        "UC3_KitchenOrder/UC3_ModifiedSequence.png",
        0.55,
        1.38,
        3.95,
        5.50,
        pad=0.08,
        frame_fill=WHITE,
        frame_border=BORDER,
        caption="Figure 4.6 — UC3 Modified Sequence (DAO + SQL)",
    )

    # Right Side: 3 Detailed Engineering Cards
    add_card(slide, 4.72, 1.38, 8.06, 1.92, fill_color=NAVY, border_color=NAVY, accent_left=EMERALD)
    add_pill(slide, 4.94, 1.54, 2.35, 0.24, "NFR-03 • ATOMIC CONFIRMATION", fill_color=EMERALD, text_color=NAVY, size_pt=7.6)
    add_textbox(slide, 4.94, 1.84, 7.65, 0.28, "DatabaseManager.transaction()  →  BEGIN IMMEDIATE / COMMIT / ROLLBACK", font_name=FONT_MONO, size_pt=10.2, bold=True, color=WHITE)
    add_rich_paragraphs(
        slide,
        4.94,
        2.18,
        7.65,
        1.02,
        [
            ("1. Lock & Guard: ", "KitchenController.confirm_order(order_id) checks is_pending_kitchen() & Hub can_accept_order() inside BEGIN IMMEDIATE.", SKY),
            ("2. Dual State Mutation: ", "Updates orders (Preparing, confirmed_at) AND increments kitchen_capacity.active_orders_count (+1) + hub operating_status.", SKY),
            ("3. Fault Rollback: ", "If any exception occurs mid-flight (tested via inject_failure_after_order_update=True), ROLLBACK restores both tables cleanly.", CORAL_LIGHT),
        ],
        default_size=8.6,
        default_color=TEXT_ON_DARK,
        space_after_pt=3.5,
    )

    add_card(slide, 4.72, 3.46, 8.06, 1.66, fill_color=WHITE, border_color=BORDER, accent_left=CORAL)
    add_pill(slide, 4.94, 3.60, 2.65, 0.24, "DR-01 • UC1 PERSIST-BEFORE-GATEWAY", fill_color=CORAL_SOFT, text_color=CORAL, border_color=CORAL, size_pt=7.6)
    add_textbox(slide, 4.94, 3.90, 7.65, 0.26, "OrderController.submit_order() + PaymentDAO.insert_transaction()", font_name=FONT_DISPLAY, size_pt=11.0, bold=True, color=TEXT_DARK)
    add_rich_paragraphs(
        slide,
        4.94,
        4.20,
        7.65,
        0.84,
        [
            ("• Real Retry State: ", "Order, locked delivery address (is_address_locked=1), and payment_transactions persist BEFORE simulated gateway authorization."),
            ("• Declined Flow: ", "Declined ONLINE orders stay in PendingPayment (+10m retry_deadline) & stay hidden from UC3 until retry succeeds or expires → Cancelled."),
        ],
        default_size=8.6,
        space_after_pt=3.5,
    )

    add_card(slide, 4.72, 5.28, 8.06, 1.60, fill_color=WHITE, border_color=BORDER, accent_left=COBALT)
    add_pill(slide, 4.94, 5.42, 2.85, 0.24, "NFR-04 & DR-05 • PII MASK + FULFILMENT", fill_color=COBALT_SOFT, text_color=COBALT, border_color=COBALT, size_pt=7.6)
    add_rich_paragraphs(
        slide,
        4.94,
        5.74,
        7.65,
        1.04,
        [
            ("• Backend PII Masking: ", "KitchenController strips raw phone (090****766), passport (SG****23), and street ([Masked Street]) prior to DTO serialization."),
            ("• Fulfilment Decrement: ", "simulate_fulfilment(DELIVERED) atomically sets Delivered, decrements active load (-1), & flips Busy → Active when below threshold."),
            ("• Complete Model Set: ", "All 4 Modified Sequences rendered in UC1..UC4 folders (Figures 4.4–4.7 in models/MODEL_INDEX.md)."),
        ],
        default_size=8.5,
        space_after_pt=3.0,
    )

    set_notes(
        slide,
        "Figure 4.6 shows the UC3 Modified Multilayer Sequence Diagram with exact DAO and SQLite calls. "
        "We highlight three architectural guarantees here: first, NFR-03 atomic confirmation uses SQLite BEGIN IMMEDIATE so updating the order status "
        "and incrementing kitchen load commit or roll back together—never leaving ghost load; second, DR-01 persists orders and payment transactions "
        "before gateway authorization so retryable failures exist cleanly in SQLite; and third, NFR-04 masks all raw customer PII in the backend controller."
    )


def build_slide_07_figma_progression(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        7,
        "06 / UI & UX DESIGN PROGRESSION (FIGMA)",
        "From Lo-Fi Sketch to High-Fi Culinary OS v2.0 & Prototype",
        "Complete 4-stage UX evolution (Sketch → Wireframe → Mockup → Prototype) built in Figma across 3 structured pages.",
        accent=CORAL,
        right_tag="FIGMA KIT • 19 FRAMES",
        bg_color=CANVAS_WARM,
    )

    stages = [
        (
            "STAGE 1  •  LO-FI SKETCH",
            "Page 01 · Sketches (2:338)",
            "docs/ui_figma/screenshots/01_UC1_LoFi_Sketch.png",
            "Information architecture & end-to-end flow: Hub → Dish Grid → 3-Step Checkout.",
            TEXT_MUTED,
            0.55,
        ),
        (
            "STAGE 2  •  MID-FI WIREFRAME",
            "Page 01 · WF-UC1 (2:383)",
            "docs/ui_figma/screenshots/02_UC1_MidFi_Wireframe.png",
            "1440×900 12-col layout annotated with explicit SSD operation badges ① ② ③ ④.",
            COBALT,
            4.72,
        ),
        (
            "STAGE 3  •  HIGH-FI & PROTOTYPE",
            "Page 02 · UC1-A (3:3 Entry)",
            "docs/ui_figma/screenshots/03_UC1A_HighFi_Consumer.png",
            "29 color variables, 8 reusable components, 10 desktop + iPhone 15 mobile flow.",
            CORAL,
            8.89,
        ),
    ]

    for idx, (tag, node_lbl, img_rel, desc, col, sx) in enumerate(stages):
        add_card(slide, sx, 1.40, 3.89, 4.46, fill_color=WHITE, border_color=BORDER_WARM, accent_top=col)
        add_pill(slide, sx + 0.16, 1.58, 2.25, 0.25, tag, fill_color=col, text_color=WHITE, size_pt=7.5)
        add_textbox(slide, sx + 0.16, 1.88, 3.57, 0.24, node_lbl, font_name=FONT_MONO, size_pt=8.4, bold=True, color=TEXT_DARK)
        add_image_fit(
            slide,
            img_rel,
            sx + 0.16,
            2.16,
            3.57,
            2.42,
            pad=0.05,
            frame_fill=CANVAS,
            frame_border=BORDER,
        )
        add_textbox(slide, sx + 0.16, 4.72, 3.57, 0.96, desc, font_name=FONT_BODY, size_pt=9.0, color=TEXT_BODY, line_spacing=1.2)
        if idx < 2:
            add_textbox(slide, sx + 3.90, 3.25, 0.26, 0.40, "→", font_name=FONT_DISPLAY, size_pt=16.0, bold=True, color=col, align=PP_ALIGN.CENTER)

    # Bottom Figma Reference Strip
    add_card(slide, 0.55, 6.02, 12.23, 0.88, fill_color=NAVY, border_color=NAVY, accent_left=CORAL)
    add_textbox(
        slide,
        0.78,
        6.10,
        11.8,
        0.24,
        "FIGMA DESIGN SYSTEM & INTERACTIVE PROTOTYPE LINKS (docs/ui_figma/FIGMA_LINK.md)",
        font_name=FONT_BODY,
        size_pt=8.0,
        bold=True,
        color=CORAL_LIGHT,
    )
    add_textbox(
        slide,
        0.78,
        6.35,
        11.8,
        0.22,
        "Design File: https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH   (3 Pages • 4 Sections • 19 Top-Level Frames)",
        font_name=FONT_MONO,
        size_pt=8.4,
        color=WHITE,
    )
    add_textbox(
        slide,
        0.78,
        6.58,
        11.8,
        0.22,
        "Interactive Prototype: https://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH?page-id=2%3A3&node-id=3-3&starting-point-node-id=3%3A3",
        font_name=FONT_MONO,
        size_pt=8.2,
        color=TEAL_SOFT,
    )

    set_notes(
        slide,
        "Slide 7 demonstrates the complete UI/UX design progression required by Section 4.3.3. "
        "We started with Lo-Fi structural sketches to lock layout proportions, progressed to 1440x900 Mid-Fi wireframes tagged with explicit SSD operation badges 1 to 4, "
        "and built a production-grade Figma Design System with 29 color variables, 8 reusable components, 10 desktop high-fi screens, an iPhone 15 mobile checkout screen, "
        "and a clickable Figma prototype linked at the bottom."
    )


def build_slide_08_ssd_ui_live(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        8,
        "07 / SSD-TO-UI TRACEABILITY & CULINARY OS v2.0",
        "Multi-Persona Adaptive UI & 15-Operation SSD Traceability",
        "One unified WorkspaceSwitcher adapts seamlessly across Consumer Warm (UC1), Obsidian Dark KDS (UC3), and Bento Ops/BI (UC2/UC4).",
        accent=CORAL,
        right_tag="MULTI-PERSONA UI",
    )

    # Top: Side-by-side Live App Screenshots
    add_card(slide, 0.55, 1.36, 6.00, 3.66, fill_color=CANVAS_WARM, border_color=CORAL, accent_top=CORAL)
    add_textbox(slide, 0.72, 1.46, 5.66, 0.24, "PERSONA A • CONSUMER CULINARY WARM (UC1 LIVE)", font_name=FONT_BODY, size_pt=8.0, bold=True, color=CORAL)
    add_image_fit(slide, "docs/demo_screenshots/01_live_uc1_consumer_order.png", 0.68, 1.72, 5.74, 3.22, pad=0.04, frame_fill=WHITE, frame_border=BORDER_WARM)

    add_card(slide, 6.78, 1.36, 6.00, 3.66, fill_color=OBSIDIAN, border_color=SKY, accent_top=SKY)
    add_textbox(slide, 6.95, 1.46, 5.66, 0.24, "PERSONA B • OBSIDIAN DARK KDS (UC3 LIVE • NFR-04)", font_name=FONT_BODY, size_pt=8.0, bold=True, color=SKY)
    add_image_fit(slide, "docs/demo_screenshots/03_live_uc3_dark_kds.png", 6.91, 1.72, 5.74, 3.22, pad=0.04, frame_fill=KDS_CARD, frame_border=BORDER_DARK)

    # Bottom: 4-Column SSD-to-UI Traceability Strip (covers all 15 rows from SSD_TO_UI_MAPPING.md)
    mappings = [
        ("UC1 (SSD Ops 1–5)", "OrderPlacementForm", "requestQuotation -> applyVoucher -> submitOrder -> retryOnlinePayment + Error Recovery (OUT_OF_RADIUS / HUB_BUSY).", CORAL),
        ("UC2 (SSD Ops 6–10)", "HubManagementForm", "getHubList -> createHub -> updateHubCapacity -> suspend/activateHub -> archiveHub + 30/80% Load Meter.", TEAL),
        ("UC3 (SSD Ops 11–14)", "KitchenOrderQueueForm", "getIncomingQueue -> getOrderDetails (PIIShield) -> confirmOrder (54px) -> reject/archive + Fulfilment Bar.", COBALT),
        ("UC4 (SSD Op 15)", "ReportDashboardForm", "loadReportFilters -> generateReport (NFR-02/05 Proof Bar + Charts) -> exportReport (CSV BOM / PDF) + EmptyDataset.", AMBER),
    ]
    mx = 0.55
    mw = 2.91
    for uc_hdr, form_cls, ops, col in mappings:
        add_card(slide, mx, 5.16, mw, 1.74, fill_color=WHITE, border_color=BORDER, accent_left=col)
        add_textbox(slide, mx + 0.14, 5.24, mw - 0.24, 0.24, uc_hdr, font_name=FONT_DISPLAY, size_pt=9.6, bold=True, color=col)
        add_textbox(slide, mx + 0.14, 5.48, mw - 0.24, 0.22, form_cls, font_name=FONT_MONO, size_pt=8.0, bold=True, color=TEXT_DARK)
        add_textbox(slide, mx + 0.14, 5.74, mw - 0.24, 1.08, ops, font_name=FONT_BODY, size_pt=8.0, color=TEXT_BODY, line_spacing=1.14)
        mx += mw + 0.20

    set_notes(
        slide,
        "Here you see the actual running Culinary OS v2.0 web interface alongside our 15-row SSD-to-UI traceability matrix. "
        "Notice how the environment adapts to the actor: warm Alabaster paper for hungry customers in UC1 with OpenStreetMap maps and 3-step checkout; "
        "glare-free Obsidian Dark mode in UC3 KDS for kitchen staff with 54px touch buttons, yellow allergy highlights, and an indigo NFR-04 PII shield. "
        "Every single SSD system operation from Part 2 maps directly to a concrete REST route and UI element."
    )


def build_slide_09_testing_t20(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        9,
        "08 / SYSTEM TESTING & VERIFICATION",
        "20 Post-Condition Test Cases (T-01–T-20) & End-to-End Integration Proof",
        "Automated Pytest suite verifying positive flows, negative HTTP guards, boundary rules, and cross-UC integration (28 / 28 PASS).",
        accent=EMERALD,
        right_tag="PYTEST • 28 / 28 PASS",
    )

    # Top 4 KPI summary cards
    stat_badges = [
        ("28 / 28 PASS", "Total Automated Pytest Cases", EMERALD),
        ("20 / 20 PASS", "UC Post-Conditions (T-01..T-20)", TEAL),
        ("5 / 5 PASS", "Non-Functional Benchmarks", COBALT),
        ("0.102 sec", "Full UC2→UC1→UC3→UC4 E2E Run", CORAL),
    ]
    bx = 0.55
    for val, lbl, col in stat_badges:
        add_card(slide, bx, 1.36, 2.91, 0.72, fill_color=WHITE, border_color=BORDER, accent_left=col)
        add_textbox(slide, bx + 0.16, 1.42, 2.6, 0.34, val, font_name=FONT_DISPLAY, size_pt=16.0, bold=True, color=col)
        add_textbox(slide, bx + 0.16, 1.76, 2.6, 0.24, lbl, font_name=FONT_BODY, size_pt=8.2, color=TEXT_MUTED)
        bx += 3.11

    # Summary Table of T-01..T-20 (grouped by UC)
    t_rows = [
        ("UC", "Test IDs", "Post-Conditions & Negative Guards Tested", "Verified Measured Assertion", "Status"),
        ("UC1\nPlace Order", "T-01 to T-05", "T-01 Local COD Quiet -5%; T-02 Tourist VISA APPROVED; T-03 Out-of-radius (Cu Chi) & Busy Hub 3 blocked + alt hubs; T-04 SAIGON10 & reject OLD2025/ARCHIVED50/min/2nd; T-05 PendingPayment +10m retry & EXPIRED->Cancelled.", "Quiet=7,500.00 VND; addr locked; GW-VISA-* persisted; 0 orders on block; PendingPayment hidden from UC3.", "5 / 5\nPASS"),
        ("UC2\nManage Hubs", "T-06 to T-10", "T-06 Create Hub 0 load + CREATE_HUB audit; T-07 Reject duplicate name & busy>max (HTTP 400); T-08 Filter ALL/Active/Busy/Inactive/Archived; T-09 Dynamic Active<->Busy threshold flip; T-10 Block active-hub archive & Hub 4 lifecycle.", "HTTP 400 DUPLICATE_HUB_NAME, INVALID_CAPACITY_THRESHOLDS, ACTIVE_ORDERS_EXIST; full admin_audit_logs trail.", "5 / 5\nPASS"),
        ("UC3\nKitchen KDS", "T-11 to T-15", "T-11 Queue zero raw PII & masked detail; T-12 Atomic Confirm #1006 (load 2->3); T-13 Reject non-pending (#1009) or full hub (400); T-14 Blank reason 400 & ONLINE reject->RefundPending; T-15 Archive terminal #1010.", "090****766, SG****23, [Masked Street]; ORDER_NOT_ELIGIBLE & MISSING_REASON enforced; #1010 retained for UC4.", "5 / 5\nPASS"),
        ("UC4\nReports BI", "T-16 to T-20", "T-16 Seed COMPREHENSIVE report & audit log; T-17 Archived Hub 4 in filters & Hub 1 filter; T-18 Invalid dates -> 400; T-19 EmptyDataset safe zero KPIs; T-20 UTF-8 BOM CSV + %PDF- export + 400/404 guards.", "5 delivered, net=785,000.00 VND, delta=0.00; Hub 1 net=315,000.00; EmptyDataset 0.00%; Exported audit state.", "5 / 5\nPASS"),
    ]

    tbl_shape = slide.shapes.add_table(len(t_rows), 5, Inches(0.55), Inches(2.22), Inches(12.23), Inches(3.48))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.22)
    tbl.columns[1].width = Inches(1.18)
    tbl.columns[2].width = Inches(5.38)
    tbl.columns[3].width = Inches(3.55)
    tbl.columns[4].width = Inches(0.90)

    for r_idx, row in enumerate(t_rows):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            if r_idx == 0:
                style_table_cell(cell, val, NAVY, WHITE, size_pt=8.6, bold=True, align=PP_ALIGN.CENTER if c_idx in (0, 1, 4) else PP_ALIGN.LEFT)
            else:
                bg = WHITE if r_idx % 2 == 1 else ROW_ALT
                if c_idx == 4:
                    bg = EMERALD_SOFT
                tc = JADE if c_idx == 4 else (TEXT_DARK if c_idx in (0, 1) else TEXT_BODY)
                fn = FONT_MONO if c_idx in (1, 4) else FONT_BODY
                style_table_cell(
                    cell,
                    val,
                    bg,
                    tc,
                    size_pt=8.1,
                    bold=(c_idx in (0, 1, 4)),
                    font_name=fn,
                    align=PP_ALIGN.CENTER if c_idx in (0, 1, 4) else PP_ALIGN.LEFT,
                )

    # Bottom E2E Integration Flow Card
    add_card(slide, 0.55, 5.84, 12.23, 1.06, fill_color=NAVY, border_color=NAVY, accent_left=CORAL)
    add_textbox(
        slide,
        0.78,
        5.92,
        11.8,
        0.24,
        "CROSS-UC END-TO-END INTEGRATION PROOF (test_e2e_uc2_uc1_uc3_uc4_full_lifecycle — PASS in 0.102s)",
        font_name=FONT_BODY,
        size_pt=8.3,
        bold=True,
        color=CORAL_LIGHT,
    )
    add_textbox(
        slide,
        0.78,
        6.20,
        11.8,
        0.60,
        (
            "1. UC2 Create Hub Sala (0/12, Active)   →   2. UC1 Tourist Quote 145k - 5% Quiet (7,250) - TOURIST20 (20k) + 15k Fee = 132,750.00 VND (VISA APPROVED)\n"
            "3. UC3 Mask (D*** M***, CA****91) + Atomic Confirm (0→1) + Deliver (1→0)   →   4. UC4 Filtered Hub Report = 132,750.00 VND (Delta 0.00) + CSV/PDF"
        ),
        font_name=FONT_MONO,
        size_pt=8.2,
        color=WHITE,
        line_spacing=1.28,
    )

    set_notes(
        slide,
        "All 28 automated Pytest cases pass cleanly on isolated SQLite databases, documented in docs/test_evidence/test_results.md. "
        "We organized 20 explicit post-condition tests—five per use case—covering both happy paths and negative business guards like HTTP 400 duplicate hub names, "
        "active-order archive locks, invalid vouchers, missing rejection reasons, and empty report periods. "
        "At the bottom is our 0.102-second E2E test chaining UC2 -> UC1 -> UC3 -> UC4 for an exact 132,750.00 VND reconciliation."
    )


def build_slide_10_nfrs(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        10,
        "09 / NON-FUNCTIONAL VERIFICATION (MEASURED)",
        "Proving All 5 Non-Functional Requirements with Real Benchmarks",
        "Measured via tests/test_nfrs.py and live telemetry inside Culinary OS v2.0 (docs/test_evidence/test_results.md).",
        accent=COBALT,
        right_tag="5 / 5 NFRs PROVEN",
    )

    nfrs = [
        ("NFR-01", "Checkout Quotation Speed", "Target: p95 < 1,500 ms (200 reqs)", "p95 < 15 ms", "Inline p95 = 6.80 ms (max ~13 ms); 100×+ headroom", CORAL),
        ("NFR-02", "50,000-Order BI Aggregation", "Target: < 3,000 ms @ 50k orders", "154.39 ms", "50,012 orders (30,005 delivered) via 5 composite indexes", COBALT),
        ("NFR-03", "Atomic Confirm & Rollback", "Target: Zero partial order/load drift", "Rollback PASS", "Fault injection raised RuntimeError; both tables reverted", EMERALD),
        ("NFR-04", "Kitchen PII Data Privacy", "Target: 0 raw PII leaks in UC3 API", "0 PII Leaks", "Full audit of queue & detail JSON vs raw SQLite PII", INDIGO),
        ("NFR-05", "Exact Financial Reconciliation", "Target: Decimal VND 0.00 tolerance", "VND 0.00 Delta", "Verified across seed & 50k DB (net VND 4,505,785,000.00)", TEAL),
    ]

    ny = 1.38
    for code, title, target, metric, detail, col in nfrs:
        add_card(slide, 0.55, ny, 7.35, 0.98, fill_color=WHITE, border_color=BORDER, accent_left=col)
        add_pill(slide, 0.72, ny + 0.14, 0.88, 0.25, code, fill_color=col, text_color=WHITE, size_pt=8.0, font_name=FONT_MONO)
        add_textbox(slide, 1.70, ny + 0.12, 3.85, 0.28, title, font_name=FONT_DISPLAY, size_pt=11.0, bold=True, color=TEXT_DARK)
        add_textbox(slide, 1.70, ny + 0.41, 3.85, 0.22, target, font_name=FONT_BODY, size_pt=8.2, color=TEXT_MUTED)
        add_textbox(slide, 1.70, ny + 0.64, 3.88, 0.24, detail, font_name=FONT_BODY, size_pt=7.9, color=TEXT_BODY)

        # Right measured badge inside NFR row
        add_card(slide, 5.68, ny + 0.14, 2.04, 0.70, fill_color=NAVY, border_color=col, radius=0.08)
        add_textbox(slide, 5.74, ny + 0.20, 1.92, 0.34, metric, font_name=FONT_DISPLAY, size_pt=12.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, 5.74, ny + 0.54, 1.92, 0.20, "VERIFIED PASS", font_name=FONT_MONO, size_pt=7.2, bold=True, color=EMERALD, align=PP_ALIGN.CENTER)
        ny += 1.12

    # Right Side: Live UC4 Executive BI Proof Screenshot
    add_card(slide, 8.12, 1.38, 4.66, 5.50, fill_color=NAVY, border_color=NAVY, accent_top=EMERALD)
    add_textbox(slide, 8.32, 1.52, 4.26, 0.24, "LIVE TELEMETRY IN EXECUTIVE BI (UC4)", font_name=FONT_BODY, size_pt=8.2, bold=True, color=EMERALD)
    add_image_fit(
        slide,
        "docs/demo_screenshots/04_live_uc4_executive_bi.png",
        8.28,
        1.82,
        4.34,
        2.85,
        pad=0.04,
        frame_fill=WHITE,
        frame_border=BORDER_DARK,
    )
    add_rich_paragraphs(
        slide,
        8.32,
        4.82,
        4.26,
        1.92,
        [
            ("• Real-Time NFR Strip: ", "Every UC4 report displays live query_latency_ms (< 6 ms on seed, 154.39 ms @ 50k) & reconciliation_delta: VND 0.00.", WHITE),
            ("• Reproducible Benchmark: ", "pytest -v runs all 28 assertions & 5 NFR checks in ~5.3s (200-req p95=6.80 ms, 50k=154.39 ms).", SKY),
            ("• Audit Evidence: ", "Saved to docs/test_evidence/pytest_output.txt & test_results.csv.", CORAL_LIGHT),
        ],
        default_size=8.6,
        default_color=TEXT_ON_DARK,
        space_after_pt=5.5,
    )

    set_notes(
        slide,
        "Slide 10 proves all five Non-Functional Requirements with measured empirical results rather than claims. "
        "NFR-01 measures 200 sequential quotation requests well under the 1,500 ms SLA. "
        "NFR-02 seeds 50,000 synthetic orders (50,012 total) and completes full BI aggregation in ~154 milliseconds. "
        "NFR-03 injects a runtime fault mid-transaction during Confirm Order and verifies clean rollback. "
        "NFR-04 confirms zero raw PII leaks across all UC3 endpoints, and NFR-05 proves VND 0.00 reconciliation delta even across 4.5 billion VND in 50k test orders."
    )


def build_slide_11_deployment(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        11,
        "10 / DEPLOYMENT PLAN & REPRODUCIBILITY",
        "3-Step Local Deployment, WAL Self-Init & GitHub Release v1.0",
        "Zero external DB setup required — FastAPI lifespan bootstraps SQLite WAL + schema + seed data automatically on first launch.",
        accent=TEAL,
        right_tag="RELEASE v1.0 • /docs",
    )

    # Left Column: 3-Step Deployment Guide
    deploy_steps = [
        ("1", "Create Virtual Environment", "python3 -m venv .venv && source .venv/bin/activate", "Isolated Python 3.12+ / 3.14 runtime in project root.", CORAL),
        ("2", "Install Pinned Stack", "pip install -r requirements.txt", "FastAPI, Uvicorn, Pydantic v2, ReportLab (PDF), Pytest, httpx.", COBALT),
        ("3", "Launch & Auto-Seed SQLite", "uvicorn src.main:app --reload", "Auto-executes 02_create_tables.sql & 03_sample_data.sql with WAL + FK=ON.", TEAL),
    ]
    dy = 1.38
    for num, title, cmd, note, col in deploy_steps:
        add_card(slide, 0.55, dy, 5.75, 1.18, fill_color=WHITE, border_color=BORDER, accent_left=col)
        add_pill(slide, 0.75, dy + 0.14, 0.34, 0.34, num, fill_color=col, text_color=WHITE, size_pt=10.5)
        add_textbox(slide, 1.18, dy + 0.14, 4.9, 0.28, title, font_name=FONT_DISPLAY, size_pt=11.5, bold=True, color=TEXT_DARK)
        add_card(slide, 0.75, dy + 0.50, 5.36, 0.34, fill_color=NAVY, border_color=NAVY, radius=0.08)
        add_textbox(slide, 0.85, dy + 0.53, 5.16, 0.28, cmd, font_name=FONT_MONO, size_pt=8.8, bold=True, color=TEAL_SOFT)
        add_textbox(slide, 0.75, dy + 0.88, 5.36, 0.24, note, font_name=FONT_BODY, size_pt=8.2, color=TEXT_MUTED)
        dy += 1.32

    # Bottom Left: Repo & Ops Features Card
    add_card(slide, 0.55, 5.34, 5.75, 1.54, fill_color=NAVY, border_color=NAVY, accent_top=EMERALD)
    add_textbox(slide, 0.76, 5.48, 5.3, 0.24, "REPRODUCIBLE DELIVERY & OPS ENDPOINTS", font_name=FONT_BODY, size_pt=8.2, bold=True, color=EMERALD)
    add_rich_paragraphs(
        slide,
        0.76,
        5.76,
        5.3,
        1.04,
        [
            ("• GitHub Release v1.0: ", "github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1 (16 meaningful commits by 522H0032).", WHITE),
            ("• 1-Click Reset Demo DB: ", "POST /api/demo/reset restores clean 4 hubs + 12 seed orders & clears UC4 report cache.", SKY),
            ("• Health & Verification: ", "GET /api/health confirms DB path; pytest -v runs full isolated regression suite.", CORAL_LIGHT),
        ],
        default_size=8.4,
        default_color=TEXT_ON_DARK,
        space_after_pt=3.5,
    )

    # Right Side: Swagger UI Screenshot
    add_card(slide, 6.52, 1.38, 6.26, 5.50, fill_color=WHITE, border_color=BORDER, accent_top=COBALT)
    add_textbox(slide, 6.72, 1.50, 5.86, 0.26, "OPENAPI 3.1 SWAGGER CONSOLE (http://127.0.0.1:8000/docs)", font_name=FONT_BODY, size_pt=8.4, bold=True, color=COBALT)
    add_image_fit(
        slide,
        "docs/demo_screenshots/05_live_swagger_api_docs.png",
        6.68,
        1.82,
        5.94,
        4.10,
        pad=0.05,
        frame_fill=CANVAS,
        frame_border=BORDER,
    )
    add_textbox(
        slide,
        6.72,
        6.04,
        5.86,
        0.70,
        (
            "26 REST paths (27 HTTP operations) grouped by Reference Catalogue, UC1 Place Order, "
            "UC2 Manage Hubs, UC3 Kitchen Decision, UC4 Management Reports, and System Health/Reset."
        ),
        font_name=FONT_BODY,
        size_pt=8.8,
        color=TEXT_BODY,
        line_spacing=1.18,
    )

    set_notes(
        slide,
        "Deploying and running SaigonBite OFDH locally takes three commands and under 30 seconds. "
        "On startup, DatabaseManager.ensure_initialized() automatically runs our DDL and HCMC seed scripts in SQLite WAL mode with foreign keys enabled. "
        "We also expose a 1-click Reset Demo DB endpoint and full OpenAPI 3.1 Swagger docs at /docs, tagged as Release v1.0 on GitHub with 16+ meaningful commits."
    )


def build_slide_12_burndown(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        12,
        "11 / SPRINT 1 & 2 BURNDOWN & VELOCITY",
        "Sprint 2 Execution Burndown & Engineering Velocity (Iterations 5–6)",
        "100% of planned Sprint 2 tasks done (64h -> 0h; 21/21 story points), following Sprint 1 (40h -> 0h; 18/18 pts).",
        accent=CORAL,
        right_tag="100% DONE • 17+ COMMITS",
    )

    # Left Card with Native PowerPoint Line Chart (matches Workbook Burndown!E5:G14)
    add_card(slide, 0.55, 1.38, 7.55, 5.50, fill_color=WHITE, border_color=BORDER, accent_top=CORAL)
    add_textbox(
        slide,
        0.78,
        1.52,
        7.1,
        0.28,
        "Sprint 2 Effort Burndown in Hours (17 Nov – 30 Nov 2026 | Workbook Sync)",
        font_name=FONT_DISPLAY,
        size_pt=11.5,
        bold=True,
        color=TEXT_DARK,
    )
    add_textbox(
        slide,
        0.78,
        1.80,
        7.1,
        0.22,
        "Sprint 2: 64 hrs / 21 story pts burned to 0  (Sprint 1 recap: 40 hrs / 18 pts burned to 0)",
        font_name=FONT_BODY,
        size_pt=8.4,
        color=TEXT_MUTED,
    )

    chart_data = CategoryChartData()
    chart_data.categories = [
        "17 Nov\nStart",
        "18 Nov\nSQL",
        "21 Nov\nUC1/UC2",
        "22 Nov\nUC3",
        "24 Nov\nUC4/UI",
        "26 Nov\nFigma/UML",
        "27 Nov\nTests/QA",
        "29 Nov\nPackage",
    ]
    chart_data.add_series("Ideal Burndown (hrs)", (64, 54.9, 45.7, 36.6, 27.4, 18.3, 9.1, 0))
    chart_data.add_series("Actual Remaining (hrs)", (64, 59, 42, 36, 24, 14, 8, 0))

    chart_frame = slide.shapes.add_chart(
        XL_CHART_TYPE.LINE_MARKERS,
        Inches(0.75),
        Inches(2.12),
        Inches(7.15),
        Inches(4.52),
        chart_data,
    )
    chart = chart_frame.chart
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.legend.font.name = FONT_BODY
    chart.legend.font.size = Pt(9.0)

    plot = chart.plots[0]
    plot.has_data_labels = True
    data_labels = plot.data_labels
    data_labels.font.name = FONT_MONO
    data_labels.font.size = Pt(8.0)
    data_labels.font.bold = True

    # Style Ideal Series (index 0): Dashed Slate
    s_ideal = chart.series[0]
    s_ideal.format.line.color.rgb = TEXT_MUTED
    s_ideal.format.line.width = Pt(2.0)
    s_ideal.format.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    s_ideal.marker.size = 5
    s_ideal.data_labels.show_value = False

    # Style Actual Series (index 1): Bold Vermilion Coral
    s_actual = chart.series[1]
    s_actual.format.line.color.rgb = CORAL
    s_actual.format.line.width = Pt(3.25)
    s_actual.marker.size = 8
    s_actual.marker.format.fill.solid()
    s_actual.marker.format.fill.fore_color.rgb = CORAL
    s_actual.marker.format.line.color.rgb = WHITE
    s_actual.data_labels.show_value = True
    s_actual.data_labels.font.color.rgb = NAVY

    cat_axis = chart.category_axis
    cat_axis.tick_labels.font.name = FONT_BODY
    cat_axis.tick_labels.font.size = Pt(8.0)
    cat_axis.tick_labels.font.color.rgb = TEXT_BODY
    cat_axis.major_tick_mark = XL_TICK_MARK.NONE

    val_axis = chart.value_axis
    val_axis.maximum_scale = 70
    val_axis.minimum_scale = 0
    val_axis.major_unit = 16
    val_axis.tick_labels.font.name = FONT_MONO
    val_axis.tick_labels.font.size = Pt(8.0)
    val_axis.tick_labels.font.color.rgb = TEXT_MUTED
    val_axis.has_major_gridlines = True
    val_axis.major_gridlines.format.line.color.rgb = BORDER

    # Right Side: Velocity Metrics & Commit Milestones
    stats = [
        ("21 / 21", "Sprint 2 Pts (S1: 18/18)", TEAL, 8.32, 1.38),
        ("64 / 64h", "Sprint 2 Effort (S1: 40h)", CORAL, 10.62, 1.38),
        ("28 / 28", "Tests & 5 NFRs Passing", EMERALD, 8.32, 2.52),
        ("17+", "Commits (522H0032 · v1.0)", COBALT, 10.62, 2.52),
    ]
    for val, lbl, col, sx, sy in stats:
        add_card(slide, sx, sy, 2.16, 1.00, fill_color=WHITE, border_color=BORDER, accent_top=col)
        add_textbox(slide, sx + 0.14, sy + 0.16, 1.88, 0.42, val, font_name=FONT_DISPLAY, size_pt=19.0, bold=True, color=col)
        add_textbox(slide, sx + 0.14, sy + 0.62, 1.88, 0.30, lbl, font_name=FONT_BODY, size_pt=8.0, color=TEXT_BODY)

    add_card(slide, 8.32, 3.68, 4.46, 3.20, fill_color=NAVY, border_color=NAVY, accent_left=TEAL)
    add_textbox(slide, 8.54, 3.82, 4.05, 0.26, "SPRINT 1 BASELINE & WAVE EXECUTION", font_name=FONT_BODY, size_pt=8.5, bold=True, color=TEAL_SOFT)
    add_rich_paragraphs(
        slide,
        8.54,
        4.14,
        4.05,
        2.62,
        [
            ("Sprint 1 (40h / 18 pts Done): ", "Part 1 Vision + Part 2 BRS/SRS Models (8 tasks T001–T008 -> 0h remaining).", TEAL_SOFT),
            ("Wave 1 • Foundation: ", "11-table SQL DDL & seed data, domain entities, Pydantic DTOs, CONTRACTS.md.", WHITE),
            ("Wave 2 • 4-UC Core & UI: ", "UC2/UC1/UC3/UC4 backend, FastAPI + Culinary OS v2.0 + Figma 3-page kit.", SKY),
            ("Wave 3–4 & 5-Agent Audit: ", "28 pytest / 5 NFRs, UML Figs 4.1–4.7, QA polish, Report, Slides & tag v1.0.", CORAL_LIGHT),
        ],
        default_size=8.3,
        default_color=TEXT_ON_DARK,
        space_after_pt=5.5,
        line_spacing=1.15,
    )

    set_notes(
        slide,
        "Slide 12 tracks our burndown in exact parity with TeamA1_RAD_Team_Workbook.xlsx: Sprint 2 burned 64 estimated hours across 12 tasks "
        "(21 story points: US-02, US-03, US-05, US-08, US-09) cleanly down to zero ahead of review, building on Sprint 1's 40 hours and 18 story points. "
        "All 28 pytest assertions and 17+ commits by student ID 522H0032 are verified on tag v1.0."
    )


def build_slide_13_retrospective(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        13,
        "12 / RETROSPECTIVE & SPRINT 3 ROADMAP",
        "What Worked, What Improved & Plan to Final Submission (07 Dec)",
        "Closing Sprint 2 cleanly while scoping Sprint 3 deliverables for full 100-mark RAD submission readiness.",
        accent=TEAL,
        right_tag="ROADMAP → 07 DEC 2026",
    )

    cols = [
        (
            "WHAT WORKED WELL",
            "Strengths to Keep",
            TEAL,
            [
                ("• Frozen Wave 1 Contracts: ", "docs/CONTRACTS.md kept SQL, Python DTOs, JS SPA & PlantUML models in 100% sync."),
                ("• Disciplined DR-01..DR-06: ", "Every schema/method evolution from Part 2 is explicitly logged and justified."),
                ("• Multi-Persona UX + Reset: ", "Consumer Warm, Obsidian KDS, Bento BI & 1-click Reset Demo DB simplify testing and live demos."),
            ],
            0.55,
        ),
        (
            "WHAT IMPROVED",
            "Issues Caught & Fixed",
            CORAL,
            [
                ("• UC4 Cache Invalidation: ", "Fixed /api/demo/reset to clear cached ReportController state so repeated demos stay clean (bb4b9e9)."),
                ("• Monetary Integer Scaling: ", "Standardized Decimal(0.01) / xu arithmetic across DAOs & reports for VND 0.00 tolerance."),
                ("• Clean Team A1 Branding: ", "Removed legacy template artifacts and isolated test DB fixtures for zero cross-test pollution."),
            ],
            4.72,
        ),
        (
            "SPRINT 3 PLAN (FINAL)",
            "Target: 07 Dec 2026",
            COBALT,
            [
                ("• Sync Part 2 Figures: ", "Incorporate today's lecturer feedback into Sections I–III diagrams & traceability tables."),
                ("• Exec Summary & Conclusions: ", "Complete final TeamA1_BRS_SRS_for_SaigonBite.docx + MarkingSheet self-assessment."),
                ("• 15-Min Final Video + Script: ", "Record complete narration & live E2E walkthrough + word-for-word transcript."),
            ],
            8.89,
        ),
    ]

    for tag, sub, col, bullets, sx in cols:
        add_card(slide, sx, 1.38, 3.89, 4.10, fill_color=WHITE, border_color=BORDER, accent_top=col)
        add_textbox(slide, sx + 0.18, 1.56, 3.53, 0.24, tag, font_name=FONT_BODY, size_pt=8.4, bold=True, color=col)
        add_textbox(slide, sx + 0.18, 1.82, 3.53, 0.30, sub, font_name=FONT_DISPLAY, size_pt=13.0, bold=True, color=TEXT_DARK)
        add_rect(slide, sx + 0.18, 2.18, 3.53, 0.015, fill_color=BORDER)
        add_rich_paragraphs(slide, sx + 0.18, 2.32, 3.53, 3.00, bullets, default_size=8.8, space_after_pt=8.0, line_spacing=1.2)

    # Bottom Milestone Timeline Strip
    add_card(slide, 0.55, 5.66, 12.23, 1.22, fill_color=NAVY, border_color=NAVY)
    add_textbox(slide, 0.78, 5.76, 4.0, 0.22, "PROJECT DELIVERY TIMELINE", font_name=FONT_BODY, size_pt=8.0, bold=True, color=TEXT_DIM_DARK)

    milestones = [
        ("17–24 NOV", "Iteration 5: SQL + 4-Layer Core", TEAL, True),
        ("25–29 NOV", "Iteration 6: UI + UML + Tests + Rpt", EMERALD, True),
        ("30 NOV (7 AM)", "Part 3 / Sprint 2 Offline Review", CORAL, True),
        ("07 DEC 2026", "Final Submission + 15m Video", COBALT, False),
    ]
    mx = 0.78
    for date_lbl, desc, col, done in milestones:
        add_card(slide, mx, 6.04, 2.78, 0.70, fill_color=NAVY_ELEV, border_color=col, radius=0.06)
        status_txt = "✓ " if done else "→ "
        add_textbox(slide, mx + 0.12, 6.10, 2.54, 0.22, f"{status_txt}{date_lbl}", font_name=FONT_MONO, size_pt=8.5, bold=True, color=col)
        add_textbox(slide, mx + 0.12, 6.34, 2.54, 0.34, desc, font_name=FONT_BODY, size_pt=8.2, color=WHITE)
        mx += 2.98

    set_notes(
        slide,
        "To wrap up our Sprint 2 retrospective: freezing contracts early in Wave 1 was our highest-leverage engineering decision, "
        "while fixing UC4 cache resets and enforcing integer-scaled Decimal arithmetic eliminated edge-case bugs. "
        "Over the next week until December 7th, Sprint 3 will incorporate any feedback from today's review back into Part 2 Sections I–III, "
        "finalize our Executive Summary, Conclusions, and MarkingSheet self-audit, and record the 15-minute final submission video with full transcript."
    )


def build_slide_14_thank_you(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, NAVY)

    add_rect(slide, 0.0, 0.0, 0.14, SLIDE_H, fill_color=TEAL)
    add_rect(slide, 7.20, 0.0, SLIDE_W - 7.20, SLIDE_H, fill_color=OBSIDIAN)
    add_rect(slide, 7.20, 0.0, 0.02, SLIDE_H, fill_color=BORDER_DARK)

    # Left Hero
    add_textbox(slide, 0.80, 0.82, 5.5, 0.28, "SAIGONBITE OFDH  /  TEAM A1", font_name=FONT_BODY, size_pt=10.0, bold=True, color=CORAL_LIGHT)
    add_textbox(slide, 0.76, 1.56, 6.0, 0.95, "Thank you.", font_name=FONT_DISPLAY, size_pt=46.0, bold=True, color=WHITE)
    add_textbox(slide, 0.80, 2.66, 5.8, 0.48, "Questions & Live System Discussion", font_name=FONT_BODY, size_pt=17.5, color=TEXT_ON_DARK)

    # 4 Summary Pills
    summary_pills = [
        ("UC1–UC4 Live", CORAL),
        ("11 SQL Tables", TEAL),
        ("28 / 28 Pytest PASS", EMERALD),
        ("5 / 5 NFRs Proven", COBALT),
    ]
    px = 0.80
    for lbl, col in summary_pills:
        add_pill(slide, px, 3.44, 1.44, 0.30, lbl, fill_color=NAVY_ELEV, text_color=WHITE, border_color=col, size_pt=8.0)
        px += 1.54

    add_card(slide, 0.80, 4.95, 5.75, 1.45, fill_color=NAVY_ELEV, border_color=BORDER_DARK, accent_left=TEAL)
    add_textbox(slide, 1.02, 5.10, 5.3, 0.24, "PRESENTER & REPOSITORY OWNER", font_name=FONT_BODY, size_pt=8.2, bold=True, color=TEAL_SOFT)
    add_textbox(slide, 1.02, 5.38, 5.3, 0.36, "Le Trung Hung  •  522H0032  •  Team A1", font_name=FONT_DISPLAY, size_pt=15.0, bold=True, color=WHITE)
    add_textbox(slide, 1.02, 5.82, 5.3, 0.42, "Requirements Analysis & Design (RAD) • Semester 01 (2026–2027)\nPart 3 / Sprint 2 Review • 30 November 2026", font_name=FONT_BODY, size_pt=9.2, color=TEXT_ON_DARK)

    # Right Links Panel
    add_textbox(slide, 7.65, 1.15, 5.0, 0.28, "KEY ARTIFACTS & LIVE LINKS", font_name=FONT_BODY, size_pt=9.0, bold=True, color=TEXT_DIM_DARK)

    links = [
        ("LIVE WEB APP & SWAGGER API", "http://127.0.0.1:8000\nhttp://127.0.0.1:8000/docs", CORAL),
        ("GITHUB REPOSITORY (RELEASE v1.0)", "https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1", TEAL),
        ("FIGMA INTERACTIVE PROTOTYPE", "https://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH?page-id=2%3A3&node-id=3-3", COBALT),
        ("TEST EVIDENCE & DEMO SCRIPT", "docs/test_evidence/test_results.md\ndocs/PART3_DEMO_SCRIPT.md", AMBER),
    ]
    ly = 1.62
    for hdr, url_txt, col in links:
        add_card(slide, 7.65, ly, 5.08, 1.12, fill_color=KDS_CARD, border_color=BORDER_DARK, accent_left=col)
        add_textbox(slide, 7.86, ly + 0.12, 4.70, 0.24, hdr, font_name=FONT_BODY, size_pt=8.2, bold=True, color=col)
        add_textbox(slide, 7.86, ly + 0.40, 4.70, 0.60, url_txt, font_name=FONT_MONO, size_pt=8.4, color=WHITE, line_spacing=1.22)
        ly += 1.28

    set_notes(
        slide,
        "Thank you for your attention. All code, SQL scripts, PlantUML models, 28 automated tests, Figma prototypes, "
        "and live demo endpoints are ready for inspection. I am happy to take any questions or re-run any scenario live on the platform."
    )


def build_deck() -> Path:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)

    builders = [
        build_slide_01_cover,
        build_slide_02_goal_dr,
        build_slide_03_demo_roadmap,
        build_slide_04_architecture,
        build_slide_05_erd,
        build_slide_06_sequences,
        build_slide_07_figma_progression,
        build_slide_08_ssd_ui_live,
        build_slide_09_testing_t20,
        build_slide_10_nfrs,
        build_slide_11_deployment,
        build_slide_12_burndown,
        build_slide_13_retrospective,
        build_slide_14_thank_you,
    ]
    for fn in builders:
        fn(prs)

    prs.save(str(OUTPUT_PATH))
    return OUTPUT_PATH


if __name__ == "__main__":
    out = build_deck()
    print(f"Generated presentation: {out} ({out.stat().st_size / 1024:.1f} KB)")
