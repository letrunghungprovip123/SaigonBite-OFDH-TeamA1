================================================================================
SAIGONBITE — ONLINE FOOD DELIVERY HUB PLATFORM (OFDH)
Course: Requirements Analysis and Design (RAD) — Semester 01 (2026–2027)
Stage:  Part 3 (Sprint 2 — Implementation, Testing, Deployment & Demonstration)
Team:   Team A1 (Solo contributor under lecturer-approved arrangement;
                 formerly Team F12 in Part 1–2 reports)
Author: Le Trung Hung (Student ID: 522H0032)
Date:   30 November 2026
================================================================================

1. PROJECT LINKS (GITHUB, FIGMA & VIDEO)
--------------------------------------------------------------------------------
- GitHub Repository:
  https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1

- Tagged GitHub Release (Part 3 — v1.0):
  https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1/releases/tag/v1.0

- Figma UI/UX Design File (3 Pages: Design System, Sketch->Wireframe, High-Fi + SSD-to-UI):
  https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH

- Figma Interactive Prototype (Starting Point: UC1-A Consumer Warm):
  https://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH?page-id=2%3A3&node-id=3-3&starting-point-node-id=3%3A3

- Video Demonstration (Part 3 vs Final):
  * Part 3 (30 Nov 2026): Live offline system demonstration at 7:00 AM (10 mins).
    Annotated step-by-step demonstration script & 5 high-res live screenshots are
    included in `docs/PART3_DEMO_SCRIPT.md`, `docs/demo_screenshots/`, and
    Section 5.3 of the report.
  * Optional Screen Recording Link (if uploaded to shared Google Drive `TeamA1_RAD_Sem01_2627`):
    [Live offline presentation — Final 15-min video & transcript due 07 Dec 2026]

2. QUICK DEPLOYMENT & HOW TO RUN LOCALLY (PYTHON 3 + FASTAPI + SQLITE)
--------------------------------------------------------------------------------
Prerequisites: Python 3.11+ (tested on Python 3.14.6)

Step 1 — Clone & enter repository:
  git clone https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1.git
  cd SaigonBite-OFDH-TeamA1

Step 2 — Create virtual environment & install dependencies:
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt

Step 3 — Start the integrated 4-UC application (auto-initializes SQLite DB from sql/):
  uvicorn src.main:app --host 127.0.0.1 --port 8000

Step 4 — Open in browser:
  - Live Web App (Storefront v3.1 Fresh Emerald & Staff Portal): http://127.0.0.1:8000
  - Swagger Interactive API Docs (26 REST paths / 27 HTTP operations): http://127.0.0.1:8000/docs
  - Health Check: http://127.0.0.1:8000/api/health
  - 1-Click Reset Demo Data: Footer -> "Demo Tools" (or Ctrl+Shift+D) -> "Reset Demo DB" (POST /api/demo/reset)

3. HOW TO RUN AUTOMATED TESTS & 5-NFR VERIFICATION SUITE (28/28 PASS)
--------------------------------------------------------------------------------
  PYTHONPATH=. pytest -v
  PYTHONPATH=. python tests/generate_test_report.py

Measured Results (verified 27 Nov 2026):
  - Post-Condition Tests (T-01..T-20):  20 / 20 PASS (5 per UC)
  - E2E Cross-UC Integration Test:      1 / 1  PASS (UC2 -> UC1 -> UC3 -> UC4, 0.102s)
  - Gate 1 Foundation Tests:            2 / 2  PASS
  - NFR-01 (200 Quotations Latency):    p95 = 6.80 ms  (Target < 1500.0 ms) — PASS
  - NFR-02 (50,012 Historical Orders):  154.39 ms      (Target < 3000.0 ms) — PASS
  - NFR-03 (Atomic Fault Rollback):     Orders & KitchenCapacity rolled back — PASS
  - NFR-04 (Kitchen PII Masking):       0 raw phone/passport/street leaks   — PASS
  - NFR-05 (Exact Decimal Math):        Reconciliation Delta = VND 0.00     — PASS

4. PART 3 SUBMISSION FILES INVENTORY (`submission/`)
--------------------------------------------------------------------------------
1. TeamA1_BRS_SRS_for_SaigonBite.pdf    — Complete Report (92 pages, Sections I–V,
                                          References, Appendices 1–5, PDF bookmarks)
2. TeamA1_Part3_Sections_IV_V.docx      — Editable Word source for Sections IV–V & App. 3–5
3. TeamA1_Presentation_for_SaigonBite.pptx — 14-slide Part 3 Sprint 2 Review deck
4. TeamA1_RAD_Team_Workbook.xlsx        — Complete Sprint Log, Backlog, Burndown,
                                          20 Test Cases, Commits & AI Usage Log
5. TeamA1_Model_Source_Files.zip        — All PlantUML (.puml) & PNG model sources
6. Readme.txt                           — This file (links, run steps, verification)
================================================================================
