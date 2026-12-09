# UML & System Models — Complete Index & Traceability (Parts 1–3)

- **Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)
- **Team**: Team A1 (Solo contributor)
- **Author**: Le Trung Hung (`522H0032`)
- **Tooling**: PlantUML (`tools/plantuml.jar` with Java headless rendering, `-DPLANTUML_LIMIT_SIZE=8192`)

---

## Part 1–2 Analysis, Governance & Corrected Design Models (`models/part2/`)

| Figure | Report Section | Title | PlantUML Source | Rendered PNG | Key Scope & Audit Corrections |
| :-: | :-: | :--- | :--- | :--- | :--- |
| **Figure 1.1** | `1.3` | SaigonBite Stakeholder & Organization Chart | [`models/part2/01_OrgChart.puml`](./part2/01_OrgChart.puml) | [`models/part2/01_OrgChart.png`](./part2/01_OrgChart.png) | Operations Manager, Hub Admins, Kitchen Staff, Shippers, Support, Local & Tourist Customers + Solo Role Mapping (`522H0032`) |
| **Figure 1.2** | `1.5` | Six-Iteration / Three-Sprint Agile Gantt Chart | [`models/part2/02_GanttChart.puml`](./part2/02_GanttChart.puml) | [`models/part2/02_GanttChart.png`](./part2/02_GanttChart.png) | Part 1 Proposal (02–08 Nov), Sprint 1/Part 2 (09–16 Nov), Sprint 2/Part 3 (17–30 Nov), Sprint 3/Final Polish (01–07 Dec 2026) — 100% completed |
| **Figure 1.3** | `1.4` | SaigonBite OFDH End-to-End Business Process Flowchart | [`models/part2/03_BusinessFlowchart.puml`](./part2/03_BusinessFlowchart.puml) | [`models/part2/03_BusinessFlowchart.png`](./part2/03_BusinessFlowchart.png) | Quotation → Haversine/Capacity Check → Voucher → DR-01/DR-02 Payment → Kitchen Confirm/Reject → Fulfilment → BI Reporting |
| **Figure 1.4** | `1.4` | Cross-Functional Swimlane Activity Diagram | [`models/part2/04_SwimlaneActivity.puml`](./part2/04_SwimlaneActivity.puml) | [`models/part2/04_SwimlaneActivity.png`](./part2/04_SwimlaneActivity.png) | 5 Swimlanes: `Administrator`, `OFDH System`, `Customer`, `Kitchen Staff`, `Operations Manager` |
| **Figure 2.1** | `2.1` | SaigonBite OFDH Use Case Diagram (Groups a–d) | [`models/part2/05_UseCaseDiagram.puml`](./part2/05_UseCaseDiagram.puml) | [`models/part2/05_UseCaseDiagram.png`](./part2/05_UseCaseDiagram.png) | `SaigonBite OFDH Platform` boundary, 4 Primary Actors + `LocalCustomer`/`ForeignTourist` generalization + `External Payment Gateway`, UC1–UC4 with `<<include>>`/`<<extend>>` |
| **Figure 2.2** | `2.2` | SaigonBite Domain Model Class Diagram (Satzinger 7th Ed.) | [`models/part2/06_DomainModel.puml`](./part2/06_DomainModel.puml) | [`models/part2/06_DomainModel.png`](./part2/06_DomainModel.png) | Generalization (`Customer`), Whole-Part Composition (`Order *-- OrderLine`, `Hub *-- KitchenCapacity`), Association Class (`HubMenuAvailability`), Audit & BI entities |
| **Figure 2.11** | `2.4` | UC3 Kitchen Order Lifecycle State Machine *(Corrected)* | [`models/part2/fig2_11_uc3_state_machine.puml`](./part2/fig2_11_uc3_state_machine.puml) | [`models/part2/fig2_11_uc3_state_machine.png`](./part2/fig2_11_uc3_state_machine.png) | Fixes A-06 (`SLA_Timeout` self-transition, never auto-rejects) & removes invalid `RefundPending` Order state (`Rejected -> Archived`) |
| **Figure 2.14** | `2.5` | UC4 ManagementReport Lifecycle State Machine *(Corrected)* | [`models/part2/fig2_14_uc4_state_machine.puml`](./part2/fig2_14_uc4_state_machine.puml) | [`models/part2/fig2_14_uc4_state_machine.png`](./part2/fig2_14_uc4_state_machine.png) | Fixes dual-bound date guard (`startDate <= endDate AND endDate <= currentDate`) & `EmptyDataset` audit log persistence |
| **Figure 3.1** | `3.1` | OOD Multilayer Sequence Diagram: UC1 Place an Order *(Corrected)* | [`models/part2/fig3_1_uc1_ood_sequence.puml`](./part2/fig3_1_uc1_ood_sequence.puml) | [`models/part2/fig3_1_uc1_ood_sequence.png`](./part2/fig3_1_uc1_ood_sequence.png) | Adds explicit `:PaymentGateway` lifeline & persists `Order`/`OrderLine`/`PaymentTransaction` for both `PendingKitchen` and `PendingPayment` (`DR-01`) |

---

## Part 3 Implementation Models (Figures 4.1 – 4.7)

| Figure | Report Section | Title | PlantUML Source | Rendered PNG | Traceability to Code & SQL |
| :-: | :-: | :--- | :--- | :--- | :--- |
| **Figure 4.1** | `4.1` | Integrated Subsystem Final Design Class Diagram (UC1–UC4 Combined) | [`models/01_IntegratedSubsystemDCD.puml`](./01_IntegratedSubsystemDCD.puml) | [`models/01_IntegratedSubsystemDCD.png`](./01_IntegratedSubsystemDCD.png) | `src/view/`, `src/api/` (incl. `uc2_routes.get_hub_controller`), `src/controller/`, `src/domain/`, `src/dao/` |
| **Figure 4.2** | `4.2` | Subsystem Architecture Package Diagram | [`models/02_PackageDiagram.puml`](./02_PackageDiagram.puml) | [`models/02_PackageDiagram.png`](./02_PackageDiagram.png) | Strict top-down layered architecture (`view → api → controller → domain/dto → dao → SQLite`) |
| **Figure 4.3** | `4.3.1` | Relational Database Entity-Relationship Diagram (11 Tables) | [`models/03_DatabaseERD.puml`](./03_DatabaseERD.puml) | [`models/03_DatabaseERD.png`](./03_DatabaseERD.png) | [`sql/02_create_tables.sql`](../sql/02_create_tables.sql) (11 tables + 5 indexes) |
| **Figure 4.4** | `4.3.2` | Modified Multilayer Sequence Diagram with Data Access: UC1 Place an Order | [`UC1_PlaceOrder/UC1_ModifiedSequence.puml`](../UC1_PlaceOrder/UC1_ModifiedSequence.puml) | [`UC1_PlaceOrder/UC1_ModifiedSequence.png`](../UC1_PlaceOrder/UC1_ModifiedSequence.png) | `OrderController`, `OrderDAO`, `VoucherDAO`, `PaymentDAO`, persist-before-gateway (`DR-01`), `selectUC1Hub()`, `retryPendingOrder()` |
| **Figure 4.5** | `4.3.2` | Modified Multilayer Sequence Diagram with Data Access: UC2 Manage Hubs & Capacity | [`UC2_ManageHubs/UC2_ModifiedSequence.puml`](../UC2_ManageHubs/UC2_ModifiedSequence.puml) | [`UC2_ManageHubs/UC2_ModifiedSequence.png`](../UC2_ManageHubs/UC2_ModifiedSequence.png) | `HubController`, `HubDAO`, `suspend_hub`/`activate_hub` (`DR-04`), `loadUC2Data()`, `startEditUC2Hub()`, `admin_audit_logs` |
| **Figure 4.6** | `4.3.2` | Modified Multilayer Sequence Diagram with Data Access: UC3 Confirm or Reject Order | [`UC3_KitchenOrder/UC3_ModifiedSequence.puml`](../UC3_KitchenOrder/UC3_ModifiedSequence.puml) | [`UC3_KitchenOrder/UC3_ModifiedSequence.png`](../UC3_KitchenOrder/UC3_ModifiedSequence.png) | `KitchenController`, `KitchenDAO`, PII masking (`NFR-04`), `BEGIN IMMEDIATE/COMMIT/ROLLBACK` (`NFR-03`), `loadUC3OrderDetails()` |
| **Figure 4.7** | `4.3.2` | Modified Multilayer Sequence Diagram with Data Access: UC4 Produce Management Reports | [`UC4_ManagementReports/UC4_ModifiedSequence.puml`](../UC4_ManagementReports/UC4_ModifiedSequence.puml) | [`UC4_ManagementReports/UC4_ModifiedSequence.png`](../UC4_ManagementReports/UC4_ModifiedSequence.png) | `ReportController`, `ReportDAO`, indexed SQL + xu scaling (`NFR-02`, `NFR-05`), `loadUC4Filters()`, E3 (`400`/`404`) & CSV/PDF export |
