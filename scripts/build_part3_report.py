"""
Automated Part 3 Report Builder for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Produces BOTH synchronized deliverables from the live repository sources:
1. submission/TeamA1_Part3_Sections_IV_V.docx  (Editable Word doc with Heading 1/2/3 Navigation Pane)
2. submission/TeamA1_BRS_SRS_for_SaigonBite.pdf (Complete merged BRS/SRS/Part 3 PDF with exact 2-pass TOC & hierarchical bookmarks)

Dependencies (installed in .venv):
    python-docx, pypdf, pillow, Pygments, reportlab, Google Chrome headless
"""

from __future__ import annotations

import base64
import html as html_lib
import io
import os
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Iterable

import docx
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Mm, Pt, RGBColor
from PIL import Image
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer, SqlLexer
from pypdf import Transformation
from pypdf.annotations import Link
import pypdf
from reportlab.lib import colors as rl_colors
from reportlab.lib.styles import ParagraphStyle as rl_ParagraphStyle
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import Paragraph as rl_Paragraph, Table as rl_Table, TableStyle as rl_TableStyle

# ============================================================================
# PATHS & CONSTANTS
# ============================================================================
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SUBMISSION_DIR = PROJECT_ROOT / "submission"
DOCX_OUT = SUBMISSION_DIR / "TeamA1_Part3_Sections_IV_V.docx"
PDF_OUT = SUBMISSION_DIR / "TeamA1_BRS_SRS_for_SaigonBite.pdf"
CONTRIB_PDF_OUT = SUBMISSION_DIR / "TeamA1_Contribution_Statement.pdf"

PART2_PDF_PATH = Path("/Users/hung123/Downloads/TeamA1_BRS_SRS_for_SaigonBite.pdf.pdf")
CHROME_BIN = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

TEAM_LABEL = "Team A1 (formerly Team F12 in Part 2; repository: SaigonBite-OFDH-TeamA1)"
AUTHOR_LABEL = "Le Trung Hung (522H0032)"
REPO_URL = "https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1"
RELEASE_TAG_URL = f"{REPO_URL}/releases/tag/v2.0"
FIGMA_DESIGN_URL = "https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH"
FIGMA_PROTO_URL = (
    "https://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH"
    "?page-id=2%3A3&node-id=3-3&starting-point-node-id=3%3A3"
)

FOOTER_PREFIX = "SaigonBite OFDH | Team A1 (522H0032) | RAD Sem01_2627"

# Image paths
IMG_PATHS = {
    "fig4_1": PROJECT_ROOT / "models/01_IntegratedSubsystemDCD.png",
    "fig4_2": PROJECT_ROOT / "models/02_PackageDiagram.png",
    "fig4_3": PROJECT_ROOT / "models/03_DatabaseERD.png",
    "fig4_4": PROJECT_ROOT / "UC1_PlaceOrder/UC1_ModifiedSequence.png",
    "fig4_5": PROJECT_ROOT / "UC2_ManageHubs/UC2_ModifiedSequence.png",
    "fig4_6": PROJECT_ROOT / "UC3_KitchenOrder/UC3_ModifiedSequence.png",
    "fig4_7": PROJECT_ROOT / "UC4_ManagementReports/UC4_ModifiedSequence.png",
    "fig4_8": PROJECT_ROOT / "docs/ui_figma/screenshots/01_UC1_LoFi_Sketch.png",
    "fig4_9": PROJECT_ROOT / "docs/ui_figma/screenshots/02_UC1_MidFi_Wireframe.png",
    "fig4_10": PROJECT_ROOT / "docs/ui_figma/screenshots/03_UC1A_HighFi_Consumer.png",
    "fig4_11": PROJECT_ROOT / "docs/ui_figma/screenshots/04_UC3A_HighFi_DarkKDS.png",
    "fig4_12": PROJECT_ROOT / "docs/ui_figma/screenshots/05_UC4A_HighFi_ExecutiveBI.png",
    "fig5_1": PROJECT_ROOT / "docs/demo_screenshots/01_live_uc1_consumer_order.png",
    "fig5_2": PROJECT_ROOT / "docs/demo_screenshots/02_live_uc2_admin_hubs.png",
    "fig5_3": PROJECT_ROOT / "docs/demo_screenshots/03_live_uc3_dark_kds.png",
    "fig5_4": PROJECT_ROOT / "docs/demo_screenshots/04_live_uc4_executive_bi.png",
    "fig5_5": PROJECT_ROOT / "docs/demo_screenshots/05_live_swagger_api_docs.png",
}


# ============================================================================
# SOURCE EXTRACTION & DYNAMIC METRICS HELPERS
# ============================================================================
def read_lines(rel_path: str, start_line: int, end_line: int, with_line_nums: bool = True) -> str:
    """Extract an exact inclusive 1-based line range from a workspace file."""
    path = PROJECT_ROOT / rel_path
    lines = path.read_text(encoding="utf-8").splitlines()
    selected = lines[start_line - 1 : end_line]
    if not with_line_nums:
        return "\n".join(selected)
    width = len(str(end_line))
    return "\n".join(f"{idx:>{width}} | {line}" for idx, line in enumerate(selected, start=start_line))


def compute_layer_metrics() -> tuple[list[tuple[str, str, int, int, str]], int, int]:
    """Compute live file counts and LOC across every architectural layer."""
    groups: list[tuple[str, str, list[Path], str]] = [
        (
            "View (Web UI)",
            "src/view/",
            sorted((PROJECT_ROOT / "src/view").glob("*")),
            "Culinary OS v2.0 SPA (index.html, styles.css, app.js + Leaflet.js + Chart.js)",
        ),
        (
            "API Boundary",
            "src/main.py, src/api/",
            [PROJECT_ROOT / "src/main.py"] + sorted((PROJECT_ROOT / "src/api").glob("*.py")),
            "FastAPI app factory, CORS, lifespan self-seeding, UC1–UC4 REST routers",
        ),
        (
            "Controllers",
            "src/controller/",
            sorted((PROJECT_ROOT / "src/controller").glob("*.py")),
            "OrderController, HubController, KitchenController, ReportController (CSV/PDF)",
        ),
        (
            "DTO Contracts",
            "src/dto/",
            sorted((PROJECT_ROOT / "src/dto").glob("*.py")),
            "Pydantic v2 request/response schemas (QuoteDTO, HubSummaryDTO, KitchenOrderDetailDTO, etc.)",
        ),
        (
            "Domain Model",
            "src/domain/",
            sorted((PROJECT_ROOT / "src/domain").glob("*.py")),
            "Entities (Hub, KitchenCapacity, Order, Voucher, PaymentTransaction, ManagementReport) & Enums",
        ),
        (
            "Data Access (DAOs)",
            "src/dao/",
            sorted((PROJECT_ROOT / "src/dao").glob("*.py")),
            "DatabaseManager (WAL, FK=ON, BEGIN IMMEDIATE) + 6 parameterized SQLite DAOs",
        ),
        (
            "SQL Schema & Seed",
            "sql/",
            sorted((PROJECT_ROOT / "sql").glob("*.sql")),
            "01_create_database.sql, 02_create_tables.sql (11 tables, 5 indexes), 03_sample_data.sql",
        ),
        (
            "Automated Verification",
            "tests/",
            sorted((PROJECT_ROOT / "tests").glob("*.py")),
            "Gate 1, T-01..T-20 Post-conditions, Cross-UC E2E & 5-NFR benchmarks (28 pytest cases)",
        ),
    ]
    rows: list[tuple[str, str, int, int, str]] = []
    total_files = 0
    total_loc = 0
    for name, loc_path, paths, desc in groups:
        valid = [p for p in paths if p.is_file()]
        loc = sum(len(p.read_text(encoding="utf-8").splitlines()) for p in valid)
        rows.append((name, loc_path, len(valid), loc, desc))
        total_files += len(valid)
        total_loc += loc
    return rows, total_files, total_loc


def _strip_md_bold(text: str) -> str:
    """Strip Markdown **bold** wrappers without corrupting repeated masking asterisks (e.g., 090****766, SG****23)."""
    return re.sub(r"(?<!\*)\*\*([^*\n]+?)\*\*(?!\*)", r"\1", text)


def parse_ssd_to_ui_rows() -> list[list[str]]:
    """Parse the 15-row SSD-to-UI Traceability Matrix directly from docs/ui_figma/SSD_TO_UI_MAPPING.md."""
    md = (PROJECT_ROOT / "docs/ui_figma/SSD_TO_UI_MAPPING.md").read_text(encoding="utf-8")
    rows: list[list[str]] = []
    for line in md.splitlines():
        if line.startswith("| **"):
            raw_parts = re.split(r"(?<!\\)\|", line.strip().strip("|"))
            parts = [p.strip().replace("\\|", " | ").replace("`", "") for p in raw_parts]
            if len(parts) == 7 and _strip_md_bold(parts[0]).isdigit():
                cleaned = [_strip_md_bold(cell) for cell in parts]
                rows.append(cleaned)
    assert len(rows) == 15, f"Expected 15 SSD-to-UI rows, got {len(rows)}"
    return rows


def parse_test_evidence() -> tuple[list[list[str]], list[list[str]]]:
    """Parse the 20 Post-Condition rows (T-01..T-20) and 5 NFR rows from docs/test_evidence/test_results.md."""
    md = (PROJECT_ROOT / "docs/test_evidence/test_results.md").read_text(encoding="utf-8")
    t_rows: list[list[str]] = []
    nfr_rows: list[list[str]] = []
    for line in md.splitlines():
        if line.startswith("| T-"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            cleaned = [_strip_md_bold(c).replace("`", "") for c in parts]
            # Columns: Test ID, UC, Post-condition, Input/Steps, Expected, Actual, Verdict, Executed At, Tested By
            t_rows.append(cleaned[:7])
        elif line.startswith("| **NFR-"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            cleaned = [_strip_md_bold(c).replace("`", "") for c in parts]
            nfr_rows.append(cleaned)
    assert len(t_rows) == 20, f"Expected 20 T-rows, got {len(t_rows)}"
    assert len(nfr_rows) == 5, f"Expected 5 NFR rows, got {len(nfr_rows)}"
    return t_rows, nfr_rows


def img_data_uri(path: Path) -> str:
    """Encode PNG as base64 data URI for reliable headless Chrome rendering."""
    raw = path.read_bytes()
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:image/png;base64,{b64}"


# ============================================================================
# SHARED REPORT DATA (SINGLE SOURCE OF TRUTH FOR DOCX & PDF)
# ============================================================================
DR_ROWS: list[list[str]] = [
    [
        "DR-01",
        "PaymentTransaction & PaymentDAO",
        "Present in Domain Model & UC1 Activity; omitted in UC1 DCD (logged as gap in Sec 2.3.5).",
        "Added payment_transactions table, PaymentTransaction entity, and PaymentDAO. Orders + lines + payment transaction are persisted BEFORE gateway authorization so declined ONLINE orders remain in PendingPayment for 10-minute retry.",
    ],
    [
        "DR-02",
        "Local vs. Tourist & Bilingual Catalogue",
        "Modeled in Actor generalization only; absent in UC1 DCD.",
        "Added customer_type (LOCAL/TOURIST), channel validation (VNPAY/MOMO vs VISA/MASTERCARD + CASH), hotel/room fields, bilingual virtual_brands + menu_items + hub_menu_availability, and EN/VI UI toggle.",
    ],
    [
        "DR-03",
        "Haversine Radial Distance",
        "Hub.calculateDistanceKm(String) lacked coordinates.",
        "Updated to calculate_distance_km(delivery_lat, delivery_lng) using GPS Haversine formula with real HCMC Hub coordinates (hubs.latitude, hubs.longitude).",
    ],
    [
        "DR-04",
        "UC2 Lifecycle & Audit Completeness",
        "suspendHub() / activateHub() existed on Hub entity only; not wired in HubController / HubManagementForm.",
        "Wired suspend_hub(hub_id, reason) and activate_hub(hub_id) across all 4 layers plus admin_audit_logs table (matching UC2 Activity Diagram).",
    ],
    [
        "DR-05",
        "Unified Entity Signatures & Fulfilment Loop",
        "KitchenCapacity.incrementLoad() returned void in UC2 vs int in UC3; no live demo path to decrement load or reach Delivered.",
        "Unified all entity signatures in src/domain/entities.py (increment_load() -> int, decrement_load() -> int); added A-06 5-min SLA alert badge (no auto-reject) and Fulfilment Simulator (Delivered/DeliveryFailed) for live end-to-end UC1->UC3->UC4 verification.",
    ],
    [
        "DR-06",
        "Rule A-02 Finalization",
        "Partial-km rounding & discount stacking marked open.",
        "Locked deterministic rules: partial km above 3.0 km rounds up (ceil); Quiet-Kitchen Incentive (5% on subtotal when load <= 30%) applies first, followed by at most 1 Voucher (finalTotal >= 0.00).",
    ],
]

PACKAGE_ROWS: list[list[str]] = [
    [
        "src.view (Presentation / Web UI)",
        "src.api, src.dto (via HTTP JSON)",
        "Direct imports from src.domain or src.dao",
        "Multi-persona SPA (Consumer Warm, Obsidian Dark KDS, Bento Ops) + Leaflet.js 10 km HCMC map + Chart.js KPI visuals.",
    ],
    [
        "src.api (FastAPI Boundary)",
        "src.controller, src.dto",
        "Direct SQLite access or business-rule duplication",
        "REST endpoints (/api/catalog, /api/uc1..uc4, /api/health, /api/demo/reset), HTTP status translation & OpenAPI /docs.",
    ],
    [
        "src.controller (Application Services)",
        "src.domain, src.dto, src.dao",
        "HTTP Request/Response coupling or HTML rendering",
        "Use-case orchestration (OrderController, HubController, KitchenController, ReportController), NFR-03 transactions, NFR-04 masking, CSV/PDF export.",
    ],
    [
        "src.dto (Data Transfer Schemas)",
        "src.domain.enums",
        "src.dao, src.controller, src.api, src.view",
        "Frozen Pydantic v2 data contracts enforcing type safety and Decimal serialization across layers.",
    ],
    [
        "src.domain (Rich Domain Model)",
        "Python stdlib only (zero outward deps)",
        "FastAPI, SQLite, DAOs, Controllers, or View",
        "Pure OOP entities & invariants: Haversine distance, ceil fee, Decimal(0.01) arithmetic (NFR-05), FR-05/FR-09/A-06 rules.",
    ],
    [
        "src.dao (Persistence & Tx Manager)",
        "src.domain, src.dto (MenuItemDTO / AuditDTO), SQLite",
        "src.controller, src.api, src.view",
        "DatabaseManager (WAL, FK=ON, BEGIN IMMEDIATE/COMMIT/ROLLBACK) + parameterized SQLite queries + xu integer scaling (NFR-02/05).",
    ],
]

ERD_MAPPING_ROWS: list[list[str]] = [
    ["1", "Hub", "hubs", "hub_id (PK)", "hub_name UNIQUE, operating_status CHECK", "UC1, UC2, UC3, UC4"],
    ["2", "KitchenCapacity", "kitchen_capacity", "capacity_id (PK)", "hub_id FK UNIQUE -> hubs(hub_id) ON DELETE RESTRICT; busy_threshold <= max_concurrent_orders", "UC1, UC2, UC3, UC4"],
    ["3", "VirtualBrand", "virtual_brands", "brand_id (PK)", "brand_name_vi UNIQUE; bilingual VI/EN metadata", "UC1 (Ref)"],
    ["4", "MenuItem", "menu_items", "menu_item_id (PK)", "brand_id FK -> virtual_brands(brand_id); unit_price NUMERIC(12,2)", "UC1 (Ref)"],
    ["5", "MenuItem x Hub", "hub_menu_availability", "(hub_id, menu_item_id) (PK)", "hub_id FK -> hubs CASCADE; menu_item_id FK -> menu_items CASCADE", "UC1"],
    ["6", "Voucher", "vouchers", "voucher_code (PK)", "discount_amount NUMERIC(12,2), min_order_value NUMERIC(12,2), is_archived", "UC1"],
    ["7", "Order", "orders", "order_id (PK)", "hub_id FK -> hubs RESTRICT; voucher_code FK -> vouchers RESTRICT; NUMERIC(12,2) money", "UC1, UC3, UC4"],
    ["8", "OrderLine", "order_lines", "order_line_id (PK)", "order_id FK -> orders CASCADE; menu_item_id FK -> menu_items RESTRICT; NUMERIC(12,2)", "UC1, UC3"],
    ["9", "PaymentTransaction", "payment_transactions", "transaction_id (PK)", "order_id FK -> orders CASCADE; retry_deadline, gateway_ref (DR-01)", "UC1, UC3"],
    ["10", "ManagementReport", "report_audit_logs", "report_id (PK)", "hub_filter_id FK (nullable) -> hubs RESTRICT; state CHECK Rendered/EmptyDataset/Exported", "UC4"],
    ["11", "AdminAuditLog (Trail)", "admin_audit_logs", "audit_id (PK)", "hub_id FK -> hubs CASCADE; actor_id, action, details (DR-04)", "UC2"],
]

DB_INDEX_ROWS: list[list[str]] = [
    ["idx_orders_created_hub_status", "orders (created_at, hub_id, order_status)", "Supports NFR-02 (< 3.0s across 50,000 rows) half-open date-range aggregation in ReportDAO."],
    ["idx_orders_hub_status_archived", "orders (hub_id, order_status, is_archived)", "Accelerates UC3 active shift kitchen queue lookup per hub excluding archived/draft orders."],
    ["idx_order_lines_order_id", "order_lines (order_id)", "Fast O(1) index join when loading preparation ticket lines for UC1 and UC3."],
    ["idx_payment_tx_order_id", "payment_transactions (order_id)", "Fast lookup of latest PaymentTransaction for DR-01 10-min retry and UC3 RefundPending flagging."],
    ["idx_hubs_status_archived", "hubs (operating_status, is_archived)", "Accelerates UC1 alternative quiet hub search and UC2 status-filtered dashboard queries."],
]

SAMPLE_DATA_ROWS: list[list[str]] = [
    ["hubs & kitchen_capacity", "4 + 4", "Hub Q1 (2/20, 10% Quiet), Hub Q3 (10/20, 50% Active), Hub Q7 (16/20, 80% Busy), Hub TD (0/15, Inactive)."],
    ["virtual_brands & menu_items", "3 + 9", "Pho Saigon Express (3 items), Banh Mi 365 Craft (3 items), GreenBowl Healthy Kitchen (3 items); bilingual VI/EN."],
    ["hub_menu_availability", "36", "4 hubs x 9 items; Item #9 (Fresh Orange & Carrot Cold-Press) set Out of Stock (0) at Hub Q1 for UC1 stock guard."],
    ["vouchers", "4", "SAIGON10 (-10k, min 50k), TOURIST20 (-20k, min 120k), OLD2025 (expired), ARCHIVED50 (archived)."],
    ["orders & order_lines", "12 + 18", "#1001–#1005 Delivered (785,000.00 VND net), #1006–#1008 PendingKitchen, #1009 Preparing, #1010 Rejected, #1011 DeliveryFailed, #1012 PendingPayment."],
    ["payment_transactions", "12", "1:1 initial transaction per seed order covering Pending, Confirmed, Failed (+10m retry_deadline), and RefundPending."],
    ["admin_audit_logs", "4", "Initial CREATE_HUB records for Hubs #1–#3 and SUSPEND_HUB maintenance record for Hub #4 (ADMIN-522H0032)."],
]

E2E_STEP_ROWS: list[list[str]] = [
    [
        "1. UC2 Admin CRUD",
        "POST /api/uc2/hubs",
        "Register 'SaigonBite Hub E2E - Sala' in Thu Duc (max=12, busy=9, quiet=5%).",
        "Hub persisted with operating_status='Active', active_orders_count=0, is_quiet_kitchen=True, CREATE_HUB logged.",
    ],
    [
        "2. UC1 Quotation",
        "POST /api/uc1/quotations",
        "TOURIST guest ('David Miller', CA7788991) orders 1x Salmon Poke Bowl (110k) + 1x Iced Milk Coffee (35k).",
        "Subtotal=145,000.00 VND; distance < 3.0 km -> fee=15,000.00 VND; 5% Quiet discount=7,250.00 VND.",
    ],
    [
        "3. UC1 Voucher",
        "POST /api/uc1/orders/{id}/voucher",
        "Apply promotional voucher code 'TOURIST20' (-20,000.00 VND, min 120,000.00 VND).",
        "voucher_discount=20,000.00; total discount=27,250.00; exact final_total = 132,750.00 VND.",
    ],
    [
        "4. UC1 Submit (DR-01)",
        "POST /api/uc1/orders/{id}/submit",
        "Submit ONLINE / VISA with gateway APPROVED.",
        "Address locked (is_address_locked=True); payment_status='Confirmed'; order_status='PendingKitchen'; PaymentTransaction persisted.",
    ],
    [
        "5. UC3 PII Mask & Confirm",
        "GET /details & POST /confirm",
        "Kitchen Staff inspects order details, then clicks Confirm (Atomic +1).",
        "Masked PII ('D*** M***', 'CA****91', '[Masked Street] — Thu Duc'); raw PII absent; order='Preparing'; Hub load 0 -> 1.",
    ],
    [
        "6. Fulfilment Loop (DR-05)",
        "POST /simulate-fulfilment?outcome=DELIVERED",
        "Advance order from Preparing to Delivered via Demo Fulfilment Simulator.",
        "order_status='Delivered', delivered_at stamped; Hub active_orders_count decremented 1 -> 0.",
    ],
    [
        "7. UC4 BI & Export",
        "POST /api/uc4/reports & GET /export",
        "Generate COMPREHENSIVE report filtered to new Hub; export CSV & PDF.",
        "delivered=1, net_sales_amount=132,750.00 VND, reconciliation_delta=0.00 VND; valid UTF-8 BOM CSV & %PDF- PDF.",
    ],
]

SUBSYSTEM_CLASS_ROWS: list[list[str]] = [
    ["View (Web UI)", "OrderPlacementForm, HubManagementForm, KitchenOrderQueueForm, ReportDashboardForm", "src/view/app.js, index.html", "UC1, UC2, UC3, UC4"],
    ["API Boundary", "uc1_routes, uc2_routes, uc3_routes, uc4_routes, create_app", "src/api/*.py, src/main.py", "UC1, UC2, UC3, UC4"],
    ["Controller", "OrderController, HubController, KitchenController, ReportController", "src/controller/*.py", "UC1, UC2, UC3, UC4"],
    ["DTO Schemas", "QuoteRequestDTO, QuoteDTO, OrderConfirmationDTO, HubSummaryDTO, KitchenOrderDetailDTO, ManagementReportDTO", "src/dto/schemas.py", "UC1–UC4 Contracts"],
    ["Domain Entities", "Hub, KitchenCapacity, VirtualBrand, MenuItem, Voucher, Order, OrderLine, PaymentTransaction, ManagementReport", "src/domain/entities.py, enums.py", "UC1–UC4 Invariants"],
    ["Data Access", "DatabaseManager, OrderDAO, VoucherDAO, PaymentDAO, HubDAO, KitchenDAO, ReportDAO", "src/dao/*.py", "SQLite Persistence"],
]

DEPLOYMENT_CMD_ROWS: list[list[str]] = [
    ["1. Virtual Environment", "python3 -m venv .venv && source .venv/bin/activate", "Create & activate isolated Python 3.11+ environment (verified on Python 3.14.6)."],
    ["2. Install Packages", "pip install -r requirements.txt", "Installs FastAPI, Uvicorn, Pydantic v2, ReportLab, pytest, and httpx."],
    ["3. Run Verification", ".venv/bin/pytest -v", "Executes all 28 automated tests across isolated temp SQLite DBs (5.34s)."],
    ["4. Start Server", "uvicorn src.main:app --host 127.0.0.1 --port 8000", "Starts API + Culinary OS Web UI; lifespan auto-seeds data/saigonbite_ofdh.db."],
]

DEMO_WALKTHROUGH_ROWS: list[list[str]] = [
    ["Step 1 (UC1 Consumer)", "http://127.0.0.1:8000/ (UC1 tab)", "Select Foreign Tourist, test Cu Chi OUT_OF_RADIUS & Busy Hub #3 HUB_OVERLOADED -> 1-click switch to Hub Q1 (Quiet -5%), apply TOURIST20, submit ONLINE VISA card & inspect #1012 Retry Queue."],
    ["Step 2 (UC2 Admin)", "UC2 Admin Hubs tab", "Inspect 4 HCMC Hubs with 20-slot SegmentedLoadMeter (30% Quiet / 80% Busy), attempt Archive on Hub Q1 (blocked 400 ACTIVE_ORDERS_EXIST), create/suspend/activate Hub, review Admin Change Audit Log."],
    ["Step 3 (UC3 Dark KDS)", "UC3 Kitchen Queue tab", "Select Hub #1 in Obsidian Dark KDS, inspect #1006 (A-06 SLA > 5m alert without auto-reject; NFR-04 masked PII), confirm #1013/#1006 (atomic load +1), reject #1007 (RefundPending), advance via Mark Delivered (-1 load)."],
    ["Step 4 (UC4 Executive BI)", "UC4 Manager Reports tab", "Generate COMPREHENSIVE report (932,000.00 VND after demo delivery / 785,000.00 VND seed, Delta VND 0.00), view Chart.js charts, test EmptyDataset (2025-01-01..02), download UTF-8 BOM CSV & ReportLab PDF."],
    ["Step 5 (Swagger OpenAPI)", "http://127.0.0.1:8000/docs", "Inspect all 26 REST paths (27 HTTP operations across GET/POST/PUT) grouped by Reference Catalogue and UC1–UC4, plus /api/health and /api/demo/reset."],
]

FR_NFR_TRACEABILITY_ROWS: list[list[str]] = [
    ["FR-01..FR-04", "UC1 Checkout & Routing", "OrderController, Order, Hub, OrderDAO", "T-01, T-02, T-03, E2E", "PASS"],
    ["FR-05, A-02", "Single Voucher & Quiet-5% Math", "Voucher, Order.apply_discount(), VoucherDAO", "T-01, T-04, E2E", "PASS"],
    ["DR-01, FR-06", "Address Lock & 10m PendingPayment Retry", "PaymentTransaction, PaymentDAO, retry_online_payment", "T-01, T-02, T-05", "PASS"],
    ["FR-07..FR-09", "Hub CRUD, Thresholds & Archive Guard", "HubController, Hub, KitchenCapacity, HubDAO", "T-06..T-10, E2E", "PASS"],
    ["FR-10..FR-12, A-06", "KDS Queue, Atomic Confirm, Reject & Soft-Archive", "KitchenController, KitchenDAO, Order", "T-11..T-15, E2E", "PASS"],
    ["FR-13, NFR-02/05", "Manager BI Reports, EmptyDataset & CSV/PDF", "ReportController, ManagementReport, ReportDAO", "T-16..T-20, E2E", "PASS"],
    ["NFR-01..NFR-05", "Latency, 50k Scale, Rollback, PII Mask, Decimal", "DatabaseManager, _mask_*, ReportDAO (xu)", "test_nfrs.py (5/5)", "PASS"],
]

SPRINT_SUMMARY_ROWS: list[list[str]] = [
    ["Sprint 1 (21 Oct – 16 Nov)", "US-01,04,06,07 (18/18 pts)", "T001–T008 (40h → 0h)", "Part 1 Vision + Part 2 BRS/SRS Secs I–III & 3-Layer UML", "100% Done"],
    ["Sprint 2 (17 Nov – 30 Nov)", "US-02,03,05,08,09 (21/21 pts)", "T009–T020 (64h → 0h)", "11-table SQL, 4-layer FastAPI, Storefront v3.1, Figma, UML, 28 Tests, Tag v1.0", "100% Done"],
    ["Sprint 3 (01 Dec – 07 Dec)", "US-10 (5/5 pts)", "T021–T022 (8h → 0h)", "Final Executive Summary, Self-Assessment Marking Workbook, Final Slides/Transcript & GitHub v2.0", "100% Done"],
    ["Total (Sprints 1–3)", "44/44 pts (100%)", "T001–T022 (112h → 0h)", "Complete SaigonBite OFDH Final Submission Package (20+ commits, Tag v2.0)", "100% Done"],
]

REFERENCES_LIST: list[str] = [
    "1. Satzinger, J. W., Jackson, R. B., & Burd, S. D. (2016). Systems Analysis and Design in a Changing World (7th ed.). Cengage Learning.",
    "2. Object Management Group (OMG). (2017). OMG Unified Modeling Language (OMG UML), Version 2.5.1. https://www.omg.org/spec/UML/2.5.1",
    "3. Ton Duc Thang University, Faculty of Information Technology. (2026). RAD Final Project Requirements, Report Template, and Case Study: SaigonBite OFDH. Requirements Analysis and Design, Semester 01 (2026–2027).",
    "4. Ramírez, S. (2024–2026). FastAPI Framework & OpenAPI Specification Documentation. https://fastapi.tiangolo.com/",
    "5. Pydantic Services Inc. (2024–2026). Pydantic v2 Data Validation & Serialization Documentation. https://docs.pydantic.dev/",
    "6. Hipp, D. R. (2026). SQLite Write-Ahead Logging (WAL), Foreign Keys, and Transaction Isolation Documentation. https://www.sqlite.org/wal.html",
    "7. ReportLab Europe Ltd. (2026). ReportLab PDF Library User Guide (Version 4.x/5.x). https://docs.reportlab.com/",
    "8. PlantUML Team. (2026). PlantUML Language Reference Guide (Class, Package, ERD, and Sequence Diagrams). https://plantuml.com/",
    "9. Figma Inc. (2026). Figma Design Variables, Auto Layout & Interactive Prototyping Documentation. https://help.figma.com/",
    "10. Agafonkin, V. (2026). Leaflet.js Open-Source Interactive Maps; Chart.js Contributors (2026). Chart.js HTML5 Canvas Visualizations.",
]

AI_LOG_ROWS: list[list[str]] = [
    [
        "ChatGPT (OpenAI), 9–16 Nov 2026 (Sprint 1)",
        "Draft and refine Part 2 PlantUML diagrams for UC1–UC4 and system overview models.",
        "Asked for help structuring Activity, SSD, State Machine, Design Sequence, and DCD source; requested fixes for rendering and consistency issues.",
        "Reviewed and edited generated PlantUML, retained SaigonBite-specific classes and flows, and corrected syntax/layout issues.",
        "Compared diagram text with case study, use-case decisions, DCD method lists, and rendered previews.",
    ],
    [
        "ChatGPT (OpenAI), 15–16 Nov 2026 (Sprint 1)",
        "Review UML notation, method/state consistency, and Part 2 report rubric alignment.",
        "Asked for detailed cross-checking of sequence diagrams, CRUD verification, state labels, and template sections.",
        "Used review to add missing Use Case descriptions and CRUD scope matrix while keeping unverified feedback separate.",
        "Cross-checked every item against PlantUML sources, Case Study, and RAD marking workbook.",
    ],
    [
        "Claude / Gemini / Antigravity AI Agents, 27 Nov 2026 (Sprint 2)",
        "Architect Wave 1 shared contracts (docs/CONTRACTS.md), SQL DDL/seed, and four-layer FastAPI/SQLite backend (UC1–UC4).",
        "Defined unified table schemas (11 tables + 5 indexes), DR-01..DR-06 design refinements, Pydantic v2 DTOs, Decimal(0.01) arithmetic, NFR-03 atomic transactions, and NFR-04 masking.",
        "Verified and locked exact method signatures, CHECK constraints, and HCMC seed data; refactored DAO queries to integer xu aggregation for NFR-02/NFR-05.",
        "Executed 28 automated pytest cases (Gate 1, T-01..T-20, Cross-UC E2E, NFR-01..NFR-05) with 28/28 PASS (5.34s) and 0.00 VND delta.",
    ],
    [
        "Antigravity AI Agents, 27 Nov 2026 (Sprint 2)",
        "Generate Section IV PlantUML models (Integrated DCD, Package, ERD, UC1–UC4 Modified Sequences) and Culinary OS v2.0 UI / Figma Design Kit.",
        "Produced PlantUML sources synchronized with implemented Python/SQL code and assembled 3-page Figma kit + Playwright live capture workflow.",
        "Rendered all 7 PNG UML diagrams locally via Java 19 + tools/plantuml.jar; verified all 15 SSD-to-UI rows and interactive prototype flows.",
        "Inspected rendered UML PNGs, Figma screenshots, and 5 live browser screenshots (1440x900 @2x) against FastAPI endpoints.",
    ],
    [
        "Antigravity AI Agents, 27 Nov 2026 (Sprint 2)",
        "Automate synchronized Part 3 DOCX & merged bookmarked PDF generation (scripts/build_part3_report.py).",
        "Built reproducible Python script extracting live code/SQL excerpts, LOC metrics, test matrices, and embedding all figures into Word and Chrome-rendered PDF.",
        "Reviewed all generated sections, verified Team A1 / 522H0032 attribution, 2-pass exact TOC page numbers, and hierarchical PDF outline bookmarks.",
        "Verified DOCX headings/images via python-docx and inspected PDF page counts, bookmarks, file size, and rendered page images via pypdf + Chrome.",
    ],
    [
        "Antigravity AI Agents, 01–07 Dec 2026 (Sprint 3)",
        "Finalize Sprint 3 submission artifacts: Executive Summary, Self-Assessment Marking Workbook, UML 2.5.1 activation bars, Final Slides/Transcript, and standalone Contribution Statement.",
        "Requested publication-grade Page 4 Executive Summary, execution activation bars across UC1–UC4 Modified Sequences, Self-Assessment Marking Workbook alignment, 15-min presentation slides & transcript, and v2.0 report rebuild.",
        "Locked verified quantitative metrics (28/28 pytest, NFR-01 p95 = 6.80 ms, NFR-02 = 154.39 ms, VND 0.00 delta), added honest limitations/roadmap, and exported standalone 1-page Contribution Statement PDF.",
        "Re-ran build_part3_report.py; programmatically verified 40 TOC links, NFR-04 PII masking (090****766 / SG****23), 1-page Contribution Statement, and visually inspected rendered PDF pages via PDFKit.",
    ],
]


# ============================================================================
# DOCX STYLING & GENERATION
# ============================================================================
NAVY_HEX = "1F3A5F"
NAVY_HDR_HEX = "1E3A5F"
SLATE_ALT_HEX = "F4F7FA"
BORDER_HEX = "CBD5E1"
CODE_BG_HEX = "F8FAFC"
CALLOUT_BG_HEX = "EFF6FF"


def _set_cell_shading(cell: Any, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def _set_cell_margins(cell: Any, top: int = 80, bottom: int = 80, left: int = 110, right: int = 110) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _set_table_borders(table: Any, color_hex: str = BORDER_HEX) -> None:
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{color_hex}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{NAVY_HDR_HEX}"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{color_hex}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{color_hex}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color_hex}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{color_hex}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def _prevent_row_split(row: Any) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def _repeat_header_row(row: Any) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def _add_page_field(paragraph: Any) -> None:
    run_begin = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    run_begin._r.append(fld_begin)

    run_instr = paragraph.add_run()
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    run_instr._r.append(instr)

    run_sep = paragraph.add_run()
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    run_sep._r.append(fld_sep)

    run_val = paragraph.add_run("1")
    run_val.font.name = "Calibri"
    run_val.font.size = Pt(8.5)
    run_val.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    run_end = paragraph.add_run()
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run_end._r.append(fld_end)


def _configure_section_footer(section: Any) -> None:
    section.different_first_page_header_footer = False
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(0)
    r1 = p.add_run(f"{FOOTER_PREFIX} | Page ")
    r1.font.name = "Calibri"
    r1.font.size = Pt(8.5)
    r1.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    _add_page_field(p)


def _add_styled_table(
    doc: docx.Document,
    headers: list[str],
    rows: list[list[str]],
    col_widths_in: list[float],
    font_size_pt: float = 8.5,
) -> Any:
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _set_table_borders(table)

    # Header row
    hdr_row = table.rows[0]
    _repeat_header_row(hdr_row)
    _prevent_row_split(hdr_row)
    for idx, text in enumerate(headers):
        cell = hdr_row.cells[idx]
        cell.width = Inches(col_widths_in[idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        _set_cell_shading(cell, NAVY_HDR_HEX)
        _set_cell_margins(cell, top=85, bottom=85, left=100, right=100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(text)
        run.bold = True
        run.font.name = "Calibri"
        run.font.size = Pt(font_size_pt)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Body rows
    for r_idx, row_data in enumerate(rows):
        row = table.rows[r_idx + 1]
        _prevent_row_split(row)
        bg = SLATE_ALT_HEX if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = Inches(col_widths_in[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            _set_cell_shading(cell, bg)
            _set_cell_margins(cell, top=65, bottom=65, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            run = p.add_run(str(val))
            run.font.name = "Calibri"
            run.font.size = Pt(font_size_pt)
            if c_idx == 0 and str(val).strip() in {"PASS", "FAIL"} or str(val).strip() == "PASS":
                run.bold = True
                run.font.color.rgb = RGBColor(0x16, 0x65, 0x34)
            elif c_idx == 0:
                run.bold = True
                run.font.color.rgb = RGBColor(0x0F, 0x27, 0x44)
            else:
                run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)
    return table


def _add_callout(doc: docx.Document, title: str, body_lines: list[str], fill_hex: str = CALLOUT_BG_HEX) -> None:
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.75)
    _set_cell_shading(cell, fill_hex)
    _set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="18" w:space="0" w:color="{NAVY_HEX}"/>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
        f"</w:tcBorders>"
    )
    tcPr.append(borders)
    _prevent_row_split(tbl.rows[0])

    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(3)
    rt = p0.add_run(title)
    rt.bold = True
    rt.font.name = "Calibri"
    rt.font.size = Pt(10)
    rt.font.color.rgb = RGBColor(0x0F, 0x27, 0x44)

    for idx, line in enumerate(body_lines):
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2 if idx < len(body_lines) - 1 else 0)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(line)
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def _add_code_block(doc: docx.Document, caption: str, code_text: str) -> None:
    p_cap = doc.add_paragraph()
    p_cap.paragraph_format.space_before = Pt(4)
    p_cap.paragraph_format.space_after = Pt(2)
    p_cap.paragraph_format.keep_with_next = True
    rc = p_cap.add_run(caption)
    rc.bold = True
    rc.font.name = "Calibri"
    rc.font.size = Pt(9.5)
    rc.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.75)
    _set_cell_shading(cell, CODE_BG_HEX)
    _set_cell_margins(cell, top=80, bottom=80, left=110, right=110)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="16" w:space="0" w:color="0D9488"/>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
        f"</w:tcBorders>"
    )
    tcPr.append(borders)
    if len(code_text.splitlines()) <= 45:
        _prevent_row_split(tbl.rows[0])

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run(code_text)
    r.font.name = "Consolas"
    r.font.size = Pt(7.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def _add_figure(
    doc: docx.Document,
    img_path: Path,
    caption: str,
    max_width_in: float = 6.6,
    max_height_in: float = 7.4,
) -> None:
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    aspect = h_px / w_px
    width_in = max_width_in
    if width_in * aspect > max_height_in:
        width_in = max_height_in / aspect

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    run_img = p_img.add_run()
    run_img.add_picture(str(img_path), width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(8)
    rc = p_cap.add_run(caption)
    rc.italic = True
    rc.bold = True
    rc.font.name = "Calibri"
    rc.font.size = Pt(9.0)
    rc.font.color.rgb = RGBColor(0x33, 0x41, 0x55)


def _add_body(doc: docx.Document, text: str, bold_prefix: str | None = None) -> Any:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Calibri"
        rb.font.size = Pt(10)
        rb.font.color.rgb = RGBColor(0x0F, 0x27, 0x44)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p


def _add_bullet(doc: docx.Document, bold_prefix: str, text: str) -> Any:
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    rb = p.add_run(bold_prefix)
    rb.bold = True
    rb.font.name = "Calibri"
    rb.font.size = Pt(10)
    rb.font.color.rgb = RGBColor(0x0F, 0x27, 0x44)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p


def _configure_docx_styles(doc: docx.Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10)
    normal.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    h1 = doc.styles["Heading 1"]
    h1.font.name = "Calibri"
    h1.font.size = Pt(15)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(6)
    h1.paragraph_format.keep_with_next = True

    h2 = doc.styles["Heading 2"]
    h2.font.name = "Calibri"
    h2.font.size = Pt(12.5)
    h2.font.bold = True
    h2.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    h2.paragraph_format.space_before = Pt(11)
    h2.paragraph_format.space_after = Pt(4)
    h2.paragraph_format.keep_with_next = True

    h3 = doc.styles["Heading 3"]
    h3.font.name = "Calibri"
    h3.font.size = Pt(11)
    h3.font.bold = True
    h3.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    h3.paragraph_format.space_before = Pt(8)
    h3.paragraph_format.space_after = Pt(3)
    h3.paragraph_format.keep_with_next = True


def build_docx(
    layer_rows: list[tuple[str, str, int, int, str]],
    total_files: int,
    total_loc: int,
    ssd_rows: list[list[str]],
    t_rows: list[list[str]],
    nfr_rows: list[list[str]],
) -> None:
    """Build editable Word document submission/TeamA1_Part3_Sections_IV_V.docx."""
    doc = docx.Document()
    _configure_docx_styles(doc)

    sec0 = doc.sections[0]
    sec0.page_width = Mm(210.0)
    sec0.page_height = Mm(297.0)
    sec0.top_margin = Mm(18)
    sec0.bottom_margin = Mm(18)
    sec0.left_margin = Mm(19)
    sec0.right_margin = Mm(19)
    _configure_section_footer(sec0)

    # Document banner block
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(3)
    rt = p_title.add_run("SAIGONBITE — ONLINE FOOD DELIVERY HUB PLATFORM (OFDH)")
    rt.bold = True
    rt.font.name = "Calibri"
    rt.font.size = Pt(17)
    rt.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(8)
    rs = p_sub.add_run(
        "RAD Sem01_2627 — Final Submission (Sprint 3 — Dec 2026): Sections IV, V, Conclusions, References & Appendices 3–5\n"
        f"{TEAM_LABEL} | Author: {AUTHOR_LABEL}"
    )
    rs.font.name = "Calibri"
    rs.font.size = Pt(10)
    rs.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    _add_callout(
        doc,
        "Final Submission (Sprint 3 — Dec 2026) Identification & Scope Note",
        [
            f"• Team Identifier: {TEAM_LABEL}. (Part 2 Sections I–III used the earlier label 'Team F12'; all Part 3 / Final Submission artifacts, code headers, tests, UI, and appendices standardize on Team A1.)",
            f"• Solo Contributor: {AUTHOR_LABEL} — owns UC1 (Ordering), UC2 (Admin Hubs), UC3 (Kitchen Decision), and UC4 (Management Reports) end-to-end (44/44 story points, 20+ commits).",
            f"• GitHub Repository & Release: {REPO_URL} (Release Tag v2.0) | Figma Design Kit: {FIGMA_DESIGN_URL}",
        ],
    )

    # ========================================================================
    # SECTION IV
    # ========================================================================
    doc.add_heading("IV. System Requirements Implementation (10 marks)", level=1)

    # 4.1
    doc.add_heading("4.1 Design Classes for the Subsystem", level=2)
    _add_body(
        doc,
        "In Sprint 2, the four per-use-case Three-Layer Design Class Diagrams from Part 2 (Figures 3.2, 3.4, 3.6, and 3.8) "
        "were consolidated into one unified, conflict-free Subsystem Design Class Diagram (Figure 4.1) and realized in Python 3.14 / FastAPI / SQLite. "
        "Every domain entity, controller operation, Pydantic v2 DTO, FastAPI boundary router, and parameterized Data Access Object (DAO) shares identical method signatures and decimal invariants across UC1–UC4.",
    )
    _add_styled_table(
        doc,
        ["Layer", "Subsystem Classes / Modules", "Implementation Path", "Owning Scope"],
        SUBSYSTEM_CLASS_ROWS,
        [1.1, 2.75, 1.55, 1.35],
    )
    _add_body(
        doc,
        "To resolve gaps documented in Part 2 Section 2.3.5 and align the domain model with executable SQLite transactions, six disciplined design refinements (DR-01 through DR-06) were locked in docs/CONTRACTS.md before implementation:",
        bold_prefix="Design Refinement Log (Part 2 -> Part 3): ",
    )
    _add_styled_table(
        doc,
        ["Ref ID", "Area", "Part 2 Baseline", "Part 3 Refinement & Engineering Rationale"],
        DR_ROWS,
        [0.65, 1.3, 1.85, 2.95],
        font_size_pt=8.2,
    )
    _add_figure(
        doc,
        IMG_PATHS["fig4_1"],
        "Figure 4.1 — Integrated Subsystem Final Design Class Diagram (UC1–UC4 Combined) (Author: Le Trung Hung – 522H0032). (Full-size landscape view provided in Appendix 3.)",
        max_width_in=6.7,
        max_height_in=4.3,
    )

    # 4.2
    doc.add_heading("4.2 Package Diagram for the Subsystem", level=2)
    _add_body(
        doc,
        "The subsystem enforces a strict top-down layered package architecture (Figure 4.2) separating the multi-persona Web SPA (src.view), FastAPI REST boundary routers (src.api), application use-case controllers (src.controller), frozen Pydantic v2 contracts (src.dto), pure business domain entities (src.domain), SQLite persistence/transaction managers (src.dao), and the relational SQL store (sql/).",
    )
    _add_figure(
        doc,
        IMG_PATHS["fig4_2"],
        "Figure 4.2 — Subsystem Architecture Package Diagram (Author: Le Trung Hung – 522H0032).",
        max_width_in=6.6,
        max_height_in=4.2,
    )
    _add_styled_table(
        doc,
        ["Package / Layer", "Allowed Outbound Dependencies", "Forbidden Dependencies", "Architectural Responsibility"],
        PACKAGE_ROWS,
        [1.45, 1.45, 1.45, 2.40],
        font_size_pt=8.2,
    )

    # 4.3
    doc.add_heading("4.3 Implementation", level=2)

    # 4.3.1
    doc.add_heading("4.3.1 Map Persistent Objects to the Tables in a Database", level=3)
    _add_body(
        doc,
        "All persistent domain objects from the Integrated DCD map cleanly to an 11-table relational SQLite schema (sql/02_create_tables.sql, Figure 4.3). "
        "Monetary attributes use NUMERIC(12,2) paired with Python Decimal(0.01) rounding (NFR-05), foreign-key constraints are enforced on every connection via PRAGMA foreign_keys = ON, and five targeted indexes guarantee sub-3-second reporting across 50,000+ historical rows (NFR-02).",
    )
    _add_figure(
        doc,
        IMG_PATHS["fig4_3"],
        "Figure 4.3 — Relational Database Entity-Relationship Diagram (11 Tables & 5 Indexes) (Author: Le Trung Hung – 522H0032).",
        max_width_in=6.65,
        max_height_in=4.4,
    )
    _add_styled_table(
        doc,
        ["#", "Persistent Domain Class", "SQL Table Name", "Primary Key", "Foreign Keys & Integrity Constraints", "Use Cases"],
        ERD_MAPPING_ROWS,
        [0.30, 1.25, 1.35, 1.05, 1.95, 0.85],
        font_size_pt=8.0,
    )
    _add_styled_table(
        doc,
        ["Index Name", "Indexed Table & Columns", "Performance & NFR Purpose"],
        DB_INDEX_ROWS,
        [1.95, 2.05, 2.75],
        font_size_pt=8.2,
    )

    # 4.3.2
    doc.add_heading("4.3.2 Modifying Sequence Diagrams", level=3)
    _add_body(
        doc,
        "Part 2 multilayer sequence diagrams (Figures 3.1, 3.3, 3.5, and 3.7) were updated into implementation-grade Modified Sequence Diagrams (Figures 4.4–4.7) reflecting the concrete FastAPI router boundary (uc1_routes..uc4_routes), explicit SQLite transaction blocks (DatabaseManager.transaction() issuing BEGIN IMMEDIATE / COMMIT / ROLLBACK), and exact SQL statements executed inside each DAO:",
    )
    _add_bullet(doc, "UC1 (Figure 4.4 — DR-01, DR-02, DR-03): ", "Adds PaymentDAO and PaymentTransaction persist-before-gateway two-phase persistence so declined ONLINE orders remain persisted in PendingPayment with a +10-minute retry_deadline rather than being lost; incorporates Haversine GPS distance and Local/Tourist channel validation.")
    _add_bullet(doc, "UC2 (Figure 4.5 — DR-04): ", "Expands HubDAO SQL across hubs, kitchen_capacity, default hub_menu_availability provisioning on creation, and immutable admin_audit_logs inserts for CREATE_HUB, UPDATE_HUB, SUSPEND_HUB, ACTIVATE_HUB, and ARCHIVE_HUB.")
    _add_bullet(doc, "UC3 (Figure 4.6 — NFR-03, NFR-04, DR-05): ", "Shows backend PII masking inside KitchenController (0 raw PII leaves the controller), explicit fault-injection ROLLBACK path across orders and kitchen_capacity, RefundPending synchronization on payment_transactions, and Fulfilment Simulator decrement_load().")
    _add_bullet(doc, "UC4 (Figure 4.7 — NFR-02, NFR-05): ", "Documents index-friendly half-open range predicates [start_date, end_date + 1 day), SQL integer xu (1/100 VND) aggregation avoiding IEEE-754 drift, report_audit_logs persistence, and restart-resilient _rebuild_report_from_audit() export.")

    for key, cap in [
        ("fig4_4", "Figure 4.4 — Modified Multilayer Sequence Diagram with Data Access: UC1 Place an Order (Author: Le Trung Hung – 522H0032)."),
        ("fig4_5", "Figure 4.5 — Modified Multilayer Sequence Diagram with Data Access: UC2 Manage Hubs & Capacity (Author: Le Trung Hung – 522H0032)."),
        ("fig4_6", "Figure 4.6 — Modified Multilayer Sequence Diagram with Data Access: UC3 Confirm or Reject Order (Author: Le Trung Hung – 522H0032)."),
        ("fig4_7", "Figure 4.7 — Modified Multilayer Sequence Diagram with Data Access: UC4 Produce Management Reports (Author: Le Trung Hung – 522H0032)."),
    ]:
        _add_figure(doc, IMG_PATHS[key], cap, max_width_in=6.4, max_height_in=7.8)

    # 4.3.3
    doc.add_heading("4.3.3 UI Design", level=3)
    _add_body(
        doc,
        "The user interface was engineered under the SaigonBite Culinary OS (v2.0 — Multi-Persona Adaptive UI/UX) design system, evolving systematically from Lo-Fi Sketches -> Mid-Fi Wireframes (with SSD badges ①②③④) -> High-Fi Mockups -> Interactive Clickable Prototype in Figma, and realized 1:1 in src/view/.",
    )
    _add_callout(
        doc,
        "Figma Design System & Interactive Prototype Links (Author: Le Trung Hung – 522H0032)",
        [
            f"• Figma Design Kit URL: {FIGMA_DESIGN_URL}",
            f"• Interactive Prototype URL: {FIGMA_PROTO_URL}",
            "• Architecture: 3 Figma Pages (00 · Design System & Tokens [29 Color Variables, Plus Jakarta Sans / Inter / JetBrains Mono, 8pt Grid, 8 Components], 01 · Sketch -> Wireframe [4 Lo-Fi + 4 Mid-Fi 1440x900], 02 · Mockups & Prototype [10 High-Fi Desktop + iPhone 15 390x844 Mobile + 15-Row SSD-to-UI Map]).",
            "• Multi-Persona Surfaces: (A) Fresh Saigon Emerald Consumer Storefront (#F7FAF8 / #00B14F / #009944) for UC1; (B) Role-Based 1-Click Staff Sign-In separating Hub Operations (UC2), Obsidian Dark KDS (#0B1120 / #131C31 / #10B981) for UC3, and Analytics BI (#F8FAFC / #2563EB) for UC4; plus (C) Hidden Demo Drawer (Ctrl+Shift+D).",
        ],
    )
    for key, cap in [
        ("fig4_8", "Figure 4.8 — UI Progression Stage 1: Lo-Fi Sketch — UC1 Customer Ordering (Author: Le Trung Hung – 522H0032)."),
        ("fig4_9", "Figure 4.9 — UI Progression Stage 2: Mid-Fi Wireframe — UC1 Checkout with SSD Badges ①–④ (Author: Le Trung Hung – 522H0032)."),
        ("fig4_10", "Figure 4.10 — UI Progression Stage 3: High-Fi Mockup UC1-A — Consumer Culinary Warm & Quiet -5% (Author: Le Trung Hung – 522H0032)."),
        ("fig4_11", "Figure 4.11 — UI Progression Stage 3: High-Fi Mockup UC3-A — Obsidian Dark KDS with NFR-04 PII Shield (Author: Le Trung Hung – 522H0032)."),
        ("fig4_12", "Figure 4.12 — UI Progression Stage 3: High-Fi Mockup UC4-A — Executive Bento BI Dashboard (Author: Le Trung Hung – 522H0032)."),
    ]:
        _add_figure(doc, IMG_PATHS[key], cap, max_width_in=6.1, max_height_in=4.0)

    _add_callout(
        doc,
        "UI Iteration Note (Sprint 2 Refinement: Figma v2.0 Prototype -> Live Storefront v3.1 Fresh Emerald)",
        [
            "• Figma v2.0 Baseline (Figures 4.8–4.12): Established the 4-stage UX progression (Sketch -> Wireframe -> Mockup -> Clickable Prototype) and verified 15-row SSD-to-UI traceability using the initial warm coral palette (#E54826).",
            "• Sprint 2 Live Usability Upgrade (v3.1, Figures 5.1–5.4): During final Sprint 2 UX review, the implemented web interface evolved to Fresh Saigon Emerald (#00B14F / #F7FAF8) for higher appetite clarity, elevated UC1 to a food-first multi-brand storefront with local WebP dish photography, separated internal operations behind 1-Click Staff Sign-In (Administrator / Kitchen Staff / Operations Manager), and moved QA triggers into a hidden Demo Tools Drawer (Ctrl+Shift+D) — preserving 100% parity with all 15 SSD operations and REST contracts below.",
        ],
    )

    _add_body(
        doc,
        "Every SSD message across UC1–UC4 maps traceably to its REST endpoint, Mid-Fi wireframe badge, High-Fi screen component, and business guard:",
        bold_prefix="Complete 15-Row SSD-to-UI Traceability Matrix: ",
    )
    _add_styled_table(
        doc,
        ["#", "UC", "SSD Operation / Message", "REST API Endpoint", "WF Badge", "High-Fi Screen & Element", "Output / Guard"],
        ssd_rows,
        [0.30, 0.42, 1.30, 1.15, 0.72, 1.48, 1.38],
        font_size_pt=7.6,
    )

    # 4.3.4
    doc.add_heading("4.3.4 SQL Code", level=3)
    _add_body(
        doc,
        "The relational database layer is organized into three reproducible SQL scripts under sql/: (i) database configuration and SQLite PRAGMA settings, (ii) 11-table DDL with CHECK constraints and 5 composite indexes, and (iii) realistic Ho Chi Minh City seed records.",
    )
    _add_code_block(
        doc,
        "i. Create Database — sql/01_create_database.sql (Lines 1–21 | Author: Le Trung Hung – 522H0032)",
        read_lines("sql/01_create_database.sql", 1, 21),
    )
    _add_code_block(
        doc,
        "ii. Create Tables (Core Hubs & Capacity DDL) — sql/02_create_tables.sql (Lines 1–43 | Author: Le Trung Hung – 522H0032)",
        read_lines("sql/02_create_tables.sql", 1, 43),
    )
    _add_code_block(
        doc,
        "ii. Create Tables (Orders, Order Lines, DR-01 Payment Transactions & Audit/Indexes) — sql/02_create_tables.sql (Lines 91–221)",
        read_lines("sql/02_create_tables.sql", 91, 170)
        + "\n...\n"
        + read_lines("sql/02_create_tables.sql", 174, 221),
    )
    _add_body(
        doc,
        "The remaining catalogue tables (virtual_brands, menu_items, hub_menu_availability, and vouchers) are defined in sql/02_create_tables.sql lines 45–90, enforcing NUMERIC(12,2) pricing and cascade availability cleanup.",
    )
    _add_styled_table(
        doc,
        ["Seed Group", "Row Count", "Summary of Seeded HCMC Records (sql/03_sample_data.sql)"],
        SAMPLE_DATA_ROWS,
        [1.65, 0.85, 4.25],
        font_size_pt=8.2,
    )
    _add_code_block(
        doc,
        "iii. Sample Data Excerpt — sql/03_sample_data.sql (Hubs, Capacity, Vouchers, Orders #1001–#1002 & Payment Tx)",
        read_lines("sql/03_sample_data.sql", 1, 31)
        + "\n...\n"
        + read_lines("sql/03_sample_data.sql", 65, 97)
        + "\n...\n"
        + read_lines("sql/03_sample_data.sql", 195, 207),
    )

    # 4.3.5
    doc.add_heading("4.3.5 Software Classes Method Code", level=3)
    _add_body(
        doc,
        f"The complete implementation is hosted on GitHub at {REPO_URL} (Release Tag v2.0: {RELEASE_TAG_URL}), totaling {total_loc:,} lines across {total_files} files (all authored by {AUTHOR_LABEL}).",
    )
    metric_table_rows = [
        [name, path_s, str(fc), f"{loc:,}", desc] for name, path_s, fc, loc, desc in layer_rows
    ] + [["TOTAL SUBSYSTEM", "src/ + sql/ + tests/", str(total_files), f"{total_loc:,}", "Complete full-stack OFDH subsystem + automated test & benchmark suite."]]
    _add_styled_table(
        doc,
        ["Architectural Layer", "Directory / Files", "Files", "LOC", "Key Implemented Responsibilities"],
        metric_table_rows,
        [1.30, 1.35, 0.45, 0.65, 3.00],
        font_size_pt=8.0,
    )

    _add_code_block(
        doc,
        "Excerpt 1 — Domain Invariants, PII Masking & Exact Decimal Quotation (src/domain/entities.py | Author: 522H0032)",
        read_lines("src/domain/entities.py", 1, 9)
        + "\n...\n"
        + read_lines("src/domain/entities.py", 40, 83)
        + "\n...\n"
        + read_lines("src/domain/entities.py", 416, 459),
    )
    _add_code_block(
        doc,
        "Excerpt 2 — UC1 OrderController.submit_order() with DR-01 Two-Phase Persist-Before-Gateway (src/controller/order_controller.py)",
        read_lines("src/controller/order_controller.py", 392, 488),
    )
    _add_code_block(
        doc,
        "Excerpt 3 — UC2 HubController.suspend_hub() & archive_hub() with FR-09 Guard (src/controller/hub_controller.py)",
        read_lines("src/controller/hub_controller.py", 194, 252)
        + "\n...\n"
        + read_lines("src/controller/hub_controller.py", 301, 360),
    )
    _add_code_block(
        doc,
        "Excerpt 4 — UC3 Atomic BEGIN IMMEDIATE Transaction & KitchenController.confirm_order() (src/dao/db.py & src/controller/kitchen_controller.py)",
        "# src/dao/db.py — Atomic Transaction Context Manager (NFR-03)\n"
        + read_lines("src/dao/db.py", 46, 62)
        + "\n\n# src/controller/kitchen_controller.py — Atomic Confirm + Fault-Injection Rollback Hook\n"
        + read_lines("src/controller/kitchen_controller.py", 136, 224),
    )
    _add_code_block(
        doc,
        "Excerpt 5 — UC4 High-Speed Integer-Xu Aggregation & Report Generation (src/dao/report_dao.py & src/controller/report_controller.py)",
        "# src/dao/report_dao.py — NFR-02 (<3s @ 50k) & NFR-05 (VND 0.00 Delta)\n"
        + read_lines("src/dao/report_dao.py", 172, 243)
        + "\n\n# src/controller/report_controller.py — Criteria Guard & Audit Log Persistence\n"
        + read_lines("src/controller/report_controller.py", 258, 295),
    )

    # 4.3.6
    doc.add_heading("4.3.6 Integration of Use Cases", level=3)
    _add_body(
        doc,
        "All four selected use cases execute as one continuous transactional lifecycle across shared SQLite tables and REST endpoints, verified automatically by tests/test_integration_e2e.py::test_e2e_uc2_uc1_uc3_uc4_full_lifecycle (PASS in 0.102s):",
    )
    _add_styled_table(
        doc,
        ["Stage & Use Case", "HTTP Endpoint Invoked", "Scenario Input", "Verified Cross-Layer State & Post-Conditions"],
        E2E_STEP_ROWS,
        [1.25, 1.55, 1.75, 2.20],
        font_size_pt=8.0,
    )
    _add_code_block(
        doc,
        "Verified Automated End-to-End Integration Assertions (tests/test_integration_e2e.py | PASS)",
        read_lines("tests/test_integration_e2e.py", 14, 151),
    )

    # ========================================================================
    # SECTION V
    # ========================================================================
    doc.add_page_break()
    doc.add_heading("V. System Testing, Deployment and Demonstration (7.5 marks)", level=1)

    # 5.1
    doc.add_heading("5.1 Testing: Test Plan and Test Cases", level=2)
    _add_body(
        doc,
        "Verification follows a four-tier automated pytest strategy executed against isolated per-test SQLite databases via tests/conftest.py and FastAPI TestClient: "
        "(1) Wave 1 Foundation Gate tests (2 cases verifying 11-table DDL, CHECK constraints, and Decimal seed invariants), "
        "(2) 20 Post-Condition Verification cases T-01..T-20 derived directly from Part 2 Section 2.2 post-conditions (tests/test_postconditions.py), "
        "(3) Cross-Use-Case E2E lifecycle integration (tests/test_integration_e2e.py), and "
        "(4) Quantitative 5-NFR benchmark & security audit suite (tests/test_nfrs.py). "
        "All 28 pytest cases passed with 0 failures and 0 errors (executed at 2026-11-27T18:44:27 by Le Trung Hung, 522H0032; raw logs stored in docs/test_evidence/pytest_output.txt and docs/test_evidence/test_results.csv).",
    )
    _add_styled_table(
        doc,
        ["Test ID", "UC", "Post-condition Tested", "Input / Steps", "Expected Result", "Actual Result", "Verdict"],
        t_rows,
        [0.45, 0.38, 1.45, 1.12, 1.25, 1.55, 0.55],
        font_size_pt=7.4,
    )
    _add_body(
        doc,
        "Measured NFR verification benchmarks (recorded in docs/test_evidence/test_results.md; pytest suite completed all 28 tests in 5.34s with NFR-01 p95 = 6.80 ms and NFR-02 = 154.39 ms):",
        bold_prefix="5-NFR Measured Benchmark Summary (5/5 PASS): ",
    )
    _add_styled_table(
        doc,
        ["NFR", "Requirement Target", "Measurement Method", "Measured Result", "Verdict"],
        nfr_rows,
        [0.55, 1.65, 1.85, 2.15, 0.55],
        font_size_pt=8.0,
    )
    _add_body(
        doc,
        "End-to-end requirements traceability mapping Functional Requirements (FR-01–FR-13) and NFRs to implemented Python modules and automated pytest verification:",
        bold_prefix="Requirements-to-Code-to-Test Traceability Matrix: ",
    )
    _add_styled_table(
        doc,
        ["Req ID", "Capability Scope", "Implemented Classes / Modules", "Verified Tests", "Status"],
        FR_NFR_TRACEABILITY_ROWS,
        [0.95, 1.70, 2.25, 1.25, 0.60],
        font_size_pt=8.0,
    )

    # 5.2
    doc.add_heading("5.2 Deployment", level=2)
    _add_body(
        doc,
        "SaigonBite OFDH is packaged as a zero-external-broker monolithic FastAPI + SQLite WAL application requiring only Python 3.11+ (verified on Python 3.14.6) on macOS, Linux, or Windows. "
        "On application startup, FastAPI's lifespan handler executes DatabaseManager.ensure_initialized(), automatically running sql/02_create_tables.sql and sql/03_sample_data.sql when data/saigonbite_ofdh.db is empty, with WAL concurrency enabled (PRAGMA journal_mode = WAL; PRAGMA foreign_keys = ON;).",
    )
    _add_styled_table(
        doc,
        ["Step", "Command", "Verification & Runtime Outcome"],
        DEPLOYMENT_CMD_ROWS,
        [1.35, 2.55, 2.85],
        font_size_pt=8.2,
    )
    _add_callout(
        doc,
        "Release Packaging & Live Verification Endpoints",
        [
            f"• GitHub Source Repository & Release Tag v2.0: {REPO_URL} ({RELEASE_TAG_URL})",
            "• Interactive Web Application (Storefront v3.1 + Staff Portal): http://127.0.0.1:8000/",
            "• OpenAPI / Swagger Interactive Docs: http://127.0.0.1:8000/docs (26 REST paths / 27 HTTP operations across Reference Catalogue & UC1–UC4)",
            "• System Health Probe: GET http://127.0.0.1:8000/api/health -> {status: 'ok', team: 'Team A1', author: 'Le Trung Hung (522H0032)'}",
            "• 1-Click Demo Reset: POST http://127.0.0.1:8000/api/demo/reset -> wipes and re-seeds clean HCMC dataset deterministically.",
        ],
    )

    # 5.3
    doc.add_heading("5.3 Demonstration", level=2)
    _add_body(
        doc,
        "The live application walkthrough demonstrates all four use cases, error guards, atomic state synchronization, and Swagger API contracts in a five-step sequence. "
        "High-resolution 2880x1800 (@2x) captures from the live running server are presented in Figures 5.1–5.5 below. "
        "The complete 15-minute narrated Final Demonstration Video (UC1 3-Model Walkthrough & Live System Demo across UC1–UC4) is delivered as TeamA1_Project_for_SaigonBite.mp4 with full narration transcript in TeamA1_Project_Transcript.txt (see Readme.txt in the submission archive for the uploaded cloud video link).",
    )
    _add_styled_table(
        doc,
        ["Demo Step", "Target URL / Tab", "Live Actions & Observable System Behavior"],
        DEMO_WALKTHROUGH_ROWS,
        [1.25, 1.55, 3.95],
        font_size_pt=8.2,
    )
    for key, cap in [
        ("fig5_1", "Figure 5.1 — Live UC1 Consumer Culinary Ordering: HCMC OpenStreetMap, Stepper, Bilingual DishCards, Quiet -5% & SAIGON10 Quotation (1440x900 @2x)."),
        ("fig5_2", "Figure 5.2 — Live UC2 Admin Hub & Kitchen Capacity Console: 20-Slot Segmented Load Meter & Admin Audit Log (1440x900 @2x)."),
        ("fig5_3", "Figure 5.3 — Live UC3 Obsidian Dark KDS: #1006 A-06 5-Min SLA Alert, NFR-04 Masked PII Inspector & Above-Fold Actions (1440x900 @2x)."),
        ("fig5_4", "Figure 5.4 — Live UC4 Executive Bento BI Dashboard: 785,000 VND Net Sales, Chart.js Visuals, NFR-02 Latency & NFR-05 Delta VND 0.00 (1440x900 @2x)."),
        ("fig5_5", "Figure 5.5 — Live OpenAPI / Swagger UI Endpoint Documentation (26 paths / 27 operations) at /docs (1440x900 @2x)."),
    ]:
        _add_figure(doc, IMG_PATHS[key], cap, max_width_in=6.2, max_height_in=4.0)

    # ========================================================================
    # CONCLUSIONS, REFERENCES & APPENDICES
    # ========================================================================
    doc.add_page_break()
    doc.add_heading("Conclusions / Recommendations (0.25 point)", level=1)
    _add_body(
        doc,
        f"Across Sprints 1–3 (44/44 story points, 112h -> 0h burndown, 20+ meaningful Git commits, Release Tag v2.0), Team A1 (sole contributor Le Trung Hung, 522H0032) "
        f"delivered a complete, end-to-end verified SaigonBite OFDH subsystem from business requirements through production-structured deployment. "
        f"Key completed achievements include: (1) formal resolution of all six Part 2 design refinements (DR-01 through DR-06) synchronized across 7 UML 2.5.1 models with execution activation bars; "
        f"(2) an 11-table SQLite WAL schema with 5 composite indexes and exact NUMERIC(12,2) / Decimal(0.01) arithmetic; "
        f"(3) a {total_loc:,}-line four-layer codebase (26 REST paths / 27 HTTP operations) paired with Fresh Saigon Emerald Storefront v3.1, 1-Click Staff Sign-In, Figma 3-page kit, and ReportLab/CSV BI export; "
        f"(4) 28/28 automated pytest passes (T-01..T-20, Cross-UC E2E in 0.102s at 132,750.00 VND / VND 0.00 delta, {nfr_rows[0][3]} NFR-01, {nfr_rows[1][3]} NFR-02, atomic NFR-03 rollback, and 0-leak NFR-04 PII masking); and "
        f"(5) complete Final Submission artifacts including the Executive Summary, Self-Assessment Marking Workbook, Final Presentation Slides, 15-minute Demonstration Video (TeamA1_Project_for_SaigonBite.mp4), and Transcript.",
    )
    _add_styled_table(
        doc,
        ["Sprint", "Story Points", "Effort / Tasks", "Key Delivered Milestones", "Status"],
        SPRINT_SUMMARY_ROWS,
        [1.30, 1.15, 1.10, 2.45, 0.75],
        font_size_pt=8.0,
    )
    _add_body(
        doc,
        "(1) External Payment & Fulfilment Simulation: Online payment authorization (VNPay/MoMo/Visa) and post-kitchen courier completion (Delivered/DeliveryFailed) operate through deterministic local simulators rather than external third-party banking webhooks or rider mobile apps. "
        "(2) Figma Starter Cloud Rate Limit vs. Live Palette: Figma Starter plan API limits kept the clickable Figma prototype on the initial v2.0 coral theme (#E54826), whereas the live web application was refined to Fresh Saigon Emerald v3.1 (#00B14F / #F7FAF8) while maintaining 100% functional parity across all 15 SSD operations and REST contracts. "
        "(3) Single-Node Persistence: SQLite WAL exceeds course scale targets by 19x (50,000 rows in 154.39 ms) but is designed for single-host deployment rather than multi-region horizontal write clusters.",
        bold_prefix="Known Limitations: ",
    )
    _add_body(
        doc,
        "(1) Integrate live VNPay/MoMo/Stripe payment webhooks with HMAC signature verification, idempotency keys, and automated refund settlement callbacks for RefundPending orders; "
        "(2) Connect real-time courier dispatch and rider GPS telemetry to automate Preparing -> InDelivery -> Delivered transitions and live customer ETAs; "
        "(3) Migrate persistence to managed PostgreSQL with connection pooling (preserving NUMERIC(12,2) / xu invariants) and replace 1-Click Demo Staff Sign-In with JWT + RBAC authentication backed by audited staff accounts; and "
        "(4) Harmonize Figma variable tokens to Fresh Saigon Emerald v3.1 once cloud tier limits allow and enable GitHub Actions CI/CD running pytest and OpenAPI schema checks on every commit.",
        bold_prefix="Production Roadmap Recommendations: ",
    )

    doc.add_heading("References", level=1)
    for ref in REFERENCES_LIST:
        _add_body(doc, ref)

    # Appendices
    doc.add_page_break()
    doc.add_heading("Appendix", level=1)
    _add_body(
        doc,
        "• Appendix 1 (System Overview Diagrams — Figures 1.1–1.4, 2.1, 2.2) and Appendix 2 (Analysis & Design Sequence Diagrams — Figures 2.3–2.14, 3.1, 3.3, 3.5, 3.7): Retained from Part 2 SRS; source PlantUML models are maintained in the Team A1 repository.",
    )

    # Switch to Landscape section for Appendix 3 (Full-size Figure 4.1)
    sec_land = doc.add_section(WD_SECTION.NEW_PAGE)
    sec_land.orientation = WD_ORIENT.LANDSCAPE
    sec_land.page_width = Mm(297.0)
    sec_land.page_height = Mm(210.0)
    sec_land.top_margin = Mm(12)
    sec_land.bottom_margin = Mm(15)
    sec_land.left_margin = Mm(14)
    sec_land.right_margin = Mm(14)
    _configure_section_footer(sec_land)

    doc.add_heading("Appendix 3: Integrated Subsystem Final DCD (Figure 4.1 full size)", level=2)
    _add_figure(
        doc,
        IMG_PATHS["fig4_1"],
        "Figure 4.1 (Full-Size Landscape) — Integrated Subsystem Final Design Class Diagram (UC1–UC4 Combined) — SaigonBite OFDH (Team A1 | Author: Le Trung Hung – 522H0032).",
        max_width_in=10.2,
        max_height_in=6.0,
    )

    # Switch back to Portrait for Appendix 4 & Appendix 5
    sec_port = doc.add_section(WD_SECTION.NEW_PAGE)
    sec_port.orientation = WD_ORIENT.PORTRAIT
    sec_port.page_width = Mm(210.0)
    sec_port.page_height = Mm(297.0)
    sec_port.top_margin = Mm(18)
    sec_port.bottom_margin = Mm(18)
    sec_port.left_margin = Mm(19)
    sec_port.right_margin = Mm(19)
    _configure_section_footer(sec_port)

    doc.add_heading("Appendix 4: Contribution Statement", level=2)
    _add_body(
        doc,
        f"This statement confirms the lecturer-approved single-student arrangement for {TEAM_LABEL}. "
        f"Across Sprints 1–3 (44/44 story points, 112h -> 0h, 20+ meaningful Git commits, Release Tag v2.0), the sole contributor listed below designed, implemented, tested, and documented 100% of all four selected use cases and Final Submission deliverables.",
    )
    _add_styled_table(
        doc,
        ["Team Member", "Student ID", "Assigned Use Cases & Components", "Contribution Share", "Signature / Date"],
        [
            [
                "Le Trung Hung\n(Team A1; formerly Team F12 in Part 2)",
                "522H0032",
                "UC1 Place an Order; UC2 Manage Hubs and Kitchen Capacity; UC3 Confirm or Reject an Incoming Order; UC4 Produce Management Reports; Integrated UML 2.5.1 Models with Activation Bars (Figures 4.1–4.7), 11-Table SQL DDL/Seed, 4-Layer FastAPI/SQLite Backend (26 REST paths / 27 operations), Fresh Saigon Emerald Storefront v3.1 & Figma Kit, 28 Automated Pytest / 5-NFR Benchmarks, 20+ Meaningful Git Commits (Release v2.0), Team & Self-Assessment Marking Workbooks, Final Slides/Video/Transcript, and Final Report.",
                "100%",
                "Le Trung Hung (522H0032) — Signed Electronically for Final Submission (Dec 2026)",
            ]
        ],
        [1.25, 0.75, 2.75, 0.65, 1.35],
        font_size_pt=8.3,
    )
    _add_callout(
        doc,
        "Final Submission Verification & Electronic Declaration (Team A1 — v2.0)",
        [
            f"• GitHub Repository & Release Tag: {REPO_URL} ({RELEASE_TAG_URL}) — 20+ meaningful commits authored solely by 522H0032.",
            "• Verified Delivery Scope: 4/4 Use Cases (UC1–UC4), 44/44 Story Points (Sprints 1–3, 112h -> 0h), 28/28 Pytest PASS, 5/5 NFR Benchmarks PASS.",
            "• Electronic Sign-Off: Le Trung Hung (522H0032) — Signed Electronically for Final Submission (Dec 2026).",
        ],
    )

    doc.add_heading("Appendix 5: Generative AI Usage Log", level=2)
    _add_body(
        doc,
        f"In accordance with academic integrity guidelines for {TEAM_LABEL}, the table below transparently documents all Generative AI assistance across Sprints 1–3, including manual verification via code inspection, PlantUML rendering, live browser screenshots, visual PDF audits, and 28 automated pytest cases.",
    )
    _add_styled_table(
        doc,
        ["Tool & Date", "Purpose", "Prompt (Summary)", "What Was Kept or Changed", "How It Was Verified"],
        AI_LOG_ROWS,
        [1.15, 1.20, 1.35, 1.50, 1.55],
        font_size_pt=7.8,
    )

    SUBMISSION_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(str(DOCX_OUT))


# ============================================================================
# HTML / CHROME HEADLESS PDF GENERATION (PART A & PART C)
# ============================================================================
_SQL_FMT = HtmlFormatter(noclasses=True, style="friendly", nowrap=False)
_PY_FMT = HtmlFormatter(noclasses=True, style="friendly", nowrap=False)


def render_code_html(caption: str, code_text: str, lang: str = "python") -> str:
    lexer = SqlLexer() if lang == "sql" else PythonLexer()
    highlighted = highlight(code_text, lexer, _PY_FMT if lang == "python" else _SQL_FMT)
    # Tighten Pygments pre styling
    highlighted = highlighted.replace(
        '<div class="highlight"',
        '<div class="highlight code-inner"',
        1,
    )
    return (
        f'<div class="code-card">'
        f'<div class="code-cap">{html_lib.escape(caption)}</div>'
        f"{highlighted}"
        f"</div>"
    )


def render_table_html(
    headers: list[str],
    rows: Iterable[Iterable[str]],
    col_widths: list[str] | None = None,
    compact: bool = False,
) -> str:
    cls = "data-table compact" if compact else "data-table"
    colgroup = ""
    if col_widths:
        cols = "".join(f'<col style="width:{w};">' for w in col_widths)
        colgroup = f"<colgroup>{cols}</colgroup>"
    ths = "".join(f"<th>{html_lib.escape(h)}</th>" for h in headers)
    trs: list[str] = []
    for row in rows:
        tds: list[str] = []
        for idx, val in enumerate(row):
            escaped = html_lib.escape(str(val))
            if idx > 0:
                escaped = re.sub(r"([_/])", r"\1<wbr>", escaped)
            txt = escaped.replace("\n", "<br>")
            if str(val).strip() == "PASS":
                tds.append(f'<td class="pass-cell">{txt}</td>')
            elif idx == 0:
                tds.append(f'<td class="key-cell">{txt}</td>')
            else:
                tds.append(f"<td>{txt}</td>")
        trs.append(f"<tr>{''.join(tds)}</tr>")
    return f'<table class="{cls}">{colgroup}<thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table>'


def render_figure_html(
    key: str,
    caption: str,
    max_height_mm: int = 105,
    landscape: bool = False,
) -> str:
    uri = img_data_uri(IMG_PATHS[key])
    img_cls = "fig-img fig-land" if landscape else "fig-img"
    return (
        f'<div class="figure-card">'
        f'<img class="{img_cls}" style="max-height:{max_height_mm}mm;" src="{uri}" alt="{html_lib.escape(caption)}"/>'
        f'<div class="fig-cap">{html_lib.escape(caption)}</div>'
        f"</div>"
    )


COMMON_CSS = """
@page {
    size: A4 portrait;
    margin: 16mm 16mm 20mm 16mm;
}
@page landscape_page {
    size: A4 landscape;
    margin: 12mm 14mm 17mm 14mm;
}
* { box-sizing: border-box; }
body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 9.5pt;
    line-height: 1.44;
    color: #1E293B;
    margin: 0;
    padding: 0;
}
h1 {
    font-size: 15pt;
    font-weight: 700;
    color: #0F2744;
    border-bottom: 2px solid #0F2744;
    padding-bottom: 4px;
    margin: 0 0 10px 0;
    break-after: avoid;
    page-break-after: avoid;
}
h2 {
    font-size: 12pt;
    font-weight: 700;
    color: #0F2744;
    margin: 14px 0 6px 0;
    break-after: avoid;
    page-break-after: avoid;
}
h3 {
    font-size: 10.5pt;
    font-weight: 700;
    color: #1E3A5F;
    margin: 11px 0 5px 0;
    break-after: avoid;
    page-break-after: avoid;
}
p { margin: 0 0 7px 0; text-align: left; }
p.lead-in { break-after: avoid; page-break-after: avoid; margin-bottom: 4px; }
ul { margin: 0 0 8px 0; padding-left: 18px; }
li { margin-bottom: 3px; }
a { color: #1D4ED8; text-decoration: none; }
.page-break { page-break-before: always; break-before: page; }
.landscape-section { page: landscape_page; page-break-before: always; break-before: page; }
.portrait-resume { page-break-before: always; break-before: page; }

.callout {
    background: #EFF6FF;
    border: 1px solid #CBD5E1;
    border-left: 4px solid #0F2744;
    border-radius: 4px;
    padding: 9px 12px;
    margin: 8px 0 11px 0;
    break-inside: avoid;
    page-break-inside: avoid;
}
.callout-title {
    font-weight: 700;
    font-size: 9.6pt;
    color: #0F2744;
    margin-bottom: 4px;
}
.callout ul { margin: 0; padding-left: 16px; }
.callout li { font-size: 9pt; margin-bottom: 2px; }

.data-table {
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0 11px 0;
    font-size: 8.2pt;
    line-height: 1.32;
    table-layout: fixed;
    word-wrap: break-word;
    overflow-wrap: break-word;
}
.data-table.compact { font-size: 7.4pt; line-height: 1.26; }
.data-table thead { display: table-header-group; }
.data-table tr { break-inside: avoid; page-break-inside: avoid; }
.data-table th {
    background: #0F2744;
    color: #FFFFFF;
    font-weight: 700;
    text-align: left;
    padding: 5.5px 6px;
    border: 1px solid #0F2744;
    vertical-align: middle;
}
.data-table td {
    padding: 4.5px 6px;
    border: 1px solid #CBD5E1;
    vertical-align: top;
    color: #1E293B;
}
.data-table tbody tr:nth-child(even) td { background: #F4F7FA; }
.data-table td.key-cell { font-weight: 700; color: #0F2744; }
.data-table td.pass-cell { font-weight: 700; color: #166534; background: #F0FDF4 !important; text-align: center; }

.figure-card {
    text-align: center;
    border: 1px solid #E2E8F0;
    background: #FFFFFF;
    border-radius: 4px;
    padding: 7px 8px;
    margin: 7px 0 11px 0;
    break-inside: avoid;
    page-break-inside: avoid;
}
.fig-img {
    max-width: 100%;
    width: auto;
    height: auto;
    display: block;
    margin: 0 auto 5px auto;
}
.fig-land {
    max-width: 100%;
    max-height: 152mm !important;
}
.fig-cap {
    font-size: 8.4pt;
    font-weight: 700;
    font-style: italic;
    color: #334155;
}

.code-card {
    margin: 6px 0 10px 0;
    border: 1px solid #CBD5E1;
    border-left: 3.5px solid #0D9488;
    border-radius: 4px;
    background: #F8FAFC;
    overflow: hidden;
    break-inside: avoid;
    page-break-inside: avoid;
}
.code-cap {
    background: #E2E8F0;
    color: #0F2744;
    font-weight: 700;
    font-size: 8.2pt;
    padding: 4px 8px;
    border-bottom: 1px solid #CBD5E1;
}
.code-inner pre {
    margin: 0;
    padding: 6px 8px;
    font-family: "SFMono-Regular", Menlo, Consolas, monospace;
    font-size: 6.7pt;
    line-height: 1.28;
    white-space: pre-wrap;
    word-break: break-word;
    background: #F8FAFC !important;
}
.code-card.allow-split {
    break-inside: auto;
    page-break-inside: auto;
}
"""


def build_part_c_html(
    layer_rows: list[tuple[str, str, int, int, str]],
    total_files: int,
    total_loc: int,
    ssd_rows: list[list[str]],
    t_rows: list[list[str]],
    nfr_rows: list[list[str]],
) -> str:
    """Build complete HTML for Part C (Sections IV, V, Conclusions, References, Appendices 1–5)."""
    dr_tbl = render_table_html(
        ["Ref ID", "Area", "Part 2 Baseline", "Part 3 Refinement & Engineering Rationale"],
        DR_ROWS,
        ["8%", "19%", "26%", "47%"],
        compact=True,
    )
    sub_cls_tbl = render_table_html(
        ["Layer", "Subsystem Classes / Modules", "Implementation Path", "Owning Scope"],
        SUBSYSTEM_CLASS_ROWS,
        ["16%", "42%", "23%", "19%"],
    )
    pkg_tbl = render_table_html(
        ["Package / Layer", "Allowed Dependencies", "Forbidden Dependencies", "Architectural Responsibility"],
        PACKAGE_ROWS,
        ["22%", "20%", "20%", "38%"],
        compact=True,
    )
    erd_tbl = render_table_html(
        ["#", "Domain Class", "SQL Table", "Primary Key", "Foreign Keys & Constraints", "UCs"],
        ERD_MAPPING_ROWS,
        ["4%", "18%", "19%", "16%", "31%", "12%"],
        compact=True,
    )
    idx_tbl = render_table_html(
        ["Index Name", "Indexed Table & Columns", "Performance & NFR Purpose"],
        DB_INDEX_ROWS,
        ["28%", "30%", "42%"],
        compact=True,
    )
    ssd_tbl = render_table_html(
        ["#", "UC", "SSD Operation / Message", "REST API Endpoint", "WF Badge", "High-Fi Screen & Element", "Output / Guard"],
        ssd_rows,
        ["4%", "6%", "19%", "17%", "10%", "22%", "22%"],
        compact=True,
    )
    seed_tbl = render_table_html(
        ["Seed Group", "Rows", "Summary of Seeded HCMC Records (sql/03_sample_data.sql)"],
        SAMPLE_DATA_ROWS,
        ["24%", "10%", "66%"],
        compact=True,
    )
    metric_rows = [
        [name, path_s, str(fc), f"{loc:,}", desc] for name, path_s, fc, loc, desc in layer_rows
    ] + [["TOTAL SUBSYSTEM", "src/ + sql/ + tests/", str(total_files), f"{total_loc:,}", "Complete full-stack OFDH subsystem + automated test & benchmark suite."]]
    metric_tbl = render_table_html(
        ["Architectural Layer", "Directory / Files", "Files", "LOC", "Key Implemented Responsibilities"],
        metric_rows,
        ["18%", "20%", "7%", "9%", "46%"],
        compact=True,
    )
    e2e_tbl = render_table_html(
        ["Stage & Use Case", "HTTP Endpoint", "Scenario Input", "Verified Cross-Layer State & Post-Conditions"],
        E2E_STEP_ROWS,
        ["18%", "23%", "26%", "33%"],
        compact=True,
    )
    trace_tbl = render_table_html(
        ["Req ID", "Capability Scope", "Implemented Classes / Modules", "Verified Tests", "Status"],
        FR_NFR_TRACEABILITY_ROWS,
        ["14%", "24%", "34%", "20%", "8%"],
        compact=True,
    )
    sprint_tbl = render_table_html(
        ["Sprint", "Story Points", "Effort / Tasks", "Key Delivered Milestones", "Status"],
        SPRINT_SUMMARY_ROWS,
        ["19%", "17%", "16%", "37%", "11%"],
        compact=True,
    )
    t_tbl = render_table_html(
        ["Test ID", "UC", "Post-condition Tested", "Input / Steps", "Expected Result", "Actual Result", "Verdict"],
        t_rows,
        ["7%", "6%", "22%", "17%", "18%", "22%", "8%"],
        compact=True,
    )
    nfr_tbl = render_table_html(
        ["NFR", "Requirement Target", "Measurement Method", "Measured Result", "Verdict"],
        nfr_rows,
        ["8%", "24%", "28%", "32%", "8%"],
        compact=True,
    )
    dep_tbl = render_table_html(
        ["Step", "Command", "Verification & Runtime Outcome"],
        DEPLOYMENT_CMD_ROWS,
        ["18%", "40%", "42%"],
    )
    demo_tbl = render_table_html(
        ["Demo Step", "Target URL / Tab", "Live Actions & Observable System Behavior"],
        DEMO_WALKTHROUGH_ROWS,
        ["17%", "22%", "61%"],
        compact=True,
    )
    contrib_tbl = render_table_html(
        ["Team Member", "Student ID", "Assigned Use Cases & Components", "Share", "Signature / Date"],
        [
            [
                "Le Trung Hung\n(Team A1; formerly Team F12 in Part 2)",
                "522H0032",
                "UC1 Place an Order; UC2 Manage Hubs and Kitchen Capacity; UC3 Confirm or Reject an Incoming Order; UC4 Produce Management Reports; Integrated UML 2.5.1 Models with Activation Bars (Figures 4.1–4.7), 11-Table SQL DDL/Seed, 4-Layer FastAPI/SQLite Backend (26 REST paths / 27 operations), Fresh Saigon Emerald Storefront v3.1 & Figma Kit, 28 Automated Pytest / 5-NFR Benchmarks, 20+ Meaningful Git Commits (Release v2.0), Team & Self-Assessment Marking Workbooks, Final Slides/Video/Transcript, and Final Report.",
                "100%",
                "Le Trung Hung (522H0032) — Signed Electronically for Final Submission (Dec 2026)",
            ]
        ],
        ["18%", "12%", "41%", "7%", "22%"],
    )
    ai_tbl = render_table_html(
        ["Tool & Date", "Purpose", "Prompt (Summary)", "What Was Kept or Changed", "How It Was Verified"],
        AI_LOG_ROWS,
        ["17%", "17%", "20%", "23%", "23%"],
        compact=True,
    )

    sql_create_db = render_code_html(
        "i. Create Database — sql/01_create_database.sql (Lines 1–21 | Author: Le Trung Hung – 522H0032)",
        read_lines("sql/01_create_database.sql", 1, 21),
        lang="sql",
    )
    sql_tables_1 = render_code_html(
        "ii. Create Tables (Hubs & Kitchen Capacity) — sql/02_create_tables.sql (Lines 1–43 | Author: Le Trung Hung – 522H0032)",
        read_lines("sql/02_create_tables.sql", 1, 43),
        lang="sql",
    )
    sql_tables_2 = render_code_html(
        "ii. Create Tables (Orders, Order Lines, DR-01 Payment Tx, Audit Logs & 5 Indexes) — sql/02_create_tables.sql",
        read_lines("sql/02_create_tables.sql", 91, 170)
        + "\n...\n"
        + read_lines("sql/02_create_tables.sql", 174, 221),
        lang="sql",
    )
    sql_seed = render_code_html(
        "iii. Sample Data Excerpt — sql/03_sample_data.sql (HCMC Hubs, Capacity, Vouchers, Orders & Payment Transactions)",
        read_lines("sql/03_sample_data.sql", 1, 31)
        + "\n...\n"
        + read_lines("sql/03_sample_data.sql", 65, 97)
        + "\n...\n"
        + read_lines("sql/03_sample_data.sql", 195, 207),
        lang="sql",
    )

    code_1 = render_code_html(
        "Excerpt 1 — Domain Invariants, PII Masking & Exact Decimal Quotation (src/domain/entities.py | Author: 522H0032)",
        read_lines("src/domain/entities.py", 1, 9)
        + "\n...\n"
        + read_lines("src/domain/entities.py", 40, 83)
        + "\n...\n"
        + read_lines("src/domain/entities.py", 416, 459),
    )
    code_2 = render_code_html(
        "Excerpt 2 — UC1 OrderController.submit_order() with DR-01 Two-Phase Persist-Before-Gateway (src/controller/order_controller.py)",
        read_lines("src/controller/order_controller.py", 392, 488),
    )
    code_3 = render_code_html(
        "Excerpt 3 — UC2 HubController.suspend_hub() & archive_hub() with FR-09 Guard (src/controller/hub_controller.py)",
        read_lines("src/controller/hub_controller.py", 194, 252)
        + "\n...\n"
        + read_lines("src/controller/hub_controller.py", 301, 360),
    )
    code_4 = render_code_html(
        "Excerpt 4 — UC3 Atomic BEGIN IMMEDIATE Transaction & KitchenController.confirm_order() (src/dao/db.py & kitchen_controller.py)",
        "# src/dao/db.py — Atomic Transaction Context Manager (NFR-03)\n"
        + read_lines("src/dao/db.py", 46, 62)
        + "\n\n# src/controller/kitchen_controller.py — Atomic Confirm + Fault-Injection Rollback Hook\n"
        + read_lines("src/controller/kitchen_controller.py", 136, 224),
    )
    code_5 = render_code_html(
        "Excerpt 5 — UC4 Integer-Xu Aggregation & Report Generation (src/dao/report_dao.py & report_controller.py)",
        "# src/dao/report_dao.py — NFR-02 (<3s @ 50k) & NFR-05 (VND 0.00 Delta)\n"
        + read_lines("src/dao/report_dao.py", 172, 243)
        + "\n\n# src/controller/report_controller.py — Criteria Guard & Audit Log Persistence\n"
        + read_lines("src/controller/report_controller.py", 258, 295),
    )
    code_e2e = render_code_html(
        "Verified Automated End-to-End Integration Assertions (tests/test_integration_e2e.py | PASS)",
        read_lines("tests/test_integration_e2e.py", 14, 151),
    )

    refs_html = "".join(f"<p style='margin-bottom:4px;'>{html_lib.escape(r)}</p>" for r in REFERENCES_LIST)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>SaigonBite OFDH — Part 3 Sections IV &amp; V</title>
<style>{COMMON_CSS}</style>
</head>
<body>

<h1>IV. System Requirements Implementation (10 marks)</h1>

<div class="callout">
  <div class="callout-title">Team Identification &amp; Authorship Notice</div>
  <ul>
    <li><strong>Team:</strong> {html_lib.escape(TEAM_LABEL)}</li>
    <li><strong>Author:</strong> {html_lib.escape(AUTHOR_LABEL)} — Solo contributor owning UC1, UC2, UC3, and UC4 end-to-end.</li>
    <li><strong>Repository &amp; Release:</strong> <a href="{REPO_URL}">{REPO_URL}</a> (Tag <code>v2.0</code> — 20+ commits)</li>
  </ul>
</div>

<h2>4.1 Design Classes for the Subsystem</h2>
<p>In Sprint 2, the four per-use-case Three-Layer Design Class Diagrams from Part 2 (Figures 3.2, 3.4, 3.6, and 3.8) were consolidated into one unified Subsystem Final Design Class Diagram (Figure 4.1) and implemented across a four-layer Python 3.14 / FastAPI / SQLite architecture. Every domain class, controller method, Pydantic v2 DTO, FastAPI boundary router, and parameterized DAO preserves exact signature parity across UC1–UC4.</p>
{sub_cls_tbl}
<p><strong>Design Refinement Log (Part 2 &rarr; Part 3):</strong> Six architectural refinements (<code>DR-01</code> through <code>DR-06</code>) were frozen in <code>docs/CONTRACTS.md</code> to close gaps documented in Part 2 Section 2.3.5:</p>
{dr_tbl}
{render_figure_html("fig4_1", "Figure 4.1 — Integrated Subsystem Final Design Class Diagram (UC1–UC4 Combined) (Author: Le Trung Hung – 522H0032). (Full-size landscape view in Appendix 3.)", max_height_mm=112)}

<h2>4.2 Package Diagram for the Subsystem</h2>
<p>The subsystem enforces strict top-down dependency layering (Figure 4.2), isolating presentation (<code>src.view</code>), REST boundaries (<code>src.api</code>), application orchestration (<code>src.controller</code>), data contracts (<code>src.dto</code>), pure business rules (<code>src.domain</code>), and SQLite persistence (<code>src.dao</code> + <code>sql/</code>).</p>
{render_figure_html("fig4_2", "Figure 4.2 — Subsystem Architecture Package Diagram (Author: Le Trung Hung – 522H0032).", max_height_mm=105)}
{pkg_tbl}

<h2>4.3 Implementation</h2>

<h3>4.3.1 Map Persistent Objects to the Tables in a Database</h3>
<p>All persistent domain objects from Figure 4.1 map directly to an 11-table relational SQLite schema (<code>sql/02_create_tables.sql</code>, Figure 4.3). Monetary columns use <code>NUMERIC(12,2)</code> paired with Python <code>Decimal(0.01)</code> quantization (NFR-05), foreign-key integrity is enforced on every connection via <code>PRAGMA foreign_keys = ON</code>, and five composite/lookup indexes guarantee sub-3-second analytics over 50,000+ orders (NFR-02).</p>
{render_figure_html("fig4_3", "Figure 4.3 — Relational Database Entity-Relationship Diagram (11 Tables & 5 Indexes) (Author: Le Trung Hung – 522H0032).", max_height_mm=108)}
{erd_tbl}
{idx_tbl}

<h3>4.3.2 Modifying Sequence Diagrams</h3>
<p>Part 2 design sequence diagrams (Figures 3.1, 3.3, 3.5, and 3.7) were updated into implementation-accurate Modified Sequence Diagrams with Data Access (Figures 4.4–4.7), explicitly illustrating FastAPI router dispatch (<code>uc1_routes..uc4_routes</code>), <code>DatabaseManager.transaction()</code> blocks (<code>BEGIN IMMEDIATE / COMMIT / ROLLBACK</code>), parameterized SQL statements in each DAO, and refinements <code>DR-01..DR-05</code>:</p>
<ul>
  <li><strong>UC1 (Figure 4.4 — DR-01, DR-02, DR-03):</strong> Adds <code>PaymentDAO</code> and two-phase persist-before-gateway ordering so declined ONLINE orders stay persisted in <code>PendingPayment</code> with a 10-minute <code>retry_deadline</code>, alongside Haversine GPS distance and Local/Tourist channel validation.</li>
  <li><strong>UC2 (Figure 4.5 — DR-04):</strong> Shows atomic SQL across <code>hubs</code>, <code>kitchen_capacity</code>, default <code>hub_menu_availability</code> provisioning, and immutable <code>admin_audit_logs</code> rows for <code>CREATE_HUB</code>, <code>UPDATE_HUB</code>, <code>SUSPEND_HUB</code>, <code>ACTIVATE_HUB</code>, and <code>ARCHIVE_HUB</code>.</li>
  <li><strong>UC3 (Figure 4.6 — NFR-03, NFR-04, DR-05):</strong> Captures backend PII masking inside <code>KitchenController</code>, fault-injection <code>ROLLBACK</code> across <code>orders</code> and <code>kitchen_capacity</code>, <code>RefundPending</code> synchronization, and Fulfilment Simulator <code>decrement_load()</code>.</li>
  <li><strong>UC4 (Figure 4.7 — NFR-02, NFR-05):</strong> Documents index-friendly half-open predicates <code>[start_date, end_date + 1 day)</code>, integer <code>xu</code> (1/100 VND) SQL aggregation, <code>report_audit_logs</code> persistence, and restart-resilient PDF/CSV rebuilds.</li>
</ul>
{render_figure_html("fig4_4", "Figure 4.4 — Modified Multilayer Sequence Diagram with Data Access: UC1 Place an Order (Author: Le Trung Hung – 522H0032).", max_height_mm=195)}
{render_figure_html("fig4_5", "Figure 4.5 — Modified Multilayer Sequence Diagram with Data Access: UC2 Manage Hubs & Capacity (Author: Le Trung Hung – 522H0032).", max_height_mm=195)}
{render_figure_html("fig4_6", "Figure 4.6 — Modified Multilayer Sequence Diagram with Data Access: UC3 Confirm or Reject Order (Author: Le Trung Hung – 522H0032).", max_height_mm=195)}
{render_figure_html("fig4_7", "Figure 4.7 — Modified Multilayer Sequence Diagram with Data Access: UC4 Produce Management Reports (Author: Le Trung Hung – 522H0032).", max_height_mm=185)}

<h3>4.3.3 UI Design</h3>
<p>The interface implements the <em>SaigonBite Culinary OS (v2.0 — Multi-Persona Adaptive UI/UX)</em> system, progressing systematically across all four required design stages (Sketch &rarr; Wireframe &rarr; Mockup &rarr; Interactive Prototype) in Figma and implemented 1:1 in <code>src/view/</code>.</p>
<div class="callout">
  <div class="callout-title">Figma Design File &amp; Interactive Prototype References (Author: Le Trung Hung – 522H0032)</div>
  <ul>
    <li><strong>Figma Design URL:</strong> <a href="{FIGMA_DESIGN_URL}">{FIGMA_DESIGN_URL}</a></li>
    <li><strong>Interactive Prototype URL:</strong> <a href="{FIGMA_PROTO_URL}">{FIGMA_PROTO_URL}</a></li>
    <li><strong>Design System:</strong> 3 Figma Pages (<code>00 · Design System &amp; Tokens</code> with 29 color variables &amp; 8 reusable components, <code>01 · Sketch &rarr; Wireframe</code>, <code>02 · Mockups &amp; Prototype</code> across 1440&times;900 desktop + 390&times;844 iPhone 15 mobile).</li>
    <li><strong>Adaptive Personas:</strong> Fresh Saigon Emerald Customer Storefront (<code>#F7FAF8</code> / <code>#00B14F</code> / <code>#009944</code>), 1-Click Role-Based Staff Sign-In (<code>ADMIN-522H0032</code>, <code>KDS-HUB1</code>, <code>MGR-OPS</code>), Obsidian Dark KDS (<code>#0B1120</code> / Emerald <code>#10B981</code>), and Executive Bento Ops &amp; BI (<code>#F8FAFC</code> / Cobalt <code>#2563EB</code>).</li>
  </ul>
</div>
{render_figure_html("fig4_8", "Figure 4.8 — UI Stage 1: Lo-Fi Sketch — UC1 Customer Ordering (Author: Le Trung Hung – 522H0032).", max_height_mm=92)}
{render_figure_html("fig4_9", "Figure 4.9 — UI Stage 2: Mid-Fi Wireframe — UC1 Checkout with SSD Badges ①–④ (Author: Le Trung Hung – 522H0032).", max_height_mm=96)}
{render_figure_html("fig4_10", "Figure 4.10 — UI Stage 3: High-Fi Mockup UC1-A — Consumer Culinary Warm & Quiet -5% (Author: Le Trung Hung – 522H0032).", max_height_mm=96)}
{render_figure_html("fig4_11", "Figure 4.11 — UI Stage 3: High-Fi Mockup UC3-A — Obsidian Dark KDS with NFR-04 PII Shield (Author: Le Trung Hung – 522H0032).", max_height_mm=96)}
{render_figure_html("fig4_12", "Figure 4.12 — UI Stage 3: High-Fi Mockup UC4-A — Executive Bento BI Dashboard (Author: Le Trung Hung – 522H0032).", max_height_mm=96)}
<div class="callout">
  <div class="callout-title">UI Iteration Note (Sprint 2 Refinement: Figma v2.0 Prototype &rarr; Live Storefront v3.1 Fresh Emerald)</div>
  <ul>
    <li><strong>Figma v2.0 Baseline (Figures 4.8–4.12):</strong> Established the 4-stage UX progression (Sketch &rarr; Wireframe &rarr; Mockup &rarr; Clickable Prototype) and verified 15-row SSD-to-UI traceability using the initial warm coral palette (<code>#E54826</code>).</li>
    <li><strong>Sprint 2 Live Usability Upgrade (v3.1, Figures 5.1–5.4):</strong> During final Sprint 2 UX review, the live web application evolved to <strong>Fresh Saigon Emerald</strong> (<code>#00B14F</code> / <code>#F7FAF8</code>), elevated UC1 to a food-first multi-brand storefront with local WebP photography, isolated internal roles behind <strong>1-Click Staff Sign-In</strong> (Administrator / Kitchen Staff / Operations Manager), and moved QA triggers into a hidden <strong>Demo Tools Drawer (<code>Ctrl+Shift+D</code>)</strong> — preserving 100% parity with all 15 SSD operations and REST APIs below.</li>
  </ul>
</div>
<p class="lead-in"><strong>Complete 15-Row SSD-to-UI Traceability Matrix (UC1–UC4):</strong></p>
{ssd_tbl}

<h3>4.3.4 SQL Code</h3>
<p>The database layer comprises three reproducible SQL scripts under <code>sql/</code>: database/PRAGMA setup, 11-table relational DDL with <code>CHECK</code> constraints and 5 performance indexes, and a complete HCMC seed dataset.</p>
{sql_create_db}
{sql_tables_1}
{sql_tables_2}
<p>Tables <code>virtual_brands</code>, <code>menu_items</code>, <code>hub_menu_availability</code>, and <code>vouchers</code> are similarly created in <code>sql/02_create_tables.sql</code> (lines 45–90) with bilingual columns and <code>NUMERIC(12,2)</code> pricing.</p>
{seed_tbl}
{sql_seed}

<h3>4.3.5 Software Classes Method Code</h3>
<p>The production source code is published at <a href="{REPO_URL}">{REPO_URL}</a> (Release Tag <a href="{RELEASE_TAG_URL}"><code>v2.0</code></a>), comprising <strong>{total_loc:,} lines across {total_files} files</strong> authored by {html_lib.escape(AUTHOR_LABEL)}:</p>
{metric_tbl}
{code_1}
{code_2}
{code_3}
{code_4}
{code_5}

<h3>4.3.6 Integration of Use Cases</h3>
<p>All four use cases operate together over shared SQLite tables and REST contracts, verified end-to-end by <code>tests/test_integration_e2e.py::test_e2e_uc2_uc1_uc3_uc4_full_lifecycle</code> (<strong>PASS in 0.102s</strong>):</p>
{e2e_tbl}
{code_e2e}

<div class="page-break"></div>
<h1>V. System Testing, Deployment and Demonstration (7.5 marks)</h1>

<h2>5.1 Testing: Test Plan and Test Cases</h2>
<p>System verification uses a four-tier automated <code>pytest</code> harness with isolated per-test SQLite databases (<code>tests/conftest.py</code>) and FastAPI <code>TestClient</code>: (1) Wave 1 Foundation Gate tests (2 cases), (2) 20 Post-Condition test cases <code>T-01</code>–<code>T-20</code> mapped 1:1 from Part 2 Section 2.2 (<code>tests/test_postconditions.py</code>), (3) Cross-UC E2E lifecycle integration (<code>tests/test_integration_e2e.py</code>), and (4) 5-NFR benchmark &amp; fault/privacy audits (<code>tests/test_nfrs.py</code>). All <strong>28/28 pytest cases passed</strong> (executed <code>2026-11-27T18:44:27</code> by <code>Le Trung Hung (522H0032)</code>; archived in <code>docs/test_evidence/</code>).</p>
{t_tbl}
<p class="lead-in"><strong>5-NFR Quantitative Benchmark Summary (5/5 PASS — docs/test_evidence/test_results.md):</strong></p>
{nfr_tbl}
<p class="lead-in"><strong>Requirements-to-Implementation-to-Test Traceability Matrix (FR-01–FR-13 &amp; NFR-01–NFR-05):</strong></p>
{trace_tbl}

<h2>5.2 Deployment</h2>
<p>SaigonBite OFDH deploys as a self-contained FastAPI + SQLite WAL application requiring Python 3.11+ (verified on 3.14.6) and zero external database servers. On startup, FastAPI&apos;s lifespan calls <code>DatabaseManager.ensure_initialized()</code> to automatically execute <code>sql/02_create_tables.sql</code> and <code>sql/03_sample_data.sql</code> into <code>data/saigonbite_ofdh.db</code> with WAL concurrency and foreign keys enabled.</p>
{dep_tbl}
<div class="callout">
  <div class="callout-title">Release Repository, Live UI &amp; Health Verification</div>
  <ul>
    <li><strong>GitHub Repository &amp; Release v2.0:</strong> <a href="{REPO_URL}">{REPO_URL}</a> (<a href="{RELEASE_TAG_URL}">Tag v2.0</a>)</li>
    <li><strong>Web UI (Storefront v3.1 &amp; Staff Portal):</strong> <code>http://127.0.0.1:8000/</code> &nbsp;|&nbsp; <strong>OpenAPI Swagger Docs:</strong> <code>http://127.0.0.1:8000/docs</code> (26 REST paths / 27 HTTP operations)</li>
    <li><strong>Health Probe:</strong> <code>GET /api/health</code> &rarr; <code>{{"status": "ok", "team": "Team A1", "author": "Le Trung Hung (522H0032)"}}</code></li>
    <li><strong>1-Click Reset:</strong> <code>POST /api/demo/reset</code> cleanly restores the seeded HCMC dataset and live-shift timestamps for repeatable demonstrations.</li>
  </ul>
</div>

<h2>5.3 Demonstration</h2>
<p>The live system walkthrough exercises UC1–UC4 and OpenAPI documentation across all three UI personas. High-resolution captures (2880&times;1800 @2x) from the live FastAPI + Playwright server are shown in Figures 5.1–5.5. The complete <strong>15-minute narrated Final Demonstration Video</strong> (UC1 3-Model Walkthrough &amp; Live System Demo across UC1–UC4) is delivered as <code>TeamA1_Project_for_SaigonBite.mp4</code> paired with the verbatim narration script in <code>TeamA1_Project_Transcript.txt</code> (see <code>Readme.txt</code> for the uploaded video link).</p>
{demo_tbl}
{render_figure_html("fig5_1", "Figure 5.1 — Live UC1 Consumer Ordering: HCMC OpenStreetMap, Stepper, Bilingual DishCards, Quiet -5% & SAIGON10 Quotation (1440x900 @2x).", max_height_mm=100)}
{render_figure_html("fig5_2", "Figure 5.2 — Live UC2 Admin Hub & Capacity Console: 20-Slot Segmented Load Meter & Admin Audit Log (1440x900 @2x).", max_height_mm=100)}
{render_figure_html("fig5_3", "Figure 5.3 — Live UC3 Obsidian Dark KDS: #1006 A-06 5-Min SLA Alert, NFR-04 Masked PII Inspector & Above-Fold Actions (1440x900 @2x).", max_height_mm=100)}
{render_figure_html("fig5_4", "Figure 5.4 — Live UC4 Executive BI Dashboard: 785,000 VND Net Sales, Chart.js Visuals, NFR-02 Latency & NFR-05 Delta VND 0.00 (1440x900 @2x).", max_height_mm=100)}
{render_figure_html("fig5_5", "Figure 5.5 — Live OpenAPI / Swagger UI Documentation (26 REST paths / 27 operations) at /docs (1440x900 @2x).", max_height_mm=100)}

<div class="page-break"></div>
<h1>Conclusions / Recommendations (0.25 point)</h1>
<p>Across <strong>Sprints 1–3</strong> (<strong>44/44 story points</strong>, <code>112h &rarr; 0h</code> burndown, <strong>20+ meaningful Git commits</strong>, Release Tag <a href="{RELEASE_TAG_URL}"><code>v2.0</code></a>), <strong>{html_lib.escape(TEAM_LABEL)}</strong> — authored solely by <strong>{html_lib.escape(AUTHOR_LABEL)}</strong> — delivered a complete, end-to-end verified SaigonBite OFDH subsystem spanning <strong>{total_loc:,} lines across {total_files} files</strong>. All six architectural refinements (<code>DR-01</code>–<code>DR-06</code>), 7 synchronized UML 2.5.1 models with execution activation bars, the 11-table SQLite WAL schema, Fresh Saigon Emerald Storefront v3.1 with 1-Click Staff Sign-In, the Figma 3-page kit, and the four-layer FastAPI backend (26 REST paths / 27 operations) passed <strong>28/28 automated pytest cases</strong> (20/20 post-conditions, Cross-UC E2E in <code>0.102s</code> at <code>132,750.00 VND</code> / <code>VND 0.00</code> delta, NFR-01 <code>{html_lib.escape(nfr_rows[0][3])}</code>, NFR-02 <code>{html_lib.escape(nfr_rows[1][3])}</code>, atomic NFR-03 rollback, and 0-leak NFR-04 PII masking).</p>
<p class="lead-in"><strong>Sprint Execution &amp; Velocity Summary (Synced with TeamA1_RAD_Team_Workbook.xlsx):</strong></p>
{sprint_tbl}
<p><strong>Known Limitations:</strong> (1) <em>Simulated Payment &amp; Fulfilment</em> — online payment authorization (VNPay/MoMo/Visa) and post-kitchen courier completion (<code>Delivered</code>/<code>DeliveryFailed</code>) run via deterministic local simulators rather than live third-party banking webhooks or rider mobile apps; (2) <em>Figma Starter Cloud Rate Limit vs. Live Palette</em> — Figma Starter API rate limits kept the clickable Figma prototype on the initial v2.0 coral palette (<code>#E54826</code>), while the live web application was refined to Fresh Saigon Emerald v3.1 (<code>#00B14F</code> / <code>#F7FAF8</code>) preserving 100% parity across all 15 SSD operations; and (3) <em>Single-Node Persistence</em> — SQLite WAL exceeds course scale targets by 19&times; (50,000 rows in <code>154.39 ms</code>) but targets single-host deployment rather than multi-node write clustering.</p>
<p><strong>Production Roadmap Recommendations:</strong> (1) Integrate live VNPay/MoMo/Stripe payment webhooks with HMAC signature verification, idempotency keys, and automated refund settlement callbacks for <code>RefundPending</code> orders; (2) connect real-time courier dispatch and rider GPS telemetry to automate <code>Preparing &rarr; InDelivery &rarr; Delivered</code> transitions; (3) migrate persistence to managed PostgreSQL with connection pooling (retaining exact <code>NUMERIC(12,2)</code> / <code>xu</code> invariants) and replace 1-Click Demo Staff Sign-In with JWT + RBAC authentication; and (4) synchronize Figma cloud variable tokens to Fresh Saigon Emerald v3.1 once plan limits allow and enable GitHub Actions CI/CD running <code>pytest</code> on every commit.</p>

<h1>References</h1>
{refs_html}

<div class="page-break"></div>
<h1>Appendices 1–5</h1>
<p><strong>Appendix 1 (Full-Size System Overview Diagrams):</strong> Figures 1.1 (Organization Chart), 1.2 (Gantt Chart), 1.3 (Business Process Flowchart), 1.4 (Overall Swimlane Activity Diagram), 2.1 (Subsystem Use Case Diagram), and 2.2 (Domain Model Class Diagram) — maintained from Part 2 SRS.</p>
<p><strong>Appendix 2 (Full-Size Analysis &amp; Design Diagrams):</strong> Figures 2.3–2.14 (Activity, SSD, and State Machine Diagrams for UC1–UC4) and Figures 3.1, 3.3, 3.5, 3.7 (OOD Multilayer Sequence Diagrams) — maintained from Part 2 SRS.</p>

<div class="landscape-section">
  <h2>Appendix 3: Integrated Subsystem Final DCD (Figure 4.1 Full Size)</h2>
  {render_figure_html("fig4_1", "Figure 4.1 (Full-Size Landscape) — Integrated Subsystem Final Design Class Diagram (UC1–UC4 Combined) — SaigonBite OFDH (Team A1 | Author: Le Trung Hung – 522H0032).", max_height_mm=152, landscape=True)}
</div>

<div class="portrait-resume">
  <h2>Appendix 4: Contribution Statement</h2>
  <p>This formal statement confirms the lecturer-approved single-student arrangement for <strong>{html_lib.escape(TEAM_LABEL)}</strong>. Across <strong>Sprints 1–3</strong> (<code>44/44 story points</code>, <code>112h &rarr; 0h</code>, <strong>20+ meaningful Git commits</strong>, Release Tag <a href="{RELEASE_TAG_URL}"><code>v2.0</code></a>), the sole contributor listed below designed, implemented, verified, and documented 100% of the SaigonBite OFDH subsystem and Final Submission deliverables.</p>
  {contrib_tbl}
  <div class="callout" style="margin-top:12px;">
    <div class="callout-title">Final Submission Audit &amp; Electronic Sign-Off (Team A1 — Release v2.0)</div>
    <ul>
      <li><strong>Author &amp; Student ID:</strong> Le Trung Hung (<code>522H0032</code>) — 100% ownership of UC1, UC2, UC3, and UC4.</li>
      <li><strong>Source Repository &amp; History:</strong> <a href="{REPO_URL}">{REPO_URL}</a> (<a href="{RELEASE_TAG_URL}">Tag v2.0</a>, 20+ meaningful commits).</li>
      <li><strong>Verified Engineering Evidence:</strong> 4/4 Use Cases, 7 UML 2.5.1 models with activation bars, 11-table SQLite WAL schema, 26 REST paths / 27 HTTP operations, 28/28 automated pytest PASS (5/5 NFR benchmarks PASS), Team &amp; Self-Assessment Marking Workbooks, Final Slides, Video (<code>TeamA1_Project_for_SaigonBite.mp4</code>), and Transcript.</li>
      <li><strong>Declaration &amp; Signature:</strong> I certify that all submitted models, source code, test evidence, and reports accurately represent my own work with transparent Generative AI disclosure in Appendix 5.<br/><strong>Le Trung Hung (522H0032) — Signed Electronically for Final Submission (Dec 2026)</strong></li>
    </ul>
  </div>

  <div class="page-break"></div>
  <h2>Appendix 5: Generative AI Usage Log</h2>
  <p>Transparent disclosure of Generative AI usage across <strong>Sprints 1–3</strong> for <strong>{html_lib.escape(TEAM_LABEL)}</strong> (Author: <code>522H0032</code>), alongside human review, PlantUML/PDF visual audits, and 28 automated pytest cases:</p>
  {ai_tbl}
</div>

</body>
</html>"""


def build_part_a_html(toc_entries: list[tuple[int, str, int]], total_loc: int) -> str:
    """Build exact 3-page Part A HTML (Page 1 Cover+Abstract, Page 2 IP, Page 3 Updated TOC)."""
    toc_rows_html = []
    for level, title, pno in toc_entries:
        indent = {1: "0px", 2: "15px", 3: "30px"}[level]
        weight = "700" if level == 1 else ("600" if level == 2 else "400")
        color = "#0F2744" if level == 1 else "#1E293B"
        size = "8.8pt" if level == 1 else ("8.2pt" if level == 2 else "7.8pt")
        toc_rows_html.append(
            f'<div class="toc-row" style="padding-left:{indent}; font-weight:{weight}; color:{color}; font-size:{size};">'
            f'<span class="toc-title">{html_lib.escape(title)}</span>'
            f'<span class="toc-dots"></span>'
            f'<span class="toc-page">{pno}</span>'
            f"</div>"
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>SaigonBite OFDH — Front Matter &amp; TOC</title>
<style>
@page {{
    size: A4 portrait;
    margin: 18mm 18mm 20mm 18mm;
}}
* {{ box-sizing: border-box; }}
body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 9.8pt;
    line-height: 1.45;
    color: #1E293B;
    margin: 0;
    padding: 0;
}}
.cover-wrap {{
    padding-top: 22mm;
    text-align: center;
}}
.cover-title {{
    font-size: 20pt;
    font-weight: 800;
    color: #0F2744;
    line-height: 1.25;
    margin-bottom: 8px;
}}
.cover-sub {{
    font-size: 13pt;
    color: #475569;
    margin-bottom: 22px;
}}
.cover-students-hdr {{
    font-size: 11pt;
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 6px;
}}
.cover-students {{
    font-size: 10.5pt;
    color: #1E293B;
    margin-bottom: 20px;
}}
.meta-table {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 18px;
    font-size: 9pt;
    text-align: left;
}}
.meta-table th {{
    background: #1B4570;
    color: #FFFFFF;
    padding: 7px 9px;
    border: 1px solid #1B4570;
    text-align: center;
}}
.meta-table td {{
    padding: 9px 9px;
    border: 1px solid #CBD5E1;
    vertical-align: top;
}}
.abstract-box {{
    width: 100%;
    border-collapse: collapse;
    text-align: left;
    margin-bottom: 14px;
}}
.abstract-box th {{
    background: #1B4570;
    color: #FFFFFF;
    padding: 6px 10px;
    text-align: center;
    font-size: 10pt;
}}
.abstract-box td {{
    padding: 10px 12px;
    border: 1px solid #CBD5E1;
    font-size: 9.5pt;
    line-height: 1.45;
}}
.team-note {{
    background: #EFF6FF;
    border: 1px solid #CBD5E1;
    border-left: 4px solid #0F2744;
    padding: 7px 11px;
    text-align: left;
    font-size: 8.8pt;
    color: #0F2744;
}}
.page-break {{ page-break-before: always; break-before: page; }}
h1 {{
    font-size: 15pt;
    font-weight: 700;
    color: #0F2744;
    border-bottom: 2px solid #0F2744;
    padding-bottom: 4px;
    margin: 0 0 12px 0;
}}
.ip-body p {{ margin: 0 0 10px 0; font-size: 9.8pt; line-height: 1.5; }}
.toc-list {{ margin-top: 4px; }}
.toc-row {{
    display: flex;
    align-items: baseline;
    line-height: 1.24;
    margin-bottom: 1.0px;
}}
.toc-title {{ flex: 0 1 auto; white-space: nowrap; }}
.toc-dots {{
    flex: 1 1 auto;
    border-bottom: 1px dotted #94A3B8;
    margin: 0 6px;
    min-width: 14px;
}}
.toc-page {{ flex: 0 0 auto; font-variant-numeric: tabular-nums; }}
</style>
</head>
<body>

<div class="cover-wrap">
  <div class="cover-title">SAIGONBITE — ONLINE FOOD DELIVERY HUB PLATFORM (OFDH)</div>
  <div class="cover-sub">Requirements Analysis &amp; Design (RAD) – Sem01_2627</div>
  <div class="cover-students-hdr">By Students:</div>
  <div class="cover-students">1. 522H0032 : Le Trung Hung (Solo contributor; owns UC1–UC4 under lecturer-approved arrangement)</div>

  <table class="meta-table">
    <thead>
      <tr>
        <th style="width:24%;">Reference</th>
        <th style="width:24%;">Audience</th>
        <th style="width:24%;">Document version</th>
        <th style="width:28%;">Outcome</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>TeamA1_BRS_SRS_for_SaigonBite</strong><br/><span style="font-size:8pt;color:#475569;">Repo: SaigonBite-OFDH-TeamA1</span></td>
        <td>Mr. Pham Thai Ky Trung</td>
        <td><strong>v3.0 – 7 December 2026</strong><br/>Final Submission (Sprint 3 | Tag v2.0)</td>
        <td>Business Requirements Specification (BRS), Software Requirements Specification (SRS), Subsystem Implementation &amp; System Testing</td>
      </tr>
    </tbody>
  </table>

  <table class="abstract-box">
    <thead><tr><th>Abstract</th></tr></thead>
    <tbody><tr><td>
      This report documents the business requirements, system analysis, object-oriented design, full-stack implementation, and verification of the four-use-case SaigonBite Online Food Delivery Hub Platform (OFDH) subsystem developed by <strong>Team A1</strong> (formerly Team F12 in Part 2; sole contributor <strong>Le Trung Hung — 522H0032</strong>). The selected use cases span customer quotation, voucher validation, and order submission (UC1), cloud-kitchen hub and capacity administration (UC2), kitchen order confirmation/rejection with atomic load updates and PII masking (UC3), and executive management reporting with CSV/PDF export (UC4). The Final Submission (Sprint 3, Release Tag <code>v2.0</code>) integrates the Executive Summary, 7 synchronized UML 2.5.1 models with execution activation bars, an 11-table SQLite WAL database &amp; ERD, the Figma 3-page UI/UX kit, Fresh Saigon Emerald Storefront v3.1 with 1-Click Staff Sign-In, {total_loc:,} lines of Python/FastAPI/SQL/Test code (26 REST paths / 27 operations), and 28/28 automated pytest verification including 5 quantitative NFR benchmarks.
    </td></tr></tbody>
  </table>

  <div class="team-note">
    <strong>Team Identification Note:</strong> Team A1 (formerly Team F12 in Part 2; GitHub repository: <code>SaigonBite-OFDH-TeamA1</code>, Release Tag <code>v2.0</code>). Pages 4–49 preserve the approved Part 2 BRS/SRS baseline with Page 4 completed as the Final Executive Summary; Pages 1–3 and 50+ deliver the complete Final Submission (Sprint 3 — Dec 2026).
  </div>
</div>

<div class="page-break"></div>
<div class="ip-body">
  <h1>Intellectual Property</h1>
  <p><strong>Copyright 2026 Team A1 (Le Trung Hung — 522H0032; formerly Team F12 in Part 2).</strong></p>
  <p>The following documentation, the content therein and/or the presentation of its information is proprietary to and embodies the confidential processes, designs, technologies and otherwise of Team A1. All copyright, trademarks, trade names, patents, industrial designs, and other intellectual property rights contained herein are, unless otherwise specified, the exclusive property of Team A1 (Le Trung Hung — 522H0032).</p>
  <p>The ideas, concepts and/or their application, embodied within this documentation remain and constitute items of intellectual property which nevertheless belong to Team A1.</p>
  <p>The information (including, but by no means limited to, data, drawings, specification, documentation, software listings, source and/or object code) shall not be disclosed, manipulated, disseminated or otherwise in any manner inconsistent with the nature and/or conditions under which this documentation has been issued.</p>
  <p>The information contained herein is believed to be accurate and reliable. Team A1 accepts no responsibility for its use in any way whatsoever. Team A1 shall not be liable for any expenses, damages and/or related costs which may result from the use of the information contained herein.</p>
  <p>The information contained herein is subject to change without notice.</p>
  <p>All Rights Reserved. Copyright herein is expressly protected at common law, statute and under various International and Multi-National Treatises (including, but by no means limited to, the Berne Convention for the Protection of Literary and Artistic Works).</p>
</div>

<div class="page-break"></div>
<h1>Table of Contents</h1>
<div class="toc-list">
  {"".join(toc_rows_html)}
</div>

</body>
</html>"""


def render_html_to_pdf(html_content: str, out_pdf: Path, work_dir: Path, stem: str) -> None:
    """Render an HTML document to PDF using headless Google Chrome."""
    html_path = work_dir / f"{stem}.html"
    html_path.write_text(html_content, encoding="utf-8")
    cmd = [
        str(CHROME_BIN),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={out_pdf}",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def find_page_indices(reader: pypdf.PdfReader, markers: dict[str, str], default_idx: int = 0) -> dict[str, int]:
    """Locate 0-indexed page numbers for exact heading lines (or normalized substrings) inside a PDF."""
    found: dict[str, int] = {}
    pages_lines = [[ln.strip() for ln in (page.extract_text() or "").splitlines() if ln.strip()] for page in reader.pages]
    pages_norm = [" ".join(lines) for lines in pages_lines]
    for key, needle in markers.items():
        idx = None
        for p_idx, lines in enumerate(pages_lines):
            if any(ln == needle or ln.startswith(needle) for ln in lines):
                idx = p_idx
                break
        if idx is None:
            for p_idx, norm in enumerate(pages_norm):
                if needle in norm:
                    idx = p_idx
                    break
        found[key] = default_idx if idx is None else idx
    return found


def make_part2_patch_overlay(
    width_pt: float,
    height_pt: float,
    page_num: int,
    is_exec_summary: bool = False,
    is_sec1_vision: bool = False,
    total_loc: int = 0,
    total_files: int = 0,
) -> pypdf.PageObject:
    """Mask legacy Part 2 'Team F12' footer (and Page 4/5 draft notices), stamping uniform A4 Team A1 footer."""
    buf = io.BytesIO()
    c = rl_canvas.Canvas(buf, pagesize=(width_pt, height_pt))
    c.saveState()

    # White-out scaled Part 2 bottom footer band (~y=68..84pt on A4 after Letter->A4 scale+translate)
    c.setFillColor(rl_colors.white)
    c.rect(70.0, 65.0, width_pt - 140.0, 24.0, fill=1, stroke=0)

    # On Page 4 (Executive Summary), replace draft placeholder with complete publication-grade Executive Summary
    if is_exec_summary:
        # Clean white-out beneath 'Executive Summary (0.25 point)' heading at y=741.8
        c.setFillColor(rl_colors.white)
        c.rect(48.0, 65.0, width_pt - 96.0, 671.0, fill=1, stroke=0)

        x_left = 54.7
        content_w = 486.0
        cursor_y = 733.0

        # Subtle navy accent divider beneath the Part 2 heading
        c.setStrokeColor(rl_colors.HexColor("#1B3B6F"))
        c.setLineWidth(1.2)
        c.line(x_left, cursor_y, x_left + content_w, cursor_y)
        cursor_y -= 9.0

        # Compact metadata banner strip
        banner_h = 28.0
        banner_y = cursor_y - banner_h
        c.setFillColor(rl_colors.HexColor("#F0FDF4"))
        c.setStrokeColor(rl_colors.HexColor("#CBD5E1"))
        c.setLineWidth(0.6)
        c.roundRect(x_left, banner_y, content_w, banner_h, 3.5, fill=1, stroke=1)
        c.setFillColor(rl_colors.HexColor("#00B14F"))
        c.rect(x_left, banner_y, 3.5, banner_h, fill=1, stroke=0)

        banner_style = rl_ParagraphStyle(
            "exec_banner",
            fontName="Helvetica",
            fontSize=7.8,
            leading=10.4,
            textColor=rl_colors.HexColor("#0F2744"),
        )
        banner_p = rl_Paragraph(
            "<b>Final Submission (Sprint 3 — Dec 2026)</b> &nbsp;|&nbsp; "
            "<b>Team A1</b> (formerly Team F12) &nbsp;|&nbsp; "
            "<b>Sole Contributor:</b> Le Trung Hung (522H0032)<br/>"
            "<b>Release:</b> Tag v2.0 (20+ commits) &nbsp;|&nbsp; "
            "<b>Delivery:</b> Sprints 1–3 (44/44 pts, 112h &rarr; 0h) &nbsp;|&nbsp; "
            "<b>Verification:</b> 28/28 Pytest &amp; 5/5 NFR PASS",
            banner_style,
        )
        _, bh = banner_p.wrapOn(c, content_w - 14.0, banner_h)
        assert bh <= banner_h - 3.0, f"Banner text wrapped too tall: bh={bh:.1f} > {banner_h - 3.0}"
        banner_p.drawOn(c, x_left + 9.0, banner_y + (banner_h - bh) / 2.0)
        cursor_y = banner_y - 10.0

        # Typography styles
        sec_hdr_style = rl_ParagraphStyle(
            "exec_h2",
            fontName="Helvetica-Bold",
            fontSize=9.6,
            leading=12.0,
            textColor=rl_colors.HexColor("#0F2744"),
        )
        body_style = rl_ParagraphStyle(
            "exec_body",
            fontName="Helvetica",
            fontSize=8.35,
            leading=11.3,
            textColor=rl_colors.HexColor("#1E293B"),
        )
        bullet_style = rl_ParagraphStyle(
            "exec_bullet",
            fontName="Helvetica",
            fontSize=8.2,
            leading=11.0,
            leftIndent=9.0,
            firstLineIndent=-9.0,
            textColor=rl_colors.HexColor("#1E293B"),
        )

        def _draw_p(text: str, style: rl_ParagraphStyle, gap_after: float = 5.0) -> None:
            nonlocal cursor_y
            p = rl_Paragraph(text, style)
            _, ph = p.wrapOn(c, content_w, 400.0)
            p.drawOn(c, x_left, cursor_y - ph)
            cursor_y -= ph + gap_after

        # 1. Business Context & Objectives
        _draw_p("1. Business Context &amp; Digital Transformation Objectives", sec_hdr_style, gap_after=3.0)
        _draw_p(
            "SaigonBite operates multi-brand cloud-kitchen hubs across Ho Chi Minh City (HCMC), serving both local residents and international hotel guests. "
            "Prior manual order coordination suffered from unvalidated delivery zones, kitchen bottlenecks during peak hours, inconsistent discount calculations, "
            "exposure of customer PII on kitchen preparation tickets, and error-prone manual revenue reconciliation. "
            "The SaigonBite Online Food Delivery Hub Platform (OFDH) addresses these pain points through automated 10 km Haversine radial hub routing, "
            "real-time kitchen capacity thresholds (Quiet &le;30%, Busy &ge;80%), atomic order confirmation and load synchronization, role-based PII masking, "
            "and exact VND 0.00-delta financial reporting.",
            body_style,
            gap_after=7.0,
        )

        # 2. System Scope & Architecture
        _draw_p("2. System Scope &amp; Four-Layer Architecture", sec_hdr_style, gap_after=3.0)
        loc_note = f" ({total_loc:,} LOC across {total_files} files)" if total_loc else ""
        _draw_p(
            f"The delivered subsystem realizes four integrated use cases over a strict 4-layer OOP FastAPI + 11-table SQLite WAL architecture{loc_note} "
            "exposing <b>26 REST paths / 27 HTTP operations</b>, paired with the <b>Fresh Saigon Emerald Storefront v3.1</b> + <b>1-Click Staff Sign-In</b>, "
            "a <b>Figma 3-page design kit</b> (29 color variables, 4-stage Sketch-to-Prototype progression, 15-row SSD-to-UI map), "
            "and <b>7 synchronized UML 2.5.1 models</b> (Integrated DCD, Package Diagram, 11-table ERD, and UC1–UC4 Modified Sequences with execution activation bars):",
            body_style,
            gap_after=3.5,
        )
        _draw_p(
            "&bull; <b>UC1 Place an Order:</b> Haversine &le;10 km hub validation, Quiet-Kitchen -5% + single-voucher stacking, bilingual EN/VI menu, "
            "Local/Tourist payment rules, and DR-01 persist-before-gateway two-phase persistence with 10-minute <i>PendingPayment</i> retry.",
            bullet_style,
            gap_after=2.5,
        )
        _draw_p(
            "&bull; <b>UC2 Manage Hubs &amp; Capacity:</b> Hub CRUD, max/busy threshold invariants, suspend/activate/soft-archive FR-09 guards "
            "(blocking archive when <i>active_orders_count &gt; 0</i>), and immutable <i>admin_audit_logs</i>.",
            bullet_style,
            gap_after=2.5,
        )
        _draw_p(
            "&bull; <b>UC3 Confirm or Reject Order:</b> Obsidian Dark KDS, A-06 5-minute SLA alert (without auto-reject), atomic <i>BEGIN IMMEDIATE</i> "
            "load +1/-1 synchronization, NFR-04 masked PII inspector, and <i>RefundPending</i> payment sync.",
            bullet_style,
            gap_after=2.5,
        )
        _draw_p(
            "&bull; <b>UC4 Produce Management Reports:</b> High-speed indexed integer-<i>xu</i> (1/100 VND) aggregation, <i>EmptyDataset</i> guard, "
            "audit trail persistence, and restart-resilient UTF-8 BOM CSV &amp; ReportLab PDF export.",
            bullet_style,
            gap_after=7.5,
        )

        # 3. Verified Quality & NFR Benchmark Summary Table
        _draw_p("3. Verified Quality &amp; Quantitative NFR Benchmark Results", sec_hdr_style, gap_after=4.0)
        th_s = rl_ParagraphStyle("ex_th", fontName="Helvetica-Bold", fontSize=7.8, leading=9.8, textColor=rl_colors.white)
        td_k = rl_ParagraphStyle("ex_tk", fontName="Helvetica-Bold", fontSize=7.6, leading=9.5, textColor=rl_colors.HexColor("#0F2744"))
        td_s = rl_ParagraphStyle("ex_td", fontName="Helvetica", fontSize=7.6, leading=9.5, textColor=rl_colors.HexColor("#1E293B"))
        td_p = rl_ParagraphStyle("ex_tp", fontName="Helvetica-Bold", fontSize=7.6, leading=9.5, textColor=rl_colors.HexColor("#166534"), alignment=1)

        metrics_rows = [
            [
                rl_Paragraph("Verification Area", th_s),
                rl_Paragraph("Target / Standard", th_s),
                rl_Paragraph("Measured Verified Outcome", th_s),
                rl_Paragraph("Status", th_s),
            ],
            [rl_Paragraph("Automated Pytest Suite", td_k), rl_Paragraph("All 4 tiers pass (0 errors)", td_s), rl_Paragraph("28/28 pytest PASS (5.34s across isolated SQLite DBs)", td_s), rl_Paragraph("PASS", td_p)],
            [rl_Paragraph("Post-Condition Matrix", td_k), rl_Paragraph("Part 2 Sec 2.2 (UC1–UC4)", td_s), rl_Paragraph("T-01..T-20 (20/20 PASS; DR-01..DR-06 enforced)", td_s), rl_Paragraph("PASS", td_p)],
            [rl_Paragraph("NFR-01 API Latency", td_k), rl_Paragraph("UC1 quote p95 &lt; 1,500 ms", td_s), rl_Paragraph("p95 = 6.80 ms (220&times; faster than SLA target)", td_s), rl_Paragraph("PASS", td_p)],
            [rl_Paragraph("NFR-02 Report Scale", td_k), rl_Paragraph("50,000 orders &lt; 3,000 ms", td_s), rl_Paragraph("50k report = 154.39 ms (19.4&times; faster; indexed xu SQL)", td_s), rl_Paragraph("PASS", td_p)],
            [rl_Paragraph("NFR-03 Transactionality", td_k), rl_Paragraph("Atomic rollback on fault", td_s), rl_Paragraph("BEGIN IMMEDIATE fault-injection atomic rollback verified", td_s), rl_Paragraph("PASS", td_p)],
            [rl_Paragraph("NFR-04 Data Privacy", td_k), rl_Paragraph("0 raw PII leaks on KDS", td_s), rl_Paragraph("0 PII leaks (090****766, SG****23 masked in controller)", td_s), rl_Paragraph("PASS", td_p)],
            [rl_Paragraph("NFR-05 Financial Math", td_k), rl_Paragraph("Decimal(0.01) / 0 delta", td_s), rl_Paragraph("VND 0.00 reconciliation delta across DB, CSV &amp; PDF", td_s), rl_Paragraph("PASS", td_p)],
            [rl_Paragraph("Cross-UC E2E Lifecycle", td_k), rl_Paragraph("UC2 &rarr; UC1 &rarr; UC3 &rarr; UC4", td_s), rl_Paragraph("Full 7-step lifecycle PASS in 0.102s (132,750.00 VND)", td_s), rl_Paragraph("PASS", td_p)],
        ]
        m_tbl = rl_Table(metrics_rows, colWidths=[112.0, 118.0, 214.0, 42.0])
        m_tbl.setStyle(
            rl_TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), rl_colors.HexColor("#1B3B6F")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [rl_colors.white, rl_colors.HexColor("#F8FAFC")]),
                    ("BACKGROUND", (3, 1), (3, -1), rl_colors.HexColor("#F0FDF4")),
                    ("GRID", (0, 0), (-1, -1), 0.45, rl_colors.HexColor("#CBD5E1")),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 5),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                    ("TOPPADDING", (0, 0), (-1, -1), 3.3),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 3.3),
                ]
            )
        )
        _, mth = m_tbl.wrapOn(c, content_w, 260.0)
        m_tbl.drawOn(c, x_left, cursor_y - mth)
        cursor_y -= mth + 8.5

        # 4. Sprint Delivery Summary & Key Limitations / Recommendations
        _draw_p("4. Sprint Delivery Summary, Known Limitations &amp; Recommendations", sec_hdr_style, gap_after=3.0)
        _draw_p(
            "<b>Sprint Delivery (Sprints 1–3 Complete):</b> Under lecturer-approved single-student Team A1 scope, "
            "<b>Le Trung Hung (522H0032)</b> completed <b>44/44 story points</b> (<b>112h &rarr; 0h</b> burndown across T001–T022, "
            "<b>20+ meaningful Git commits</b>, tagged <b>v2.0</b>), delivering the full BRS/SRS/Implementation report, 19-sheet Team Workbook, "
            "Self-Assessment Marking Workbook, 7 UML 2.5.1 models, Figma kit, live web platform, Final Slides, 15-minute Demo Video, and Transcript.",
            body_style,
            gap_after=4.0,
        )
        _draw_p(
            "<b>Known Limitations &amp; Production Roadmap:</b> External bank payment gateways (VNPay/MoMo/Visa) and courier fulfilment "
            "(<i>Delivered</i>/<i>DeliveryFailed</i>) operate via deterministic local simulators; Figma Starter cloud rate limits retained the v2.0 coral "
            "prototype palette while the live UI evolved to Fresh Saigon Emerald v3.1 (100% parity across all 15 SSD operations). "
            "For production rollout, Team A1 recommends wiring live HMAC-verified payment webhooks, integrating real-time courier GPS telemetry, "
            "migrating SQLite WAL to managed PostgreSQL, and replacing 1-Click Demo Staff Sign-In with JWT + RBAC authentication.",
            body_style,
            gap_after=4.0,
        )

        assert cursor_y >= 46.0, f"Executive Summary overflowed page bottom: cursor_y={cursor_y:.1f}"

    # On Page 5 (Section 1.1 Vision & Approval Record), clean Team F12 wording, obsolete 'blank template' note, and split table
    if is_sec1_vision:
        # 1. Replace 'Team F12' on System Capabilities line (y=626.0)
        c.setFillColor(rl_colors.white)
        c.rect(52.0, 622.0, 480.0, 14.0, fill=1, stroke=0)
        c.setFillColor(rl_colors.HexColor("#111827"))
        c.setFont("Helvetica", 9.8)
        c.drawString(54.7, 626.0, "System Capabilities: The Team A1 subsystem covers four use cases:")

        # 2. Replace obsolete 'Evidence note: The supplied Team Workbook is a blank template...' (y=328..400)
        c.setFillColor(rl_colors.white)
        c.rect(48.0, 328.0, 502.0, 72.0, fill=1, stroke=0)
        c.setFillColor(rl_colors.HexColor("#F8FAFC"))
        c.setStrokeColor(rl_colors.HexColor("#CBD5E1"))
        c.setLineWidth(0.6)
        c.roundRect(54.7, 333.0, 486.0, 64.0, 4.0, fill=1, stroke=1)
        c.setFillColor(rl_colors.HexColor("#00B14F"))
        c.rect(54.7, 333.0, 3.5, 64.0, fill=1, stroke=0)

        note_style = rl_ParagraphStyle(
            "sec1_note",
            fontName="Helvetica",
            fontSize=8.3,
            leading=11.0,
            textColor=rl_colors.HexColor("#1E293B"),
        )
        note_p = rl_Paragraph(
            "<b>Evidence &amp; Completion Note (Team A1 — 522H0032):</b> "
            "<i>TeamA1_RAD_Team_Workbook.xlsx</i> is fully populated across all 19 sheets (Client Q&amp;A, Assumption Log A-01–A-12, "
            "Feedback Log, Sprint 1–2 Backlogs &amp; Burndown, and 20/20 Pass Test Cases). All six Part 2 &rarr; Part 3 design refinements "
            "(DR-01–DR-06) and synchronized UML models (Figures 4.1–4.7) are reconciled and delivered in Sections IV–V.",
            note_style,
        )
        _, nh = note_p.wrapOn(c, 470.0, 60.0)
        note_p.drawOn(c, 64.0, 333.0 + (64.0 - nh) / 2.0)

        # 3. Replace stale split 2-table block (y=102..326) with one clean unified Team A1 table
        c.setFillColor(rl_colors.white)
        c.rect(50.0, 102.0, 496.0, 224.0, fill=1, stroke=0)

        th_style = rl_ParagraphStyle("sec1_th", fontName="Helvetica-Bold", fontSize=8.2, leading=10.5, textColor=rl_colors.white)
        td_style = rl_ParagraphStyle("sec1_td", fontName="Helvetica", fontSize=7.8, leading=10.2, textColor=rl_colors.HexColor("#1E293B"))
        tbl_data = [
            [
                rl_Paragraph("Review point carried forward from Part 1", th_style),
                rl_Paragraph("Resolution completed in Sprint 1 &amp; Sprint 2 (Team A1)", th_style),
            ],
            [
                rl_Paragraph("Baseline rules for distance, delivery fees, voucher limits, capacity thresholds, payment failure handling, and report calculations needed explicit specification.", td_style),
                rl_Paragraph("Formalized baseline rules A-01–A-12 in TeamA1_RAD_Team_Workbook.xlsx (Client Q&amp;A &amp; Assumption Log) and verified via SQL CHECK constraints, Domain entities, and T-01–T-20.", td_style),
            ],
            [
                rl_Paragraph("The domain lifecycle must include a clear archive path for terminal orders and hubs.", td_style),
                rl_Paragraph("Implemented soft-archive operations in UC2 (archive_hub when active_orders_count = 0) and UC3 (is_archived = 1 preserving order_status for UC4 reporting); verified in CRUD Check &amp; T-10/T-15.", td_style),
            ],
            [
                rl_Paragraph("The end-to-end business process includes activities outside Team A1's four selected use cases.", td_style),
                rl_Paragraph("Separated Team A1's four core use cases (UC1–UC4) cleanly from out-of-scope surrounding flows (customer registration, catalogue maintenance, courier GPS, office refund settlement).", td_style),
            ],
            [
                rl_Paragraph("Method names and state labels must remain consistent between analysis, design, and implementation models.", td_style),
                rl_Paragraph("Reconciled all entity signatures, DR-01–DR-06 design refinements, and state transitions across Integrated DCD (Fig 4.1), ERD (Fig 4.3), Modified Sequences (Figs 4.4–4.7), and Python/SQL code.", td_style),
            ],
        ]
        tbl = rl_Table(tbl_data, colWidths=[208.0, 278.0])
        tbl.setStyle(
            rl_TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), rl_colors.HexColor("#1B3B6F")),
                    ("BACKGROUND", (0, 1), (-1, 1), rl_colors.white),
                    ("BACKGROUND", (0, 2), (-1, 2), rl_colors.HexColor("#F8FAFC")),
                    ("BACKGROUND", (0, 3), (-1, 3), rl_colors.white),
                    ("BACKGROUND", (0, 4), (-1, 4), rl_colors.HexColor("#F8FAFC")),
                    ("GRID", (0, 0), (-1, -1), 0.5, rl_colors.HexColor("#CBD5E1")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                ]
            )
        )
        _, th = tbl.wrapOn(c, 486.0, 222.0)
        tbl.drawOn(c, 54.7, 324.0 - th)

    left_txt = f"{FOOTER_PREFIX} | Page "
    num_txt = str(page_num)
    c.setFont("Helvetica", 8.5)
    w_left = c.stringWidth(left_txt, "Helvetica", 8.5)
    c.setFont("Helvetica-Bold", 9.0)
    w_num = c.stringWidth(num_txt, "Helvetica-Bold", 9.0)
    x_start = (width_pt - (w_left + w_num)) / 2.0
    c.setFillColor(rl_colors.HexColor("#475569"))
    c.setFont("Helvetica", 8.5)
    c.drawString(x_start, 18.0, left_txt)
    c.setFillColor(rl_colors.HexColor("#0F2744"))
    c.setFont("Helvetica-Bold", 9.0)
    c.drawString(x_start + w_left, 18.0, num_txt)

    c.restoreState()
    c.showPage()
    c.save()
    buf.seek(0)
    return pypdf.PdfReader(buf).pages[0]


def make_footer_overlay(width_pt: float, height_pt: float, page_num: int) -> pypdf.PageObject:
    """Create a transparent single-page ReportLab PDF with a crisp centered footer matching Part 2."""
    buf = io.BytesIO()
    c = rl_canvas.Canvas(buf, pagesize=(width_pt, height_pt))
    c.saveState()
    left_txt = f"{FOOTER_PREFIX} | Page "
    num_txt = str(page_num)

    c.setFont("Helvetica", 8.5)
    w_left = c.stringWidth(left_txt, "Helvetica", 8.5)
    c.setFont("Helvetica-Bold", 9.0)
    w_num = c.stringWidth(num_txt, "Helvetica-Bold", 9.0)
    total_w = w_left + w_num
    x_start = (width_pt - total_w) / 2.0
    y_pos = 18.0

    c.setFillColor(rl_colors.HexColor("#475569"))
    c.setFont("Helvetica", 8.5)
    c.drawString(x_start, y_pos, left_txt)
    c.setFillColor(rl_colors.HexColor("#0F2744"))
    c.setFont("Helvetica-Bold", 9.0)
    c.drawString(x_start + w_left, y_pos, num_txt)
    c.restoreState()
    c.showPage()
    c.save()
    buf.seek(0)
    return pypdf.PdfReader(buf).pages[0]


def build_pdf(
    layer_rows: list[tuple[str, str, int, int, str]],
    total_files: int,
    total_loc: int,
    ssd_rows: list[list[str]],
    t_rows: list[list[str]],
    nfr_rows: list[list[str]],
) -> dict[str, Any]:
    """2-pass merged PDF builder with exact dynamic TOC and hierarchical bookmarks."""
    assert PART2_PDF_PATH.exists(), f"Missing Part 2 PDF: {PART2_PDF_PATH}"
    assert CHROME_BIN.exists(), f"Missing Google Chrome binary: {CHROME_BIN}"

    with tempfile.TemporaryDirectory() as tmp_dir_str:
        work_dir = Path(tmp_dir_str)

        # Pass 1: Render Part C (Sections IV, V, Conclusions, References, Appendices 1–5)
        part_c_html = build_part_c_html(layer_rows, total_files, total_loc, ssd_rows, t_rows, nfr_rows)
        part_c_pdf = work_dir / "part_c.pdf"
        render_html_to_pdf(part_c_html, part_c_pdf, work_dir, "part_c")
        part_c_reader = pypdf.PdfReader(str(part_c_pdf))

        # Inspect Part B (Part 2 PDF pages 4..49 -> 0-indexed 3..48)
        part2_reader = pypdf.PdfReader(str(PART2_PDF_PATH))
        part_b_pages = [part2_reader.pages[i] for i in range(3, 49)]
        assert len(part_b_pages) == 46, f"Expected 46 Part B pages (4..49), got {len(part_b_pages)}"

        part_b_writer = pypdf.PdfWriter()
        for pg in part_b_pages:
            part_b_writer.add_page(pg)
        part_b_buf = io.BytesIO()
        part_b_writer.write(part_b_buf)
        part_b_buf.seek(0)
        part_b_reader = pypdf.PdfReader(part_b_buf)

        b_offsets = find_page_indices(
            part_b_reader,
            {
                "exec": "Executive Summary",
                "s1": "I. Business Requirements",
                "s1_1": "1.1 System Vision",
                "s1_2": "1.2 Organization Chart",
                "s1_3": "1.3 Iteration Plan",
                "s1_4": "1.4 Business Modelling",
                "s1_5": "1.5 Business Processes",
                "s1_6": "1.6 Activity Diagram",
                "s1_7": "1.7 List of Requirements",
                "s2": "II. System Requirements Analysis",
                "s2_1": "2.1 Translate from Business Use Case",
                "s2_2": "2.2 Use Case Descriptions",
                "s2_3": "2.3 Verifying Use Cases for Actor (CRUD)",
                "s3": "III. System Requirements Design",
                "s3_1": "3.1 Design for Use Case 1",
                "s3_2": "3.2 Design for Use Case 2",
                "s3_3": "3.3 Design for Use Case 3",
                "s3_4": "3.4 Design for Use Case 4",
            },
        )
        c_offsets = find_page_indices(
            part_c_reader,
            {
                "s4": "IV. System Requirements Implementation",
                "s4_1": "4.1 Design Classes for the Subsystem",
                "s4_2": "4.2 Package Diagram for the Subsystem",
                "s4_3": "4.3 Implementation",
                "s4_3_1": "4.3.1 Map Persistent Objects",
                "s4_3_2": "4.3.2 Modifying Sequence Diagrams",
                "s4_3_3": "4.3.3 UI Design",
                "s4_3_4": "4.3.4 SQL Code",
                "s4_3_5": "4.3.5 Software Classes Method Code",
                "s4_3_6": "4.3.6 Integration of Use Cases",
                "s5": "V. System Testing, Deployment and Demonstration",
                "s5_1": "5.1 Testing: Test Plan and Test Cases",
                "s5_2": "5.2 Deployment",
                "s5_3": "5.3 Demonstration",
                "conc": "Conclusions / Recommendations",
                "refs": "References",
                "app": "Appendices 1–5",
                "app3": "Appendix 3: Integrated Subsystem Final DCD",
                "app4": "Appendix 4: Contribution Statement",
                "app5": "Appendix 5: Generative AI Usage Log",
            },
        )

        part_a_count = 3
        b_base = part_a_count
        c_base = part_a_count + len(part_b_pages)

        # Exact 0-indexed page numbers in merged PDF
        p_idx = {
            "cover": 0,
            "ip": 1,
            "toc": 2,
            **{k: b_base + v for k, v in b_offsets.items()},
            **{k: c_base + v for k, v in c_offsets.items()},
        }

        # Pass 2: Build Part A (Cover + IP + Exact TOC) using 1-based page numbers
        toc_entries = [
            (1, "Abstract", p_idx["cover"] + 1),
            (1, "Intellectual Property", p_idx["ip"] + 1),
            (1, "Executive Summary (0.25 point)", p_idx["exec"] + 1),
            (1, "I. Business Requirements", p_idx["s1"] + 1),
            (2, "1.1 System Vision and Approval Record", p_idx["s1_1"] + 1),
            (2, "1.2 Organization Chart / Project Chart / Gantt Chart", p_idx["s1_2"] + 1),
            (2, "1.3 Iteration Plan, User Story Backlog and Risks", p_idx["s1_3"] + 1),
            (2, "1.4 Business Modelling / Requirements", p_idx["s1_4"] + 1),
            (2, "1.5 Business Processes / Flowchart of Requirements", p_idx["s1_5"] + 1),
            (2, "1.6 Activity Diagram", p_idx["s1_6"] + 1),
            (2, "1.7 List of Requirements", p_idx["s1_7"] + 1),
            (1, "II. System Requirements Analysis", p_idx["s2"] + 1),
            (2, "2.1 Translate from Business Use Case", p_idx["s2_1"] + 1),
            (2, "2.2 Use Case Descriptions (UC1–UC4)", p_idx["s2_2"] + 1),
            (2, "2.3 Verifying Use Cases for Actor (CRUD)", p_idx["s2_3"] + 1),
            (1, "III. System Requirements Design", p_idx["s3"] + 1),
            (2, "3.1 Design for UC1: Place an Order", p_idx["s3_1"] + 1),
            (2, "3.2 Design for UC2: Manage Hubs and Kitchen Capacity", p_idx["s3_2"] + 1),
            (2, "3.3 Design for UC3: Confirm or Reject an Incoming Order", p_idx["s3_3"] + 1),
            (2, "3.4 Design for UC4: Produce Management Reports", p_idx["s3_4"] + 1),
            (1, "IV. System Requirements Implementation", p_idx["s4"] + 1),
            (2, "4.1 Design Classes for the Subsystem", p_idx["s4_1"] + 1),
            (2, "4.2 Package Diagram for the Subsystem", p_idx["s4_2"] + 1),
            (2, "4.3 Implementation", p_idx["s4_3"] + 1),
            (3, "4.3.1 Map Persistent Objects to the Tables in a Database", p_idx["s4_3_1"] + 1),
            (3, "4.3.2 Modifying Sequence Diagrams", p_idx["s4_3_2"] + 1),
            (3, "4.3.3 UI Design (Figma Kit & SSD-to-UI Map)", p_idx["s4_3_3"] + 1),
            (3, "4.3.4 SQL Code", p_idx["s4_3_4"] + 1),
            (3, "4.3.5 Software Classes Method Code", p_idx["s4_3_5"] + 1),
            (3, "4.3.6 Integration of Use Cases", p_idx["s4_3_6"] + 1),
            (1, "V. System Testing, Deployment and Demonstration", p_idx["s5"] + 1),
            (2, "5.1 Testing: Test Plan and Test Cases (T-01–T-20 & 5 NFRs)", p_idx["s5_1"] + 1),
            (2, "5.2 Deployment", p_idx["s5_2"] + 1),
            (2, "5.3 Demonstration", p_idx["s5_3"] + 1),
            (1, "Conclusions / Recommendations", p_idx["conc"] + 1),
            (1, "References", p_idx["refs"] + 1),
            (1, "Appendices 1–2 (Overview & Design Diagrams Summary)", p_idx["app"] + 1),
            (2, "Appendix 3: Integrated Subsystem Final DCD (Figure 4.1)", p_idx["app3"] + 1),
            (2, "Appendix 4: Contribution Statement (522H0032)", p_idx["app4"] + 1),
            (2, "Appendix 5: Generative AI Usage Log", p_idx["app5"] + 1),
        ]

        part_a_html = build_part_a_html(toc_entries, total_loc)
        part_a_pdf = work_dir / "part_a.pdf"
        render_html_to_pdf(part_a_html, part_a_pdf, work_dir, "part_a")
        part_a_reader = pypdf.PdfReader(str(part_a_pdf))
        assert len(part_a_reader.pages) == 3, f"Part A must be 3 pages to keep Part B aligned on 4..49; got {len(part_a_reader.pages)}"

        # Merge Part A + Part B (normalized to uniform A4 + patched Team A1 footers) + Part C
        a4_w, a4_h = 595.28, 841.89
        writer = pypdf.PdfWriter()
        for idx, page in enumerate(part_a_reader.pages):
            added_page = writer.add_page(page)
            overlay = make_footer_overlay(float(added_page.mediabox.width), float(added_page.mediabox.height), idx + 1)
            added_page.merge_page(overlay)

        for idx, page in enumerate(part_b_reader.pages):
            merged_page_num = b_base + idx + 1
            blank_a4 = writer.add_blank_page(width=a4_w, height=a4_h)
            scale = a4_w / float(page.mediabox.width)
            y_shift = (a4_h - float(page.mediabox.height) * scale) / 2.0
            blank_a4.merge_transformed_page(page, Transformation().scale(scale, scale).translate(0, y_shift))
            patch = make_part2_patch_overlay(
                a4_w,
                a4_h,
                merged_page_num,
                is_exec_summary=(idx == 0),
                is_sec1_vision=(idx == 1),
                total_loc=total_loc,
                total_files=total_files,
            )
            blank_a4.merge_page(patch)

        for idx, page in enumerate(part_c_reader.pages):
            merged_page_num = c_base + idx + 1
            added_page = writer.add_page(page)
            overlay = make_footer_overlay(float(added_page.mediabox.width), float(added_page.mediabox.height), merged_page_num)
            added_page.merge_page(overlay)

        # Add clickable PDF internal link annotations over every Page 3 TOC line
        from collections import defaultdict

        toc_rows: dict[float, list[tuple[float, str]]] = defaultdict(list)

        def _collect_toc_y(text, cm, tm, fontDict, fontSize):
            if not text.strip():
                return
            x_pt = float(cm[0] * tm[4] + cm[2] * tm[5] + cm[4])
            y_pt = float(cm[1] * tm[4] + cm[3] * tm[5] + cm[5])
            toc_rows[round(y_pt, 1)].append((x_pt, text))

        part_a_reader.pages[2].extract_text(visitor_text=_collect_toc_y)
        toc_line_rects: list[tuple[str, tuple[float, float, float, float]]] = []
        for y_pt in sorted(toc_rows.keys(), reverse=True):
            joined = "".join(t for _, t in sorted(toc_rows[y_pt], key=lambda p: p[0])).strip()
            norm = re.sub(r"\s+", "", joined)
            if norm and "TableofContents" not in norm and "TeamA1" not in norm:
                toc_line_rects.append((norm, (42.0, y_pt - 3.5, a4_w - 42.0, y_pt + 10.5)))

        used_rects: set[int] = set()
        for _lvl, t_title, t_page1 in toc_entries:
            key_norm = re.sub(r"\s+", "", t_title)[:14]
            for r_idx, (norm, rect) in enumerate(toc_line_rects):
                if r_idx not in used_rects and norm.startswith(key_norm):
                    writer.add_annotation(
                        page_number=2,
                        annotation=Link(rect=rect, target_page_index=t_page1 - 1, border=[0, 0, 0]),
                    )
                    used_rects.add(r_idx)
                    break

        # Hierarchical PDF Outline / Bookmarks (keyword args for pypdf >= 7)
        b_front = writer.add_outline_item(title="Cover & Front Matter", page_number=p_idx["cover"])
        writer.add_outline_item(title="Cover & Abstract", page_number=p_idx["cover"], parent=b_front)
        writer.add_outline_item(title="Intellectual Property", page_number=p_idx["ip"], parent=b_front)
        writer.add_outline_item(title="Table of Contents", page_number=p_idx["toc"], parent=b_front)

        writer.add_outline_item(title="Executive Summary (0.25 point)", page_number=p_idx["exec"])

        b_s1 = writer.add_outline_item(title="I. Business Requirements", page_number=p_idx["s1"])
        writer.add_outline_item(title="1.1 System Vision and Approval Record", page_number=p_idx["s1_1"], parent=b_s1)
        writer.add_outline_item(title="1.2 Organization Chart / Project Chart / Gantt Chart", page_number=p_idx["s1_2"], parent=b_s1)
        writer.add_outline_item(title="1.3 Iteration Plan, User Story Backlog and Risks", page_number=p_idx["s1_3"], parent=b_s1)
        writer.add_outline_item(title="1.4 Business Modelling / Requirements", page_number=p_idx["s1_4"], parent=b_s1)
        writer.add_outline_item(title="1.5 Business Processes / Flowchart of Requirements", page_number=p_idx["s1_5"], parent=b_s1)
        writer.add_outline_item(title="1.6 Activity Diagram", page_number=p_idx["s1_6"], parent=b_s1)
        writer.add_outline_item(title="1.7 List of Requirements", page_number=p_idx["s1_7"], parent=b_s1)

        b_s2 = writer.add_outline_item(title="II. System Requirements Analysis", page_number=p_idx["s2"])
        writer.add_outline_item(title="2.1 Translate from Business Use Case", page_number=p_idx["s2_1"], parent=b_s2)
        writer.add_outline_item(title="2.2 Use Case Descriptions (UC1–UC4)", page_number=p_idx["s2_2"], parent=b_s2)
        writer.add_outline_item(title="2.3 Verifying Use Cases for Actor (CRUD)", page_number=p_idx["s2_3"], parent=b_s2)

        b_s3 = writer.add_outline_item(title="III. System Requirements Design", page_number=p_idx["s3"])
        writer.add_outline_item(title="3.1 Design for UC1: Place an Order", page_number=p_idx["s3_1"], parent=b_s3)
        writer.add_outline_item(title="3.2 Design for UC2: Manage Hubs and Kitchen Capacity", page_number=p_idx["s3_2"], parent=b_s3)
        writer.add_outline_item(title="3.3 Design for UC3: Confirm or Reject an Incoming Order", page_number=p_idx["s3_3"], parent=b_s3)
        writer.add_outline_item(title="3.4 Design for UC4: Produce Management Reports", page_number=p_idx["s3_4"], parent=b_s3)

        b_s4 = writer.add_outline_item(title="IV. System Requirements Implementation", page_number=p_idx["s4"])
        writer.add_outline_item(title="4.1 Design Classes for the Subsystem", page_number=p_idx["s4_1"], parent=b_s4)
        writer.add_outline_item(title="4.2 Package Diagram for the Subsystem", page_number=p_idx["s4_2"], parent=b_s4)
        b_s4_3 = writer.add_outline_item(title="4.3 Implementation", page_number=p_idx["s4_3"], parent=b_s4)
        writer.add_outline_item(title="4.3.1 Map Persistent Objects to the Tables in a Database", page_number=p_idx["s4_3_1"], parent=b_s4_3)
        writer.add_outline_item(title="4.3.2 Modifying Sequence Diagrams", page_number=p_idx["s4_3_2"], parent=b_s4_3)
        writer.add_outline_item(title="4.3.3 UI Design", page_number=p_idx["s4_3_3"], parent=b_s4_3)
        writer.add_outline_item(title="4.3.4 SQL Code", page_number=p_idx["s4_3_4"], parent=b_s4_3)
        writer.add_outline_item(title="4.3.5 Software Classes Method Code", page_number=p_idx["s4_3_5"], parent=b_s4_3)
        writer.add_outline_item(title="4.3.6 Integration of Use Cases", page_number=p_idx["s4_3_6"], parent=b_s4_3)

        b_s5 = writer.add_outline_item(title="V. System Testing, Deployment and Demonstration", page_number=p_idx["s5"])
        writer.add_outline_item(title="5.1 Testing: Test Plan and Test Cases", page_number=p_idx["s5_1"], parent=b_s5)
        writer.add_outline_item(title="5.2 Deployment", page_number=p_idx["s5_2"], parent=b_s5)
        writer.add_outline_item(title="5.3 Demonstration", page_number=p_idx["s5_3"], parent=b_s5)

        writer.add_outline_item(title="Conclusions / Recommendations", page_number=p_idx["conc"])
        writer.add_outline_item(title="References", page_number=p_idx["refs"])

        b_app = writer.add_outline_item(title="Appendices 1–5", page_number=p_idx["app"])
        writer.add_outline_item(title="Appendix 1 & 2: System Overview & Analysis/Design Diagrams", page_number=p_idx["app"], parent=b_app)
        writer.add_outline_item(title="Appendix 3: Integrated Subsystem Final DCD (Figure 4.1)", page_number=p_idx["app3"], parent=b_app)
        writer.add_outline_item(title="Appendix 4: Contribution Statement", page_number=p_idx["app4"], parent=b_app)
        writer.add_outline_item(title="Appendix 5: Generative AI Usage Log", page_number=p_idx["app5"], parent=b_app)

        writer.add_metadata(
            {
                "/Title": "SaigonBite OFDH — BRS, SRS, Implementation & System Testing (Team A1)",
                "/Author": "Le Trung Hung (522H0032) — Team A1",
                "/Subject": "RAD Sem01_2627 Final Submission (Sprint 3 — Dec 2026 | Tag v2.0)",
            }
        )
        writer.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)

        SUBMISSION_DIR.mkdir(parents=True, exist_ok=True)
        with open(PDF_OUT, "wb") as f:
            writer.write(f)

        # Export clean standalone 1-page Contribution Statement PDF (Appendix 4 with standalone Page 1 footer)
        app4_c_idx = c_offsets["app4"]
        app5_c_idx = c_offsets["app5"]
        assert app5_c_idx - app4_c_idx == 1, (
            f"Expected Appendix 4 to occupy exactly 1 page (app4={app4_c_idx}, app5={app5_c_idx})"
        )
        contrib_writer = pypdf.PdfWriter()
        standalone_src = pypdf.PdfReader(str(part_c_pdf)).pages[app4_c_idx]
        contrib_page = contrib_writer.add_page(standalone_src)
        contrib_overlay = make_footer_overlay(
            float(contrib_page.mediabox.width),
            float(contrib_page.mediabox.height),
            1,
        )
        contrib_page.merge_page(contrib_overlay)
        contrib_writer.add_metadata(
            {
                "/Title": "SaigonBite OFDH — Contribution Statement (Team A1 | 522H0032)",
                "/Author": "Le Trung Hung (522H0032) — Team A1",
                "/Subject": "RAD Sem01_2627 Final Submission Contribution Statement (Release v2.0)",
            }
        )
        with open(CONTRIB_PDF_OUT, "wb") as f:
            contrib_writer.write(f)

        return {
            "part_a_pages": len(part_a_reader.pages),
            "part_b_pages": len(part_b_reader.pages),
            "part_c_pages": len(part_c_reader.pages),
            "total_pages": len(part_a_reader.pages) + len(part_b_reader.pages) + len(part_c_reader.pages),
            "contrib_pages": len(contrib_writer.pages),
            "p_idx": p_idx,
        }


# ============================================================================
# CLI ENTRYPOINT
# ============================================================================
def main() -> None:
    layer_rows, total_files, total_loc = compute_layer_metrics()
    ssd_rows = parse_ssd_to_ui_rows()
    t_rows, nfr_rows = parse_test_evidence()

    build_docx(layer_rows, total_files, total_loc, ssd_rows, t_rows, nfr_rows)
    pdf_info = build_pdf(layer_rows, total_files, total_loc, ssd_rows, t_rows, nfr_rows)

    docx_mb = DOCX_OUT.stat().st_size / (1024 * 1024)
    pdf_mb = PDF_OUT.stat().st_size / (1024 * 1024)
    contrib_kb = CONTRIB_PDF_OUT.stat().st_size / 1024

    print(f"[OK] DOCX built   : {DOCX_OUT} ({docx_mb:.2f} MB)")
    print(
        f"[OK] PDF built    : {PDF_OUT} ({pdf_mb:.2f} MB, {pdf_info['total_pages']} pages = "
        f"Part A {pdf_info['part_a_pages']} + Part B {pdf_info['part_b_pages']} + Part C {pdf_info['part_c_pages']})"
    )
    print(f"[OK] Contrib PDF  : {CONTRIB_PDF_OUT} ({contrib_kb:.1f} KB, {pdf_info['contrib_pages']} page)")
    print(
        "     Section start pages (1-based):",
        f"IV={pdf_info['p_idx']['s4']+1},",
        f"4.1={pdf_info['p_idx']['s4_1']+1},",
        f"4.2={pdf_info['p_idx']['s4_2']+1},",
        f"4.3.1={pdf_info['p_idx']['s4_3_1']+1},",
        f"V={pdf_info['p_idx']['s5']+1},",
        f"Conc={pdf_info['p_idx']['conc']+1},",
        f"App3={pdf_info['p_idx']['app3']+1},",
        f"App4={pdf_info['p_idx']['app4']+1},",
        f"App5={pdf_info['p_idx']['app5']+1}",
    )


if __name__ == "__main__":
    main()
