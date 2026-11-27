# SaigonBite OFDH — SSD-to-UI Traceability Matrix (`UC1–UC4`)

- **Author**: Le Trung Hung (`522H0032`) — Team A1
- **Figma File**: [`SaigonBite_OFDH_TeamA1_UI_UX`](https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH)
- **Visual Map Node**: Page `02 · Mockups & Prototype` (`2:3`) → Section `SSD-to-UI Map` (`5:209`) → Matrix Card (`5:210`)
- **Contract Reference**: [`docs/CONTRACTS.md`](../CONTRACTS.md)

---

## Complete 15-Row SSD-to-UI Mapping Table

| # | UC | SSD System Operation / Message | REST API Endpoint | Wireframe Badge (`Page 2`) | High-Fi Screen & UI Element (`Page 3`) | Output / Business Rule / Error Guard |
| :-: | :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **UC1** | `requestQuotation(hubId, customerType, items, address, lat, lng)` | `POST /api/uc1/quotations` | `WF-UC1` Badge `①` | `UC1-A` (`3:3`): Hub Q1 Strip, Carto 10 km Map (`0.64 km` Ben Thanh / `4.20 km` `#1002` Figma), Virtual Brand `DishCard`s, `Stepper3Step` Step 1 | Persists `Quoted` draft if eligible; applies `5%` Quiet Kitchen discount (`<=30%` load); rounds partial km `> 3.0` up (`ceil`). |
| **2** | **UC1** | `applyVoucher(orderId, voucherCode)` | `POST /api/uc1/orders/{id}/voucher` | `WF-UC1` Badge `②` | `UC1-A` (`3:3`) & `UC1-Mobile` (`3:239`): Voucher Input (`SAIGON10` / `TOURIST20`) + `Stepper3Step` Step 2 | Single voucher applied after Quiet 5% (`finalTotal >= 0.00`, Rule A-02/DR-06); rejects `OLD2025` (expired), `ARCHIVED50`, or below min order. |
| **3** | **UC1** | `submitOrder(orderId, paymentMethod, channel)` | `POST /api/uc1/orders/{id}/submit` | `WF-UC1` Badge `③` | `UC1-A` (`3:3`) & `UC1-Mobile` (`3:239`): Payment Channel Selector + `Submit Order & Lock Address` CTA (`48px` mobile) | Locks delivery address (`is_address_locked=1`); routes Tourist/Local valid channels (Rule A-04); sets `PendingKitchen` or `PendingPayment`. |
| **4** | **UC1** | `retryOnlinePayment(orderId, channel)` | `POST /api/uc1/orders/{id}/retry-payment` | `WF-UC1` Badge `④` | `UC1-C` (`3:183`): PendingPayment 10m Retry Drawer (`#1012` Claire Dubois live countdown) + Confirmed Receipt (`#1002`) | Supports `VISA`/`MASTERCARD` (Tourist) or `VNPAY`/`MOMO` (Local) online retry (`CASH` blocked); `APPROVED` → `PendingKitchen`, expired `> 10m` → `Cancelled` (DR-01). |
| **5** | **UC1** | Error Recovery (`Out of Radius` / `Hub Busy`) | `POST /api/uc1/quotations` (`200`) | `WF-UC1` Badge `①` (Alt Path) | `UC1-B` (`3:122`): Red Map Ring (`> 25 km` Cu Chi / `12.40 km` Figma), `AlertToast`, `Alternative Quiet Hubs` 1-Click Switch (`Hub Q1`) | Returns `200` `QuoteDTO(eligible=False)` with `OUT_OF_RADIUS` / `HUB_OVERLOADED` (`Hub Q7 16/20`), `alternative_quiet_hubs` suggestions, and blocks Submit CTA. |
| **6** | **UC2** | `getHubList(statusFilter)` | `GET /api/uc2/hubs?status_filter=ALL` | `WF-UC2` Badge `①` | `UC2-A` (`3:273`): Status Filter Pills (`ALL`/`Active`/`Busy`/`Inactive`/`Archived`) + 4 Hub Bento Cards | Renders Hubs `Q1` (`2/20`), `Q3` (`10/20`), `Q7` (`16/20`), `TD` (`0/15`) with 20-slot `SegmentedLoadMeter` (`30%` / `80%` ticks). |
| **7** | **UC2** | `createHub(hubDto, capDto)` | `POST /api/uc2/hubs` | `WF-UC2` Badge `②` | `UC2-A` (`3:273`): `+ Create Cloud-Kitchen Hub` CTA & Form | Persists new `hubs` + `kitchen_capacity` rows (`active=0`) and records `CREATE_HUB` in `admin_audit_logs`. |
| **8** | **UC2** | `updateHubCapacity(hubId, capDto)` | `PUT /api/uc2/hubs/{id}` | `WF-UC2` Badge `③` | `UC2-A` (`3:273`): Capacity Inspector (`max=20`, `busy=16`, `quiet=5%`) + `Save Hub Changes` CTA | Re-evaluates `Active`/`Busy` threshold state dynamically and persists `UPDATE_HUB` audit entry. |
| **9** | **UC2** | `suspendHub(hubId, reason)` / `activateHub(hubId)` | `POST /api/uc2/hubs/{id}/suspend\|activate` | `WF-UC2` Badge `③` | `UC2-A` (`3:273`): Hub Lifecycle Controls + `Admin Audit Logs` feed (`SUSPEND_HUB` on Hub TD) | Transitions `Active` ↔ `Inactive` when `activeOrdersCount == 0` and writes `admin_audit_logs` (DR-04). |
| **10** | **UC2** | `archiveHub(hubId, reason)` | `POST /api/uc2/hubs/{id}/archive` | `WF-UC2` Badge `④` | `UC2-B` (`3:431`): Archive Guard (`HTTP 400 ACTIVE_ORDERS_EXIST`) | Blocks soft-archive of `Hub Q1` (`activeOrdersCount = 2 > 0`, `400 ACTIVE_ORDERS_EXIST`); permits archiving `Hub TD` (`0` active orders). |
| **11** | **UC3** | `getIncomingQueue(hubId)` | `GET /api/uc3/hubs/{id}/queue` | `WF-UC3` Badge `①` | `UC3-A` (`5:2`): Dark KDS Ticket Grid (`#1006`, `#1007`, `#1009`) | Zero raw PII in queue DTO (`NFR-04`); `#1006` highlights `SLA > 5m • ALERT ONLY (NO AUTO-REJECT)` (Rule A-06). |
| **12** | **UC3** | `getOrderDetails(orderId)` | `GET /api/uc3/orders/{id}/details` | `WF-UC3` Badge `②` | `UC3-A` (`5:2`): `Order #1006 Detail Inspector` + `PIIShield` + `#FEF08A` Allergen Note Box | Masks phone (`090****766`), passport (`SG****23`), name (`P*** B***`), and street address (`[Masked Street] — District 1`, `NFR-04`). |
| **13** | **UC3** | `confirmOrder(orderId)` | `POST /api/uc3/orders/{id}/confirm` | `WF-UC3` Badge `③` | `UC3-A` (`5:2`): `54px` Emerald `Confirm Order (Atomic)` Button | Atomic transaction (`BEGIN IMMEDIATE`) updates `order_status = Preparing` and increments `active_orders_count` (`NFR-03` rollback on fault). |
| **14** | **UC3** | `rejectOrder(orderId, reason)` / `archiveRejectedOrder(orderId)` | `POST /api/uc3/orders/{id}/reject\|archive` | `WF-UC3` Badge `④` | `UC3-B` (`5:73`): Reject Modal (`#1007` Mandatory Reason → `RefundPending`) + Fulfilment Simulator Bar (`#1009`) | Online paid order triggers `RefundPending`; `Mark Delivered` on `#1009` fires `decrement_load()` (`2 -> 1`, DR-05); archive sets `is_archived=1` retaining terminal status for UC4. |
| **15** | **UC4** | `loadReportFilters()` / `generateReport(criteria)` / `exportReport(reportId, format)` | `GET /api/uc4/filters`, `POST /api/uc4/reports`, `GET /api/uc4/reports/{id}/export` | `WF-UC4` Badges `① ② ③ ④` | `UC4-A` (`5:91`) Executive BI (`KPICard`s, Bar/Donut Charts, NFR Proof Bar, CSV/PDF) & `UC4-B` (`5:172`) Empty/Invalid State | `NFR-02` `< 3.0s` (`149.92 ms` @ 50k benchmark; `< 5 ms` live seed; `14 ms` Figma sample), `NFR-05` Exact Decimal (`Delta VND 0.00`), `EmptyDataset` `0.00%`, `HTTP 400 INVALID_DATE_RANGE`. |

---

## Mobile UC1 Showcase (`390 × 844 px` — iPhone 15)
- **Frame**: `UC1-Mobile · Consumer Checkout (390×844 iPhone 15)` (`3:239`)
- **Coverage**: Demonstrates responsive Foreign Tourist (`TOURIST · EN`) flow with compact Carto HCMC map sheet (`4.20 km • Quiet -5%`), inline 3-step SSD pill (`① Quote -> ② SAIGON10 -> ③ VISA`), dish summary, exact VND breakdown (`167,000 ₫`), and sticky `48px` bottom `Submit Order` CTA.
