# SaigonBite OFDH (Team A1) — Final Release v2.0: 10-Minute Presentation & 4-Minute Live Demo Script

- **Presenter**: Le Trung Hung (`522H0032`) — Team A1
- **Release & UI Baseline**: **Final Release `v2.0`** · **Storefront `v3.1` (Fresh Saigon Emerald `#00B14F`)** · **1-Click Role-Based Staff Portal**
- **Slide Deck**: [`submission/TeamA1_Presentation_for_SaigonBite.pptx`](../submission/TeamA1_Presentation_for_SaigonBite.pptx) (**16 slides**, `13.333 × 7.5 in`)
- **Live App URL**: `http://127.0.0.1:8000` | **Swagger API**: `http://127.0.0.1:8000/docs`

---

## 1. Pre-Flight Setup Checklist (Run 10 Minutes Before Presentation)

1. **Terminal (Start FastAPI + SQLite WAL Server)**:
   ```bash
   cd SaigonBite-OFDH-TeamA1
   source .venv/bin/activate
   uvicorn src.main:app --host 127.0.0.1 --port 8000
   ```
2. **Pre-Verify Automated Tests (Optional Second Terminal Ready)**:
   - Keep a second terminal ready if the lecturer asks to run `.venv/bin/pytest -v` (`28 passed`: `T-01`–`T-20` post-conditions + `1` E2E + `5` NFRs + `2` catalog/health).
3. **Browser Setup (2 Tabs Ready at Full Screen / 100% Zoom)**:
   - **Tab 1**: `http://127.0.0.1:8000` → Open the **Hidden Demo & QA Drawer** via **`Ctrl+Shift+D`** (or **`Cmd+Shift+D`** / click footer **`Demo Tools`** `#btn-open-demo-drawer`) → click **`Reset Demo DB`** (`#btn-reset-demo`) and confirm so all 4 HCMC Hubs (`Hub #1: 2/20`, `Hub #2: 10/20`, `Hub #3: 16/20 Busy`, `Hub #4: 0/15 Inactive`) and 12 seed orders start clean. Close the drawer so the clean **Fresh Saigon Emerald Storefront (`v3.1`)** is displayed.
   - **Tab 2**: `http://127.0.0.1:8000/docs` → Scroll to **`UC3 - Kitchen Order Decision`** so **`GET /api/uc3/orders/{order_id}/details`** is 1 click away for the live `NFR-04` PII proof trick.
4. **PowerPoint Ready**: Open `submission/TeamA1_Presentation_for_SaigonBite.pptx` (16 slides) in Slide Show mode, and keep `docs/demo_screenshots/` ready in Finder/Preview as an offline backup.

> **Offline Wi-Fi Note**: If classroom Wi-Fi is unavailable, Leaflet OpenStreetMap tiles show a blank tile grid while **Haversine pins, 10 km radius circles, and connecting lines still draw and calculate accurately**. Switch to `docs/demo_screenshots/` only if the browser crashes.

---

## 2. Master 10-Minute Time Budget

| Window | Duration | Segment | Target Focus |
| :--- | :---: | :--- | :--- |
| **0:00 – 4:15** | `4m 15s` | **Slides 1–13** | Cover, Vision/Scope, M1 (Specs, Domain, Activity, SSD, State), M2 (DCD, 4-Layer Packages, OOD/CRC), Figma → Storefront `v3.1`, SSD-to-UI, `20/20` Tests, M3 (11-Table ERD, Code, `DR-01`–`DR-06`), Demo Roadmap |
| **4:15 – 8:15** | `4m 00s` | **Live Demo** | `UC2` Administrator (0:45) → `UC1` Storefront `v3.1` (1:15) → `UC3` Kitchen Display + Swagger PII (1:15) → `UC4` Operations Manager + Exports (0:45) |
| **8:15 – 10:00** | `1m 45s` | **Slides 14–16** | `5/5` NFR Benchmarks (`161.83 ms` @ 50k), 3-Sprint Scrum (`44/44 pts` Closed), Release `v2.0` Conclusion & Q&A |

---

## 3. Part A — Slides 1–13 Talking Points (`0:00 – 4:15`)

- **Slide 1 (0:15 — Cover)**: *"Em chào thầy/cô, em là Lê Trung Hùng (522H0032), Team A1. Hôm nay em xin trình bày sản phẩm hoàn chỉnh Final Release v2.0 cho nền tảng SaigonBite OFDH gồm 4 Use Case khép kín."*
- **Slide 2 (0:20 — Vision & Scope)**: Introduce Ho Chi Minh City multi-brand virtual kitchen problem, 4 integrated UCs (`UC1`–`UC4`), and 5 strict NFRs (`NFR-01`–`NFR-05`).
- **Slide 3 (0:20 — M1: Use Case Specs & Domain Model)**: Highlight 4 actors (`Customer`, `Administrator`, `Kitchen Staff`, `Operations Manager`), 15 SSD operations, and core domain entities.
- **Slide 4 (0:20 — M1: Activity Diagrams & SSDs)**: Point to multi-branch UC1 checkout (`Quiet -5%`, voucher, COD vs Online `PendingPayment`) and UC3 decision workflows.
- **Slide 5 (0:15 — M1: State Machine Diagrams)**: Highlight `Order` lifecycle (`Quoted → PendingPayment / PendingKitchen → Preparing → Delivered / Rejected / Cancelled`) and `Hub` capacity states (`Active ↔ Busy ↔ Inactive → Archived`).
- **Slide 6 (0:25 — M2: DCD & 4-Layer Package Diagram)**: Emphasize strict top-down dependency (`view → api → controller → domain/dto → dao`) with **zero** FastAPI/SQLite imports inside `src/domain/`.
- **Slide 7 (0:20 — M2: OOD, CRC & Atomic Sequences)**: Point to `BEGIN IMMEDIATE / COMMIT / ROLLBACK` (`NFR-03`) and backend PII masking inside `KitchenController` (`NFR-04`).
- **Slide 8 (0:20 — UI/UX & Figma Progression)**: Show the 4-stage Figma kit (`Sketch → Wireframe → Mockup → Prototype`, baseline `v2.0`) and its evolution into live **Storefront `v3.1` (Fresh Saigon Emerald `#00B14F`)**.
- **Slide 9 (0:20 — SSD-to-UI Traceability)**: Walk through 100% parity across all 15 SSD operations and the 3-mode shell (Customer Storefront, 1-Click Role-Based Staff Portal, Hidden Demo Drawer).
- **Slide 10 (0:20 — Test Cases `T-01`–`T-20` & E2E)**: Summarize `34/34` automated tests (`5` per UC + `0.103s` full-loop E2E + `5` NFRs + `6` edge-case regressions).
- **Slide 11 (0:20 — M3: 11-Table ERD & SQL Schema)**: Point out `NUMERIC(12,2)` on every money column (`NFR-05`), `payment_transactions` (`DR-01`), and 5 composite indexes (`NFR-02`).
- **Slide 12 (0:25 — M3: Implementation Code & `DR-01`–`DR-06`)**: Explain design refinements closing Part 2 gaps (`DR-01` payment persistence, `DR-03` real HCMC Haversine, `DR-05` fulfilment simulator).
- **Slide 13 (0:15 — Live Demo Roadmap)**: Preview the continuous 4-minute loop (`UC2 → UC1 → UC3 → UC4`) and switch directly to `http://127.0.0.1:8000`.

---

## 4. Part B — 4-Minute Live Demo Click-by-Click (`4:15 – 8:15`)

### Minute 4:15 – 5:00 (45s) — UC2: Hub Operations & Capacity (`Administrator`)
1. From the Storefront (`/`), scroll to the footer and click **`Partner & Staff Portal →`** (`#btn-open-portal`) → on the 1-Click Staff Sign-In screen (`#staff-signin-view`), click **`Administrator`** (`ADMIN-522H0032` / `Open Hub Operations →`) to enter **Hub Operations** (`#tab-uc2`).
2. Point at the **20-Segment Kitchen Load Meter** (`30% Quiet` & `80% Busy` ticks):
   - **Hub #1 (`SaigonBite Hub Q1 - Ben Thanh`)**: `2 / 20` (`10%`) → emerald **`⚡ Quiet -5%`** badge.
   - **Hub #3 (`SaigonBite Hub Q7 - Phu My Hung`)**: `16 / 20` (`80%`) → crimson **`Busy`** status (auto-blocks UC1 orders).
3. **Demo Archive Guard (`FR-09`)**: On **Hub #1**, click **`Archive`** → enter `"Demo guard check"` → click **`Archive Hub`** → point at the red guard toast: **`"Cannot archive Hub 'SaigonBite Hub Q1 - Ben Thanh' while 2 active order(s) exist (FR-09)."`** (`HTTP 400 ACTIVE_ORDERS_EXIST`). *(Optionally archive **Hub #4 `Inactive` (`0/15`)** if asked to prove zero-load archiving succeeds.)*
4. **Demo Create Hub**: On the right **`Create Hub`** form, enter:
   - Hub Name: `SaigonBite Hub Binh Thanh` | District: `Binh Thanh` | Street Address: `208 Nguyen Huu Canh, Binh Thanh, HCMC` *(lat `10.7950`, lng `106.7218`, radius `10.0`, max `20`, busy `16`, quiet `0.05` are pre-filled)*
   - Click **`Create Hub`** → new Hub card appears at `0 / 20` (`Active`, `⚡ Quiet -5%`) and a **`CREATE_HUB`** audit row appears in **`Activity Log`**.
5. Click **`← Back to Storefront`** (`#btn-back-storefront`) in the top portal header.

### Minute 5:00 – 6:15 (75s) — UC1: Place an Order (`Storefront v3.1 · Fresh Saigon Emerald`)
1. **Bilingual Toggle & Interactive Location Modal**:
   - Click **`VI`** then back to **`EN`** (`#lang-vi` / `#lang-en`) in the storefront header to show live bilingual menu & labels.
   - Click the header **Delivery Location & Kitchen Pill** (`#btn-open-location-modal`, `120 Nguyen Hue · District 1 • Q1 - Ben Thanh`) → opens **`#location-modal`** (**Delivery Location & Kitchen Hub**) with the **Leaflet Map** (`10 km` Haversine ring, `Ben Thanh Market (Q1)` & `Landmark 81 (Binh Thanh)` quick spots, draggable pin, Hub cards). Confirm **Hub #1 (`Q1 - Ben Thanh`, `⚡ Quiet -5%`)** is selected and click **`Confirm Location`** (`#btn-confirm-location`).
2. **Food-First Menu & Out-of-Stock Sync**:
   - Point out dish `#9 Fresh Orange & Carrot Cold-Press` shows the **`Sold Out`** overlay at Hub Q1.
   - Click **`+ Add`** on **`Special Rare & Brisket Beef Pho`** (`75,000 đ` / `75,000 VND`) to add it to **Your Bag & Checkout** (`#bag-panel`). *(Optional: also add **`Grilled Chicken Quinoa Salad`** `85,000 VND` if you want `160,000 VND` subtotal to showcase `TOURIST20 -20k`.)*
3. **Edge-Case Guards via Hidden Demo Drawer (`Ctrl+Shift+D` / `Cmd+Shift+D` or footer `Demo Tools`)**:
   - Open **`Demo Tools`** (`#btn-open-demo-drawer` or **`Ctrl+Shift+D`**) → click **`📍 Set Out-of-Radius Pin (Cu Chi > 25 km)`** (`#btn-qa-cuchi`) → automatically triggers quotation and displays **`#uc1-quote-error`** (`Outside Delivery Radius` / `OUT_OF_RADIUS`, blocking **`Place Order`**).
   - Click the header **Location Pill** → click **`Ben Thanh Market (Q1)`** → **`Confirm Location`** to restore District 1 (`~0.64 km • Eligible`).
   - Re-open **`Demo Tools`** → click **`🔥 Select Busy Hub Q7 (16/20 Overloaded)`** (`#btn-qa-busy-q7`) → **`#uc1-quote-error`** displays **`Kitchen Currently Busy`** (`HUB_OVERLOADED`) with **`Switch to a nearby available kitchen:`** (`#uc1-alt-hubs-list`) → click **`Switch →`** on **`SaigonBite Hub Q1 - Ben Thanh`** (`-5%`), which switches back to Hub Q1 and recalculates the quote!
4. **Quotation Breakdown & Promo Code Guards**:
   - Verify **`Review Total & Checkout`** (`#btn-request-quote`) rendered **`#uc1-quote-result`** (**Order Summary**):
     - `Subtotal: 75,000 VND`, `Delivery Fee (0.64 km): 15,000 VND`, **`Off-Peak Kitchen (-5%): -3,750 VND`**.
   - Click **`SAIGON10 -10k`** chip (or type `SAIGON10` + click **`Apply`** `#btn-apply-voucher`) → **`#uc1-q-voucher-row`** shows **`Promo Discount (SAIGON10): -10,000 VND`**, updating Total to **`76,250 VND`** *(or `147,000 VND` if using 2 dishes + `TOURIST20`)*.
   - **Single-Voucher & Expiry Guard**: Click **`SAIGON10`** a second time — or open **`Demo Tools`** and click **`🎟 Test Expired Promo (OLD2025)`** (`#btn-qa-expired-promo`) → inline rose alert **`#uc1-voucher-error`** rejects the duplicate/expired code without altering the `76,250 VND` total.
5. **Customer Profile, Online Payment & Receipt Modal (`#receipt-modal`)**:
   - Under **Delivery Details**, select **`Local Resident`** (`Nguyen Minh Anh`, `0903123456`) → click **`Online Payment`** (`#btn-pay-online`) → keep channel **`VNPAY`** — **OR** explicitly switch to **`Tourist / Hotel`** (`#btn-cust-tourist`, auto-fills `Emma Watson`, Passport `UK9823411`, `Caravelle Saigon Hotel`, `Room 1402`, switching allowed channels to `CASH`, `VISA`, `MASTERCARD` per Rule A-04) → click **`Online Payment`** → select **`VISA`**.
   - *(DR-01 Note: Online Gateway Simulator in **`Demo Tools`** `#demo-gateway-sim` supports **`APPROVED`** and **`DECLINED`** plus **`⏱ Simulate 10m Timeout on Latest Pending Order`** (`#btn-qa-expire-pending`). Point briefly at the header **`Pending Payment`** pill `#btn-toggle-pending-drawer` showing seeded `#1012` Claire Dubois with live 10-minute retry window in `#pending-payment-modal`.)*
   - Click **`Place Order`** (`#btn-submit-order`) → **`#receipt-modal`** opens with **Order Confirmed & Sent to Kitchen**, 4-step status tracker (`Placed → Paid / COD → Kitchen → Delivered`), masked confirmation ID (`SB-••13`), status **`PendingKitchen`**, and **`🔒 Address Locked`**. Click **`Close`** (`#btn-close-receipt-modal`).

### Minute 6:15 – 7:30 (75s) — UC3: Kitchen Display (`Kitchen Staff — Hub Q1`) + Swagger `/docs` PII Proof
1. Scroll to Storefront footer and click **`Partner & Staff Portal →`** → click **`Switch Role`** (`#btn-switch-role`) if already signed in as Admin → select **`Kitchen Staff — Hub Q1`** (`KDS-HUB1` / `Open Kitchen Display →`) → opens **Kitchen Display** (`#tab-uc3`, Obsidian Dark KDS).
2. Click **`#1006`** in **`Kitchen Queue`**:
   - Point at amber **`> 5m Delayed — Kitchen attention required`** alert banner (Assumption A-06 — alert only, never auto-rejected) and yellow `NOTE: Thêm nước béo` chip.
   - Point at **`Privacy Protected`** indigo panel: `P*** B***`, `090****766`, `[Masked Street] — District 1`.
3. Click the newly placed **`#1013`** in **`Kitchen Queue`**:
   - Verify masked customer PII (`N*** A***` / `090****456` for Local, or `E*** W***` / `UK****11` for Tourist).
   - Optionally click **`⏱ Simulate +5m Delay`** (`#btn-uc3-sim-sla`) to show the live `SLA > 5m` delay trigger.
4. **Swagger `/docs` PII Proof Trick (15 seconds)**:
   - Switch to **Tab 2 (`http://127.0.0.1:8000/docs`)** → section **`UC3 - Kitchen Order Decision`**.
   - Expand **`GET /api/uc3/orders/{order_id}/details`** → click **`Try it out`** → type **`1013`** → click **`Execute`**.
   - Show the raw `200` JSON response body: *"Thầy/cô xem trực tiếp raw JSON từ API trả về: không hề có số điện thoại/passport thật hay địa chỉ chi tiết — backend `KitchenController` đã mask trước khi gửi qua mạng (`NFR-04`)."*
5. **Atomic Confirm + Fulfilment Loop (`NFR-03` & `DR-05`)**:
   - Switch back to **Tab 1**. Note **`Live Hub Load: 2 / 16 / 20`**.
   - Click **`✓ Confirm Order`** (`#btn-uc3-confirm`) → `#1013` flips to `Preparing` and **`Live Hub Load`** atomically increments **`2 → 3 / 16 / 20`** (`NFR-03`).
   - Click **`✓ Mark Delivered`** (`#btn-uc3-deliver`) → `#1013` flips to `Delivered` and **`Live Hub Load`** decrements **`3 → 2 / 16 / 20`**.

### Minute 7:30 – 8:15 (45s) — UC4: Analytics (`Operations Manager`) & CSV/PDF Exports
1. In the top portal header (`#portal-header`), click **`Switch Role`** (`#btn-switch-role`) → click **`Operations Manager`** (`MGR-OPS` / `Open Analytics →`) → opens **Analytics** (`#tab-uc4`, Executive BI).
2. Click **`Generate Report`** (`#btn-uc4-generate`) with default `2026-11-01 → Today`, `All Hubs (Full Network)`.
3. Point at the dark NFR verification strip (`#uc4-nfr-strip`):
   - **`Query Speed`**: `~2–6 ms` (well under `3000 ms`, `NFR-02`).
   - **`Reconciliation Variance`**: **`VND 0.00`** (`NFR-05`).
   - **`Net Sales (Delivered)`**: updates live to **`861,250 VND`** (`6 delivered` = seed `785,000 VND` + just-delivered `#1013` `76,250 VND`; or `932,000 VND` if 2-dish + `TOURIST20`).
4. Click **`Empty Period Check (2025-01-01 → 2025-01-02)`** (`#btn-uc4-preset-empty`) → displays graceful **`No Orders Found in Selected Period`** (`EmptyDataset`) banner and `0.0%` KPIs with zero division-by-zero errors.
5. Click **`Nov 2026 Active Period (2026-11-01 → Today)`** (`#btn-uc4-preset-nov`) to restore active data, then click **`⬇ Export CSV`** (`#btn-uc4-export-csv`) and **`⬇ Export PDF`** (`#btn-uc4-export-pdf`) to download reconciled reports. *(Use **`← Back to Storefront`** or **`Sign Out`** to return to `/` cleanly.)*

---

## 5. Part C — Slides 14–16 Closing (`8:15 – 10:00`)

- **Slide 14 (0:35 — 5-NFR Verification & Benchmarks)**: Call out measured automated results: **`NFR-01` `p95 = 7.27 ms`** (200 quotes), **`NFR-02` `161.83 ms`** (50,012 orders), **`NFR-03` fault-injection rollback PASS**, **`NFR-04` `0` PII leaks**, **`NFR-05` `VND 0.00` variance** (`VND 4,505,785,000.00` reconciled).
- **Slide 15 (0:35 — 3-Sprint Scrum Delivery & Traceability Integrity)**: Show all 3 sprints closed (`44/44` story points Done across Sprints 1–3, `0` remaining hours, full traceability from Part 2 SRS → UML → SQL → FastAPI → Storefront `v3.1` → `34/34` tests).
- **Slide 16 (0:35 — Conclusion, Release `v2.0` & Q&A)**: Confirm Final Release **`v2.0`** packaged and verified; invite lecturer questions.

---

## 6. Offline / Crash Contingency Plan

If the local server or browser stalls during the live demo, immediately present these pre-captured `2880×1800` screenshots + raw automated test log without losing momentum:
1. **UC1 Live Storefront**: [`docs/demo_screenshots/01_live_uc1_consumer_order.png`](../docs/demo_screenshots/01_live_uc1_consumer_order.png)
2. **UC2 Hub Operations**: [`docs/demo_screenshots/02_live_uc2_admin_hubs.png`](../docs/demo_screenshots/02_live_uc2_admin_hubs.png)
3. **UC3 Kitchen Display (Dark KDS)**: [`docs/demo_screenshots/03_live_uc3_dark_kds.png`](../docs/demo_screenshots/03_live_uc3_dark_kds.png)
4. **UC4 Analytics & Reports**: [`docs/demo_screenshots/04_live_uc4_executive_bi.png`](../docs/demo_screenshots/04_live_uc4_executive_bi.png)
5. **Swagger `/docs` API**: [`docs/demo_screenshots/05_live_swagger_api_docs.png`](../docs/demo_screenshots/05_live_swagger_api_docs.png)
6. **Raw Automated Test Log**: [`docs/test_evidence/pytest_output.txt`](../docs/test_evidence/pytest_output.txt) (`28 passed`)

---

## 7. Top 5 Likely Lecturer Questions & Crisp Answers

### Q1: Why do your SQL schema and code include `payment_transactions`, `suspend_hub`, or `Haversine` coordinates that differed slightly from Part 2?
- **Answer**: *"We documented these cleanly in our Design Refinement Log (`DR-01`–`DR-06` in `docs/CONTRACTS.md`). Every refinement either closed a Part 2 open item or resolved an ambiguity without breaking the Part 2 contract—for example, `DR-01` implements `PaymentTransaction` + `PaymentDAO` flagged as a boundary gap in Section 2.3.5 so `PendingPayment` 10-minute retry is genuinely persisted, and `DR-03` adds real HCMC latitude/longitude coordinates so Haversine distance works dynamically on the map."*

### Q2: How do you guarantee `active_orders_count` on a Hub never drifts out of sync with `order_status` if an error occurs mid-confirmation?
- **Answer**: *"Both updates run inside a single `BEGIN IMMEDIATE / COMMIT / ROLLBACK` SQLite transaction via `DatabaseManager.transaction()` in `src/dao/db.py`. We explicitly proved this in `tests/test_nfrs.py::test_nfr03_atomic_rollback_fault_injection` by injecting a `RuntimeError` right after setting `order_status='Preparing'` and asserting that both `order_status` rolled back to `PendingKitchen` and `active_orders_count` remained `2`."*

### Q3: How does the system guarantee zero floating-point rounding discrepancies (`VND 0.00` tolerance) in UC1 pricing and UC4 reports?
- **Answer**: *"All monetary columns use `NUMERIC(12,2)` in SQLite, domain calculations use Python `Decimal` rounded to `0.01`, and `ReportDAO` scales amounts into integer `xu` (`ROUND(amount * 100)`) before SQL aggregation, converting back via `Decimal`. `NFR-05` verifies `reconciliation_delta == VND 0.00` (displayed as **Reconciliation Variance: VND 0.00** in Analytics) on both the seed database and a 50,012-row database totaling `VND 4,505,785,000.00`."*

### Q4: Why is PII masking done in `KitchenController` instead of simply hiding fields in JavaScript (`app.js`)?
- **Answer**: *"Hiding fields only in the frontend would leak raw phone numbers, passport IDs, and street addresses in the HTTP JSON payload (visible in DevTools or Swagger). By masking inside `KitchenController._mask_*` before constructing `KitchenOrderDTO` and `KitchenOrderDetailDTO`, zero raw PII ever crosses the API boundary—as proved live in Swagger `/docs` (`UC3 - Kitchen Order Decision`) and automated in `test_nfr04_kitchen_pii_masking_all_orders`."*

### Q5: You are a solo contributor (`Team A1`). How did you close Sprint 3 and verify readiness for the Final Submission?
- **Answer**: *"Sprint 3 is closed at `44/44` total story points across all three sprints (`Release v2.0`). All 4 Use Cases, 11 SQLite WAL tables, Storefront `v3.1` (Fresh Saigon Emerald) with 1-Click Role-Based Staff Portal, Figma 3-page design kit, 16 synchronized Part 1–3 UML diagrams, `34/34` automated tests (`5/5` NFR benchmarks), Executive Summary & Conclusions in the final Word report, Marking Workbook, and the 16-slide final presentation deck are complete and cross-checked."*
