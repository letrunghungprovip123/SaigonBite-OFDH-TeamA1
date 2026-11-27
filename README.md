# SaigonBite — Online Food Delivery Hub Platform (OFDH)

- **Course**: Requirements Analysis and Design (RAD) — Semester 01 (2026–2027)
- **Team**: Team A1 (Solo contributor under lecturer-approved arrangement)
- **Author**: Le Trung Hung (`522H0032`)
- **Scope**: Integrated 4-Use-Case Subsystem (UC1–UC4) covering Groups (a), (b), (c), and (d)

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
├── tests/                    # Post-condition test suite (T-01..T-20), E2E & 5-NFR benchmarks
├── docs/                     # Shared contracts (CONTRACTS.md), UI/Figma kit, report assets
└── requirements.txt          # Python runtime dependencies
```

## Quick Start (Local)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --host 127.0.0.1 --port 8000
```
- **Live Web UI**: `http://127.0.0.1:8000/` | **Swagger OpenAPI Docs**: `http://127.0.0.1:8000/docs` (26 paths / 27 REST operations)
- **Automated Tests**: `PYTHONPATH=. pytest -v` (28 passing tests + 5 NFRs; see [`Readme.txt`](./Readme.txt) and [`requirements-dev.txt`](./requirements-dev.txt) for doc/packaging build tools).
