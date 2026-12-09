================================================================================
SAIGONBITE — ONLINE FOOD DELIVERY HUB PLATFORM (OFDH)
Course: Requirements Analysis and Design (RAD) — Semester 01 (2026–2027)
Stage:  Final Submission (Sprint 3 — Complete Engineering Package & Release v2.0)
Team:   Team A1 (Solo contributor under lecturer-approved arrangement;
                 formerly Team F12 in Part 1–2 reports)
Author: Le Trung Hung (Student ID: 522H0032)
Date:   07 December 2026
================================================================================

1. PROJECT LINKS (GITHUB, FIGMA & VIDEO)
--------------------------------------------------------------------------------
- GitHub Repository:
  https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1

- Tagged GitHub Releases:
  * Final Submission Release (Sprint 3 — v2.0):
    https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1/releases/tag/v2.0
  * Part 3 Baseline Release (Sprint 2 — v1.0):
    https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1/releases/tag/v1.0

- Figma UI/UX Design File (3 Pages: Design System, Sketch->Wireframe, High-Fi + SSD-to-UI):
  https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH

- Figma Interactive Prototype (Starting Point: UC1-A Consumer Warm; live app upgraded to v3.1 Fresh Emerald):
  https://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH?page-id=2%3A3&node-id=3-3&starting-point-node-id=3%3A3

- Final Video Demonstration & Narration Transcript (13:00–13:30, Spotlight: UC1):
  * Video File (recorded by author & uploaded to eLearning / shared Google Drive):
    TeamA1_Project_for_SaigonBite.mp4
  * Uploaded Video URL (Google Drive / YouTube):
    [Insert uploaded Google Drive / YouTube video URL after recording]
  * Matching Narration Transcript (1,770 spoken words, timestamped + live demo cues):
    submission/TeamA1_Project_Transcript.txt
  * Supporting Live Demo Script & 5 High-Res Screenshots:
    docs/PART3_DEMO_SCRIPT.md, docs/demo_screenshots/, Report Section 5.3

2. QUICK DEPLOYMENT & HOW TO RUN LOCALLY (PYTHON 3 + FASTAPI + SQLITE)
--------------------------------------------------------------------------------
Prerequisites: Python 3.11+ (tested on Python 3.14.6)

Step 1 — Clone & enter repository (Final Release v2.0):
  git clone --branch v2.0 https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1.git
  cd SaigonBite-OFDH-TeamA1

Step 2 — Create virtual environment & install dependencies:
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt

Step 3 — Start the integrated 4-UC application (auto-initializes SQLite DB from sql/):
  uvicorn src.main:app --host 127.0.0.1 --port 8000

Step 4 — Open in browser:
  - Live Web App (Storefront v3.1 Fresh Emerald & 1-Click Staff Portal): http://127.0.0.1:8000
  - Swagger Interactive API Docs (26 REST paths / 27 HTTP operations):   http://127.0.0.1:8000/docs
  - Health Check:                                                        http://127.0.0.1:8000/api/health
  - 1-Click Reset Demo Data: Footer -> "Demo Tools" (or Ctrl+Shift+D / Cmd+Shift+D) -> "Reset Demo DB" (POST /api/demo/reset)

3. HOW TO RUN AUTOMATED TESTS & 5-NFR VERIFICATION SUITE (34/34 PASS)
--------------------------------------------------------------------------------
  PYTHONPATH=. pytest -v
  PYTHONPATH=. python tests/generate_test_report.py

Measured Results (verified for Final Release v2.0 — 14,990 LOC across 40 files):
  - Post-Condition Tests (T-01..T-20):  20 / 20 PASS (5 per UC)
  - E2E Cross-UC Integration Test:      1 / 1  PASS (UC2 -> UC1 -> UC3 -> UC4, 0.103s)
  - Gate 1 Foundation Tests:            2 / 2  PASS
  - Audit Edge-Case Regressions:        6 / 6  PASS (404 unknown hub, strip/bounds, TOCTOU, SLA/fail)
  - NFR-01 (200 Quotations Latency):    p95 = 7.27 ms  (Target < 1500.0 ms) — PASS
  - NFR-02 (50,012 Historical Orders):  161.83 ms      (Target < 3000.0 ms) — PASS
  - NFR-03 (Atomic Fault Rollback):     Orders & KitchenCapacity rolled back — PASS
  - NFR-04 (Kitchen PII Masking):       0 raw phone/passport/street leaks   — PASS
  - NFR-05 (Exact Decimal Math):        Reconciliation Delta = VND 0.00     — PASS

4. FINAL SUBMISSION FILES INVENTORY (`submission/`)
--------------------------------------------------------------------------------
1. TeamA1_BRS_SRS_for_SaigonBite.pdf       — Complete Final Report (98 pages: Cover,
                                             TOC with 42 clickable links, Executive Summary,
                                             Sections I–V with all Part 1–3 diagrams embedded,
                                             Conclusions, References, full-size Appendices 1–3,
                                             signed Appendix 4 & 9-row Appendix 5)
2. TeamA1_Part3_Sections_IV_V.docx         — Editable Word source for Sections IV–V,
                                             Conclusions, References & Appendices 1–5
3. TeamA1_Presentation_for_SaigonBite.pptx — 16-slide Final Presentation Deck (UC1 across
                                             3 Models: Analysis, Design, Programming + UI,
                                             Test Cases, Live Demo, NFRs, Sprints 1–3)
4. TeamA1_Project_Transcript.txt           — Matching timestamped narration transcript
                                             (1,770 spoken words, ~13:00–13:30 runtime)
5. TeamA1_RAD_Team_Workbook.xlsx           — Complete 19-sheet Team Workbook (Sprints 1–3
                                             closed 44/44 pts, 112h->0h, 141/141 cached
                                             formulas, 3 Burndown charts, 21 commits)
6. TeamA1_Marking_Workbook.xlsx            — Self-Assessment Marking Workbook (6 sheets,
                                             91/91 cached formulas, 40 Yes / 2 Partial,
                                             all Lecturer-only green cells strictly blank)
7. TeamA1_Contribution_Statement.pdf       — Standalone 1-page signed Contribution Statement
8. TeamA1_Model_Source_Files.zip           — All 16 PlantUML (.puml) & 16 PNG model sources
                                             across Parts 1–3 (34 entries incl. UML 2.5.1
                                             activation bars & full Part 2 sources)
9. Readme.txt                              — This file (links, deployment, verification)

Note: Add the user-recorded `TeamA1_Project_for_SaigonBite.mp4` alongside the
above 9 files and replace the video URL placeholder above when submitting to
eLearning / shared Google Drive.
================================================================================
