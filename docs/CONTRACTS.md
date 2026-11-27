# SaigonBite OFDH — Shared Implementation Contracts (Single Source of Truth)

- **Team**: Team A1 | **Author**: Le Trung Hung (`522H0032`)
- **Purpose**: Frozen contract produced in **Wave 1 (Group 1: `FOUNDATION`)** so Wave 2 tracks (**Group 2 Backend-4UC**, **Group 3 UI-UX**, **Group 4 UML-MODELS**) can run in parallel with **zero drift** in table names, DTO schemas, method signatures, or API routes.

---

## 1. Design Refinement Log (Part 2 → Part 3)
*(Include directly in Report Section 4.1 to show disciplined architectural evolution without "deviation from design" penalty)*

| # | Area | Part 2 Baseline | Part 3 Refinement & Engineering Rationale |
| :-: | :--- | :--- | :--- |
| **DR-01** | `PaymentTransaction` & `PaymentDAO` | Present in Domain Model & UC1 Activity, omitted in UC1 DCD (logged as gap in Sec 2.3.5). | Added `payment_transactions` table, `PaymentTransaction` entity, and `PaymentDAO`. Orders + lines + payment transaction are persisted **before** gateway authorization so declined ONLINE orders genuinely remain in `PendingPayment` for 10-minute retry. |
| **DR-02** | Local vs. Tourist & Bilingual Catalogue | Modeled in Actor generalization only; absent in UC1 DCD. | Added `customer_type` (`LOCAL`/`TOURIST`), channel validation (`VNPAY`/`MOMO` vs `VISA`/`MASTERCARD` + `CASH`), hotel/room fields, bilingual `virtual_brands` + `menu_items` + `hub_menu_availability`, and EN/VI UI toggle. |
| **DR-03** | Haversine Radial Distance | `Hub.calculateDistanceKm(String)` lacked coordinates. | Updated to `calculate_distance_km(delivery_lat, delivery_lng)` using GPS Haversine formula with real HCMC Hub coordinates (`hubs.latitude`, `hubs.longitude`). |
| **DR-04** | UC2 Lifecycle & Audit Completeness | `suspendHub()`/`activateHub()` existed on `Hub` entity only; not wired in `HubController`/`HubManagementForm`. | Wired `suspend_hub(hub_id, reason)` and `activate_hub(hub_id)` across all 4 layers plus `admin_audit_logs` table (matching UC2 Activity Diagram). |
| **DR-05** | Unified Entity Signatures & Fulfilment Loop | `KitchenCapacity.incrementLoad()` returned `void` in UC2 vs `int` in UC3; no live demo path to decrement load or reach `Delivered`. | Unified all entity signatures in `src/domain/entities.py` (`increment_load() -> int`, `decrement_load() -> int`); added `A-06` 5-min SLA alert badge (no auto-reject) and a lightweight Fulfilment Simulator (`markReady` → `deliver`/`failDelivery`) so live UC1 → UC3 → UC4 integration is verifiable end-to-end. |
| **DR-06** | Rule A-02 Finalization | Partial-km rounding & discount stacking marked open. | Locked deterministic rules: partial km above 3.0 km rounds up (`ceil`); Quiet-Kitchen Incentive (5% on subtotal when load ≤ 30%) applies first, followed by at most 1 Voucher (`finalTotal >= 0.00`). |

---

## 2. Database Schema Contract (11 Tables — `sql/02_create_tables.sql`)
1. `hubs` (PK: `hub_id`)
2. `kitchen_capacity` (PK: `capacity_id`, FK UNIQUE: `hub_id → hubs.hub_id`)
3. `virtual_brands` (PK: `brand_id`)
4. `menu_items` (PK: `menu_item_id`, FK: `brand_id → virtual_brands.brand_id`)
5. `hub_menu_availability` (PK: `(hub_id, menu_item_id)`)
6. `vouchers` (PK: `voucher_code`)
7. `orders` (PK: `order_id`, FK: `hub_id`, `voucher_code`)
8. `order_lines` (PK: `order_line_id`, FK: `order_id`, `menu_item_id`)
9. `payment_transactions` (PK: `transaction_id`, FK: `order_id`)
10. `report_audit_logs` (PK: `report_id`, FK: `hub_filter_id`)
11. `admin_audit_logs` (PK: `audit_id`, FK: `hub_id`)

---

## 3. REST API Contract (FastAPI — Base URL: `/api`)

### System & Reference Endpoints
| Method | Endpoint | Purpose | Response Schema |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/health` | Health + DB status | `{status, db_path, team, author}` |
| `POST` | `/api/demo/reset` | 1-click Reset Demo DB to clean seed | `{status, message}` |
| `GET` | `/api/catalog/hubs/{hub_id}/menu` | List Virtual Brands & MenuItems with availability at `hub_id` | `List[MenuItemDTO]` |
| `GET` | `/api/catalog/vouchers` | List sample vouchers (for demo helper hints) | `List[dict]` |

### UC1 — Place an Order (`/api/uc1`)
| Method | Endpoint | SSD / Controller Mapping | Request → Response |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/uc1/quotations` | `OrderController.request_quotation(req)` | `QuoteRequestDTO` → `QuoteDTO` (persists `Quoted` draft if eligible; else returns `alternative_quiet_hubs`) |
| `POST` | `/api/uc1/orders/{order_id}/voucher` | `OrderController.apply_voucher(order_id, voucher_code)` | `ApplyVoucherRequestDTO` → `QuoteDTO` |
| `POST` | `/api/uc1/orders/{order_id}/submit` | `OrderController.submit_order(order_id, req)` | `SubmitOrderRequestDTO` → `OrderConfirmationDTO` |
| `POST` | `/api/uc1/orders/{order_id}/retry-payment` | `OrderController.retry_online_payment(order_id, req)` | `RetryPaymentRequestDTO` → `OrderConfirmationDTO` (handles APPROVED / DECLINED / EXPIRED → `Cancelled`) |
| `GET` | `/api/uc1/orders/pending-payment` | `OrderController.get_pending_payment_orders()` | `List[OrderConfirmationDTO]` |

### UC2 — Manage Hubs & Kitchen Capacity (`/api/uc2`)
| Method | Endpoint | SSD / Controller Mapping | Request → Response |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/uc2/hubs?status_filter=ALL` | `HubController.get_hub_list(status_filter)` | Query `ALL\|Active\|Busy\|Inactive\|Archived` → `List[HubSummaryDTO]` |
| `POST` | `/api/uc2/hubs` | `HubController.create_hub(hub_dto, cap_dto)` | `CreateHubRequestDTO` → `HubResponseDTO` |
| `PUT` | `/api/uc2/hubs/{hub_id}` | `HubController.update_hub_capacity(hub_id, ...)` | `UpdateHubRequestDTO` → `HubResponseDTO` |
| `POST` | `/api/uc2/hubs/{hub_id}/suspend` | `HubController.suspend_hub(hub_id, reason)` | `SuspendHubRequestDTO` → `HubResponseDTO` |
| `POST` | `/api/uc2/hubs/{hub_id}/activate` | `HubController.activate_hub(hub_id)` | Empty → `HubResponseDTO` |
| `POST` | `/api/uc2/hubs/{hub_id}/archive` | `HubController.archive_hub(hub_id, archive_reason)` | `ArchiveHubRequestDTO` → `HubResponseDTO` |
| `GET` | `/api/uc2/audit-logs` | `HubController.get_audit_logs(limit)` | `List[AdminAuditLogDTO]` |

### UC3 — Confirm or Reject an Incoming Order (`/api/uc3`)
| Method | Endpoint | SSD / Controller Mapping | Request → Response |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/uc3/hubs/{hub_id}/queue?include_terminal=true` | `KitchenController.get_incoming_queue(hub_id)` | `List[KitchenOrderDTO]` (**zero raw PII**) |
| `GET` | `/api/uc3/orders/{order_id}/details` | `KitchenController.get_order_details(order_id)` | `KitchenOrderDetailDTO` (**strictly masked PII — NFR-04**) |
| `POST` | `/api/uc3/orders/{order_id}/confirm` | `KitchenController.confirm_order(order_id)` | Empty → `OrderDecisionDTO` (**atomic transaction — NFR-03**) |
| `POST` | `/api/uc3/orders/{order_id}/reject` | `KitchenController.reject_order(order_id, reason)` | `RejectOrderRequestDTO` → `OrderDecisionDTO` |
| `POST` | `/api/uc3/orders/{order_id}/archive` | `KitchenController.archive_rejected_order(order_id)` | Sets `is_archived=1` (preserves terminal `order_status` for UC4) → `OrderDecisionDTO` |
| `POST` | `/api/uc3/orders/{order_id}/simulate-sla` | Demo helper: age `created_at` by 6 min to trigger A-06 SLA alert without auto-rejecting | `KitchenOrderDTO` |
| `POST` | `/api/uc3/orders/{order_id}/simulate-fulfilment?outcome=DELIVERED\|DELIVERY_FAILED` | Demo Fulfilment Simulator: advances `Preparing` → `Delivered`/`DeliveryFailed`, fires `decrement_load()` & updates Hub status | `OrderDecisionDTO` |

### UC4 — Produce Management Reports (`/api/uc4`)
| Method | Endpoint | SSD / Controller Mapping | Request → Response |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/uc4/filters` | `ReportController.load_report_filters()` | `ReportFilterInitDTO` |
| `POST` | `/api/uc4/reports` | `ReportController.generate_report(criteria)` | `ReportCriteriaDTO` → `ManagementReportDTO` (includes `reconciliation_delta == 0.00` & `query_latency_ms`) |
| `GET` | `/api/uc4/reports/{report_id}/export?format=CSV\|PDF` | `ReportController.export_report(report_id, fmt)` | Streaming file download (`text/csv` or `application/pdf`) |
| `GET` | `/api/uc4/audit-logs` | `ReportController.get_report_audit_logs(limit)` | `List[ReportAuditLogDTO]` |

---

## 4. Non-Functional Requirement Targets (Verified in Wave 3)
| NFR | Target | Verification Method |
| :-: | :--- | :--- |
| **NFR-01** | Checkout distance + quotation p95 `< 1.5s` (200 requests) | `tests/test_nfrs.py::test_nfr01_quotation_latency` |
| **NFR-02** | Report aggregation across `50,000` orders `< 3.0s` | `tests/test_nfrs.py::test_nfr02_report_50k_orders` |
| **NFR-03** | Atomic Order confirm + `active_orders_count` increment (rollback on failure) | `tests/test_nfrs.py::test_nfr03_atomic_rollback_fault_injection` |
| **NFR-04** | Zero raw phone / passport / street address in UC3 API responses | `tests/test_nfrs.py::test_nfr04_kitchen_pii_masking` |
| **NFR-05** | Exact `Decimal` arithmetic; `VND 0.00` reconciliation delta | `tests/test_nfrs.py::test_nfr05_exact_decimal_reconciliation` |
