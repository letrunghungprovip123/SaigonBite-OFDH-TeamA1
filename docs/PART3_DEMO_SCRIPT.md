# SaigonBite OFDH (Team A1) — Part 3 / Sprint 2 Review: 10-Minute Presentation & 4-Minute Live Demo Cheat-Sheet

- **Presenter**: Le Trung Hung (`522H0032`) — Team A1
- **Session**: Part 3 / Sprint 2 Review (30 November 2026 • 7:00 AM Offline Review)
- **Slide Deck**: [`submission/TeamA1_Presentation_for_SaigonBite.pptx`](../submission/TeamA1_Presentation_for_SaigonBite.pptx) (14 slides, `13.333 × 7.5 in`)
- **Live App URL**: `http://127.0.0.1:8000` | **Swagger API**: `http://127.0.0.1:8000/docs`

---

## 1. Pre-Flight Setup Checklist (Run at 6:50 AM Before Review Starts)

1. **Terminal (Start FastAPI + SQLite WAL Server)**:
   ```bash
   cd SaigonBite-OFDH-TeamA1
   source .venv/bin/activate
   uvicorn src.main:app --host 127.0.0.1 --port 8000
   ```
2. **Pre-verify Health & Tests (Optional Terminal Tab Ready)**:
   - Keep a second terminal open if lecturer asks to run `.venv/bin/pytest -v` (`28 passed in ~8.5s`).
3. **Browser Setup (2 Tabs Ready at Full Screen / 100% Zoom)**:
   - **Tab 1**: `http://127.0.0.1:8000` → Press **`Ctrl + Shift + D`** (or click **`Demo Tools`** in footer) → Click **`Reset Demo DB`** (`#btn-reset-demo`) so all 4 Hubs (`Hub #1: 2/20`, `Hub #2: 10/20`, `Hub #3: 16/20 Busy`, `Hub #4: 0/15 Inactive`) and 12 seed orders start clean. Close the Demo Drawer to showcase the clean commercial **Fresh Emerald Storefront**.
   - **Tab 2**: `http://127.0.0.1:8000/docs` → Open and scroll to **`UC3 - Confirm or Reject an Incoming Order`** so **`GET /api/uc3/orders/{order_id}/details`** is 1 click away for the NFR-04 PII proof trick.
4. **PowerPoint Ready**: Open `submission/TeamA1_Presentation_for_SaigonBite.pptx` in Slide Show mode, or keep `docs/demo_screenshots/` open in Finder/Preview as instant backup.

> **Offline Wi-Fi Note**: If classroom Wi-Fi is offline, Leaflet OpenStreetMap tiles will show a blank tile grid while **Haversine pins, radius circles, and connecting lines still draw and calculate accurately**. Switch immediately to `docs/demo_screenshots/` only if browser crashes.

---

## 2. Master 10-Minute Time Budget

| Window | Duration | Segment | Target Focus |
| :--- | :---: | :--- | :--- |
| **0:00 – 4:00** | `4m 00s` | **Slides 1–8** | Goal, `DR-01`–`DR-06`, 4-Layer Architecture, 11-Table ERD, Atomic Sequences, Figma Progression, SSD-to-UI |
| **4:00 – 8:00** | `4m 00s` | **Live Demo** | `UC2` (0:45) → `UC1` (1:15) → `UC3` + Swagger PII (1:15) → `UC4` + Exports (0:45) |
| **8:00 – 10:00** | `2m 00s` | **Slides 9–14** | `20/20` Post-conditions & E2E, `5/5` NFR Benchmarks, Deployment, Burndown, Retro → Sprint 3, Q&A |

---

## 3. Part A — Slides 1–8 Talking Points (`0:00 – 4:00`)

- **Slide 1 (0:20 — Cover)**: *"Em chào thầy/cô, em là Lê Trung Hùng (522H0032), Team A1. Hôm nay em xin trình bày Sprint 2 / Part 3 Review cho hệ thống SaigonBite OFDH gồm 4 Use Case tích hợp từ đặt món, quản trị hub, màn hình bếp đến báo cáo điều hành."*
- **Slide 2 (0:40 — Sprint 2 Goal & `DR-01`–`DR-06`)**: Highlight 11 tables, 4-layer FastAPI OOP, Culinary OS v2.0, 28/28 tests. Emphasize **`DR-01`** (*persisting `payment_transactions` before gateway authorization closes our Part 2 gap*) and **`DR-03`/`DR-05`** (*real HCMC GPS Haversine + Fulfilment Simulator*).
- **Slide 3 (0:20 — Demo Roadmap)**: Quickly preview the 4-minute continuous loop (`UC2 → UC1 → UC3 → UC4`) so the lecturer knows what to watch for.
- **Slide 4 (0:40 — Package Diagram)**: Point to strict top-down dependency (`view → api → controller → domain/dto → dao`). Emphasize `src/domain/` has **zero** imports of FastAPI or SQLite.
- **Slide 5 (0:40 — 11-Table ERD)**: Point out `NUMERIC(12,2)` on every money column (**NFR-05**), `payment_transactions` (**DR-01**), and **5 composite indexes** (**NFR-02**).
- **Slide 6 (0:35 — UC3 Modified Sequence)**: Point to `BEGIN IMMEDIATE / COMMIT / ROLLBACK` (**NFR-03** atomic confirm) and backend PII masking (**NFR-04**).
- **Slide 7 (0:25 — Figma Progression)**: Show `Lo-Fi Sketch → Mid-Fi Wireframe (SSD badges ①②③④) → High-Fi Culinary OS v2.0` across 3 Figma pages + clickable prototype URL.
- **Slide 8 (0:20 — Culinary OS v2.0 & SSD-to-UI)**: Show Consumer Warm vs Obsidian Dark KDS contrast and transition directly: *"Now let me demonstrate this live on `http://127.0.0.1:8000`."*

---

## 4. Part B — 4-Minute Live Demo Click-by-Click (`4:00 – 8:00`)

### Minute 4:00 – 4:45 (45s) — UC2: Admin Hubs & Capacity (`Staff Portal · Administrator`)
1. Scroll to Storefront footer and click **`Partner & Staff Portal →`** → click **`Administrator`** (`ADMIN-522H0032`) on the **1-Click Staff Sign-In** screen → opens **Hub Operations**.
2. Point at the **Segmented Kitchen Load Meter** (`30% Quiet` & `80% Busy` ticks):
   - **Hub #1 (`Ben Thanh`)**: `2 / 20` (`10%`) → green **`⚡ Quiet -5%`** badge.
   - **Hub #3 (`Phu My Hung`)**: `16 / 20` (`80%`) → red **`Busy`** status (auto-blocks UC1 orders).
3. **Demo Archive Guard**: On **Hub #1**, click **`Archive`** → enter any reason (e.g., `"Demo guard check"`) → click **`Archive Hub`** → point at the red guard toast: **`"Cannot archive Hub 'SaigonBite Hub Q1 - Ben Thanh' while 2 active order(s) exist (FR-09)."`** (*returned by `HTTP 400 ACTIVE_ORDERS_EXIST`*). Optionally archive **Hub #4 (`Inactive`, 0 load)** if asked to prove zero-load archiving succeeds.
4. **Demo Create Hub**: On right panel **`Create New Hub`**, enter:
   - Hub Name: `SaigonBite Hub Binh Thanh` | District: `Binh Thanh` | Address: `208 Nguyen Huu Canh, Binh Thanh, HCMC` (default lat `10.7950`, lng `106.7218`, max `20`, busy `16`, quiet `0.05` are already pre-filled!)
   - Click **`Create Hub`** → verify new Hub card appears at `0 / 20` (`Active`, `Quiet -5%`) and **`CREATE_HUB`** row appears in **`Admin Change Audit Log`**.
   - *(Say in EN/VI: "Admin tạo Hub mới và kiểm tra ràng buộc nghiệp vụ: không cho phép Archive Hub đang có đơn hoạt động, mọi thao tác đều ghi vết vào `admin_audit_logs`.")*

### Minute 4:45 – 6:00 (75s) — UC1: Place an Order (`Consumer Culinary Warm`)
1. Click top tab **`UC1 Customer Order`**.
2. **Bilingual & Tourist Persona**:
   - Click **`VI`** then back to **`EN`** in topbar to demonstrate live bilingual menu & labels.
   - Under `1. Customer Profile`, click **`Foreign Tourist`** (auto-fills `Emma Watson`, Passport `UK9823411`, `Caravelle Saigon Hotel`, `Room 1402`; allowed channels switch to `CASH`, `VISA`, `MASTERCARD` — Rule A-04).
3. **Menu + Out-of-Stock Sync**:
   - Ensure Hub `#1 SaigonBite Hub Q1 - Ben Thanh` is selected.
   - Scroll slightly to `3. Virtual Brand & Menu Browser`: point out item `#9 Fresh Orange & Carrot Cold-Press` shows **`Out of Stock`**.
   - Click **`+ Add`** on **`#1 Special Rare & Brisket Beef Pho`** (`75,000 VND`) and **`+ Add`** on **`#7 Grilled Chicken Quinoa Salad`** (`85,000 VND`) → Cart subtotal = **`160,000 VND`**.
4. **Map Out-of-Radius Guard, Busy Hub Alternative Switch & Valid Quote**:
   - Under `Quick HCMC Demo Landmarks`, click **`Cu Chi (> 25 km — Out of Radius)`** → Map pin jumps & floating badge turns red (`> 25 km • Out of Radius`) → click **`1. Request Quotation`** → red guard displays **`OUT_OF_RADIUS`** (all HCMC hubs are `> 25 km` from Cu Chi, blocking delivery).
   - Now click **`Ben Thanh Market (Q1 ~0.6 km)`** → Map badge turns green (`~0.64 km • Eligible`), temporarily select **Hub #3 (`Phu My Hung`, `Busy 16/20`)**, and click **`1. Request Quotation`** → **`HUB_OVERLOADED`** appears with **`Alternative Quiet / Available Hubs` (`#1 Hub Q1`, `#4 Binh Thanh`, `#2 Hub Q3`)** → click **1-Click Switch → `#1 SaigonBite Hub Q1 - Ben Thanh`**!
   - Click **`1. Request Quotation`** → Draft Order `#1013` appears with **`NFR-01` latency pill** (`< 20 ms`), `Subtotal: 160,000 VND`, `Delivery Fee: 15,000 VND`, **`Quiet-Kitchen Incentive (5%): -8,000 VND`**.
5. **Voucher Rules & Online Payment**:
   - Click **`OLD2025 (Expired)`** pill → toast rejects expired voucher without altering total.
   - Click **`TOURIST20 (-20k)`** pill → **`Voucher (TOURIST20): -20,000 VND`**, Final Total updates to **`147,000 VND`**.
   - Under `3. Payment Method & Submit`, click **`ONLINE`** → select **`VISA`** & **`APPROVED`** → click **`3. Submit Order`**.
   - Point at green receipt: **`Order Confirmed & Routed to Kitchen`**, status **`PendingKitchen`**, **`🔒 Address Locked`**, and **`PendingPayment Retry 1`** button in top-right (mention `#1012 Claire Dubois` demonstrates DR-01).
   - Click **`Inspect in UC3 Kitchen Queue →`** directly on the receipt!

### Minute 6:00 – 7:15 (75s) — UC3: Obsidian Dark KDS + Swagger `/docs` PII Proof
1. Now on **`UC3 Kitchen Queue`** (Obsidian Dark theme, Hub #1):
   - First click **`#1006`** in the left queue → point at amber **`⚠ SLA > 5m • ALERT ONLY (NO AUTO-REJECT)`** banner (Assumption A-06) and yellow **`NOTE: Thêm nước béo`** chip.
   - Point at **`NFR-04 PII MASKED`** indigo box: `P*** B***`, `090****766`, `[Masked Street] — District 1`.
2. Next click the newly submitted **`#1013`** (`TOURIST`, `147,000 VND`):
   - Verify masked tourist PII: **`E*** W***`**, Masked Passport **`UK****11`**, **`[Masked Street] — District 1`**.
3. **Swagger `/docs` PII Check Trick (15 seconds)**:
   - Switch to **Tab 2 (`http://127.0.0.1:8000/docs`)**.
   - Expand **`GET /api/uc3/orders/{order_id}/details`** → Click **`Try it out`** → Type **`1013`** → Click **`Execute`**.
   - Scroll to `Response body` (`200`): *"Thầy/cô xem trực tiếp raw JSON từ API trả về: không hề có số passport `UK9823411` hay địa chỉ chi tiết `120 Nguyen Hue` — backend controller đã mask trước khi gửi ra mạng (NFR-04)."*
4. **Atomic Confirm + Fulfilment Loop (DR-05)**:
   - Switch back to **Tab 1 (`UC3`)**. Note **`LIVE HUB LOAD: 2 / 16 / 20`**.
   - Click **`✓ Confirm Order (Atomic)`** → Order `#1013` flips to `Preparing` and **`LIVE HUB LOAD`** atomically increments **`2 → 3 / 16 / 20`** (**NFR-03**).
   - Now in the **`Fulfilment Simulator Bar`**, click **`✓ Mark Delivered (Decrement Load → UC4)`** → Order `#1013` becomes `Delivered` and **`LIVE HUB LOAD`** decrements **`3 → 2 / 16 / 20`**!

### Minute 7:15 – 8:00 (45s) — UC4: Executive BI, NFR Proof Bar & CSV/PDF Exports
1. Click top tab **`UC4 Manager Reports`**.
2. Click **`Generate Report`** (default `2026-11-01` to dynamic **today (`2026-11-30`)**, `All Hubs`).
3. Point at the dark **`NFR Proof Bar`**:
   - **`Query Latency`** (`~2–6 ms`, well under `3000 ms • NFR-02`).
   - **`Reconciliation Delta: VND 0.00`** (**NFR-05**).
   - Point at **`Net Sales (Delivered)`** (`932,000 VND`, `6 delivered` = original `785,000` + our just-delivered `#1013` `147,000 VND`!).
4. Click **`Demo EmptyDataset (2025-01-01 → 2025-01-02)`** → Show graceful **`EmptyDataset`** banner and `0.0%` KPIs with zero division-by-zero errors.
5. Click **`Nov 2026 Active Period (2026-11-01 → Today)`** to restore data, then click **`⬇ Export CSV`** and **`⬇ Export PDF`** to show live downloadable reports.

---

## 5. Part C — Slides 9–14 Closing (`8:00 – 10:00`)

- **Slide 9 (0:25 — 20/20 Post-Conditions & E2E)**: Summarize `T-01`–`T-20` (5 tests/UC, `28/28 PASS`) + `0.102s` automated E2E test (`132,750.00 VND`).
- **Slide 10 (0:30 — 5/5 NFR Benchmarks)**: Call out the headline measurements: **`p95 = 6.80 ms`** (200 quotes), **`154.39 ms`** (50,012 orders), **fault-injection rollback PASS**, **0 PII leaks**, **`VND 0.00` delta**.
- **Slide 11 (0:20 — Deployment & GitHub `v1.0`)**: 3 commands (`venv`, `pip install`, `uvicorn`), SQLite WAL self-init, GitHub Release `v1.0`.
- **Slide 12 (0:15 — Sprint 2 Burndown)**: Sprint 2 `64 hrs` burned to `0` (`21/21` story points Done, alongside Sprint 1 `40 hrs -> 0` / `18 pts`), 100% tasks done, 17+ commits (`522H0032`).
- **Slide 13 (0:20 — Retro & Sprint 3)**: Highlight UC4 cache fix & Decimal scaling; outline Sprint 3 roadmap to **07 Dec 2026** (Part 2 figure sync, Executive Summary/Conclusions, MarkingSheet, 15-min Final Video + transcript).
- **Slide 14 (0:10 — Thank You & Q&A)**: Invite lecturer questions.

---

## 6. Offline / Crash Contingency Plan

If local server or browser stalls during demo, immediately display these pre-captured `2880×1800` screenshots + raw test logs without losing momentum:
1. **UC1 Live Screen**: [`docs/demo_screenshots/01_live_uc1_consumer_order.png`](../docs/demo_screenshots/01_live_uc1_consumer_order.png)
2. **UC2 Live Screen**: [`docs/demo_screenshots/02_live_uc2_admin_hubs.png`](../docs/demo_screenshots/02_live_uc2_admin_hubs.png)
3. **UC3 Dark KDS Screen**: [`docs/demo_screenshots/03_live_uc3_dark_kds.png`](../docs/demo_screenshots/03_live_uc3_dark_kds.png)
4. **UC4 Executive BI Screen**: [`docs/demo_screenshots/04_live_uc4_executive_bi.png`](../docs/demo_screenshots/04_live_uc4_executive_bi.png)
5. **Swagger `/docs` Screen**: [`docs/demo_screenshots/05_live_swagger_api_docs.png`](../docs/demo_screenshots/05_live_swagger_api_docs.png)
6. **Raw Automated Test Log**: [`docs/test_evidence/pytest_output.txt`](../docs/test_evidence/pytest_output.txt) (`28 passed in 5.34s`)

---

## 7. Top 5 Likely Lecturer Questions & Crisp Answers

### Q1: Why do your SQL schema and code include `payment_transactions`, `suspend_hub`, or `Haversine` coordinates that differed slightly from Part 2?
- **Answer**: *"We documented these cleanly in our Design Refinement Log (`DR-01`–`DR-06` in `docs/CONTRACTS.md`). Every refinement either closed a Part 2 open item or resolved an ambiguity without breaking the Part 2 contract—for example, `DR-01` implements `PaymentTransaction` + `PaymentDAO` flagged as a boundary gap in Section 2.3.5 so `PendingPayment` 10-minute retry is genuinely persisted, and `DR-03` adds real HCMC latitude/longitude coordinates so Haversine distance works dynamically on the map."*

### Q2: How do you guarantee `active_orders_count` on a Hub never drifts out of sync with `order_status` if an error occurs mid-confirmation?
- **Answer**: *"Both updates run inside a single `BEGIN IMMEDIATE / COMMIT / ROLLBACK` SQLite transaction via `DatabaseManager.transaction()` in `src/dao/db.py`. We explicitly proved this in `tests/test_nfrs.py::test_nfr03_atomic_rollback_fault_injection` by injecting a `RuntimeError` right after setting `order_status='Preparing'` and asserting that both `order_status` rolled back to `PendingKitchen` and `active_orders_count` remained `2`."*

### Q3: How does the system guarantee zero floating-point rounding discrepancies (`VND 0.00` tolerance) in UC1 pricing and UC4 reports?
- **Answer**: *"All monetary columns use `NUMERIC(12,2)` in SQLite, domain calculations use Python `Decimal` rounded to `0.01`, and `ReportDAO` scales amounts into integer `xu` (`ROUND(amount * 100)`) before SQL aggregation, converting back via `Decimal`. `NFR-05` verifies `reconciliation_delta == VND 0.00` on both the seed database and a 50,012-row database totaling `VND 4,505,785,000.00`."*

### Q4: Why is PII masking done in `KitchenController` instead of simply hiding fields in JavaScript (`app.js`)?
- **Answer**: *"Hiding fields only in the frontend would leak raw phone numbers, passport IDs, and street addresses in the HTTP JSON payload (visible in DevTools or Swagger). By masking inside `KitchenController._mask_*` before constructing `KitchenOrderDTO` and `KitchenOrderDetailDTO`, zero raw PII ever crosses the API boundary—as we proved live in Swagger `/docs` and automated in `test_nfr04_kitchen_pii_masking_all_orders`."*

### Q5: You are a solo contributor (`Team A1`). What remains for Sprint 3 before the Final Submission on 07 December 2026?
- **Answer**: *"All 4 UCs, 11 SQL tables, Culinary OS v2.0 UI, Figma 3-page kit, UML implementation models, and 28/28 tests are complete. In Sprint 3 (30 Nov – 07 Dec), I will apply any feedback from today's review back into Part 2 Sections I–III diagrams, complete the Executive Summary, Conclusions, and MarkingSheet self-assessment in the final Word report, and record the 15-minute final walkthrough video with full transcript."*
