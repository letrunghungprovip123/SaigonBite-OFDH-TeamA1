# SaigonBite — Online Food Delivery Hub Platform (OFDH)

- **Course**: Requirements Analysis and Design (RAD) — Semester 01 (2026–2027)
- **Release**: **v2.0** (Final Submission — Sprint 3 Complete Engineering Package)
- **Team**: Team A1 (Solo contributor under lecturer-approved arrangement; formerly Team F12 in Part 1–2)
- **Author**: Le Trung Hung (`522H0032`)
- **Scope**: Integrated 4-Use-Case Subsystem (UC1–UC4) covering Groups (a), (b), (c), and (d)

## Project Links (GitHub & Figma)
- **GitHub Repository**: https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1
- **Tagged Releases**: [`v2.0` (Final Submission — Sprint 3)](https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1/releases/tag/v2.0) | [`v1.0` (Part 3 Baseline — Sprint 2)](https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1/releases/tag/v1.0)
- **Figma UI/UX Design File** (Design System, Sketch → Wireframe, High-Fi + SSD-to-UI): https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH
- **Figma Interactive Prototype** (Starting Point: `UC1-A Consumer Warm`): https://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH?page-id=2%3A3&node-id=3-3&starting-point-node-id=3%3A3

## Selected Use Cases (Author: 522H0032)
| UC | Name | Primary Actor | Group | Folder |
| :-: | :--- | :--- | :-: | :--- |
| **UC1** | Place an Order (price, voucher, payment) | Customer (Local / Tourist) | (a) Ordering | [`/UC1_PlaceOrder`](./UC1_PlaceOrder) |
| **UC2** | Manage Hubs and Kitchen Capacity | Administrator | (c) CRUD | [`/UC2_ManageHubs`](./UC2_ManageHubs) |
| **UC3** | Confirm or Reject an Incoming Order | Kitchen Staff | (b) Fulfilment | [`/UC3_KitchenOrder`](./UC3_KitchenOrder) |
| **UC4** | Produce Management Reports | Manager | (d) Reports | [`/UC4_ManagementReports`](./UC4_ManagementReports) |

## Repository Structure
```text
SaigonBite-OFDH-TeamA1/
├── UC1_PlaceOrder/           # UC1 models, UI exports & test evidence
├── UC2_ManageHubs/           # UC2 models, UI exports & test evidence
├── UC3_KitchenOrder/         # UC3 models, UI exports & test evidence
├── UC4_ManagementReports/    # UC4 models, UI exports & test evidence
├── models/                   # Integrated DCD (4.1), Package Diagram (4.2), ERD (4.3.1)
├── sql/                      # SQL DDL & HCMC seed data (01..03)
├── src/                      # Four-layer OOP implementation (domain, dto, dao, controller, api, view)
├── tests/                    # Automated verification suite (34 tests: T-01..T-20, E2E, Gate 1, 5-NFR, Edge Cases)
├── docs/                     # Shared contracts (CONTRACTS.md), UI/Figma kit, demo script & test evidence
├── submission/               # 9-file final submission deliverable package
├── Readme.txt                # Submission quick-reference & links
├── requirements.txt          # Python runtime dependencies
└── requirements-dev.txt      # Document/packaging build dependencies
```

## Quick Start (Local)
```bash
git clone --branch v2.0 https://github.com/letrunghungprovip123/SaigonBite-OFDH-TeamA1.git
cd SaigonBite-OFDH-TeamA1
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --host 127.0.0.1 --port 8000
```
- **Live Web UI**: `http://127.0.0.1:8000/` — **Fresh Saigon Emerald Storefront v3.1** (UC1 Customer Ordering with interactive HCMC Leaflet map & bilingual VI/EN) + **1-Click Staff Portal** (Hub Operations UC2, Dark Obsidian KDS UC3, Executive Analytics UC4) + hidden Demo & QA Drawer (`Ctrl+Shift+D` / `Cmd+Shift+D` or footer **Demo Tools** → 1-click **Reset Demo DB**).
- **Swagger OpenAPI Docs**: `http://127.0.0.1:8000/docs` (API `v2.0.0`, 26 REST paths / 27 HTTP operations)
- **Health Check**: `http://127.0.0.1:8000/api/health`

## Automated Verification & 5-NFR Suite (`34 / 34 PASS`)
```bash
PYTHONPATH=. pytest -v
PYTHONPATH=. python tests/generate_test_report.py
```
- **Total Automated Tests**: **`34` passing** (`20` Post-Conditions `T-01..T-20` + `1` Cross-UC E2E Integration + `2` Gate 1 Foundation + `5` NFR Verification Benchmarks + `6` Hardening/Edge-Case Regression Tests).
- **Measured Benchmarks** (see [`docs/test_evidence/test_results.md`](./docs/test_evidence/test_results.md)):
  - **E2E Lifecycle (`UC2 → UC1 → UC3 → UC4`)**: `0.103s` — **PASS**
  - **NFR-01** (200 Quotations Latency): `p95 = 7.27 ms` (`p50 = 5.46 ms`, target `< 1500.0 ms`) — **PASS**
  - **NFR-02** (50,012 Historical Orders Report): `161.83 ms` (target `< 3000.0 ms`) — **PASS**
  - **NFR-03** (Atomic Fault Injection Rollback): `orders` & `kitchen_capacity` rolled back cleanly — **PASS**
  - **NFR-04** (Kitchen PII Masking): `0` raw phone / passport / street address leaks — **PASS**
  - **NFR-05** (Exact Decimal Math): Reconciliation Delta = `VND 0.00` across seed & 50,000-row datasets — **PASS**

## Final Submission Package (`submission/` — 9 Files)
1. `TeamA1_BRS_SRS_for_SaigonBite.pdf` — Complete Final Report (98 pages, 42 clickable TOC links: Cover, Executive Summary, Sections I–V, Conclusions, References, full-size Appendices 1–3, signed Appendix 4 & 9-row Appendix 5)
2. `TeamA1_Part3_Sections_IV_V.docx` — Editable Word source for Sections IV–V, Conclusions, References & Appendices 1–5
3. `TeamA1_Presentation_for_SaigonBite.pptx` — 16-slide Final Presentation Deck (UC1 across Analysis, Design & Programming Models + UI, Tests, Live Demo, NFRs, Sprints 1–3)
4. `TeamA1_Project_Transcript.txt` — Matching timestamped narration transcript (`904` spoken words, `~08:20` runtime; Video: https://www.youtube.com/watch?v=G4IprprODlo)
5. `TeamA1_RAD_Team_Workbook.xlsx` — Complete 19-sheet Team Workbook (Sprints 1–3 closed, Burndown charts, 20 Test Cases, `23` commits)
6. `TeamA1_Marking_Workbook.xlsx` — Self-Assessment Marking Workbook (6 sheets, `91/91` cached formulas, all Lecturer-only cells blank)
7. `TeamA1_Contribution_Statement.pdf` — Standalone 1-page signed Contribution Statement
8. `TeamA1_Model_Source_Files.zip` — All 16 PlantUML (`.puml`) & 16 PNG model sources across Parts 1–3 (`38` entries)
9. `Readme.txt` — Submission quick-reference (links, local deployment, test evidence, file inventory)

*(See [`Readme.txt`](./Readme.txt) for full submission checklist and video recording notes.)*
