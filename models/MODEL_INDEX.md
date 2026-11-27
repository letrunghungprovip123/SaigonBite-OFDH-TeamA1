# Section IV UML Implementation Models — Index & Traceability

- **Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)
- **Team**: Team A1 (Solo contributor)
- **Author**: Le Trung Hung (`522H0032`)
- **Tooling**: PlantUML (`tools/plantuml.jar` with Java 19 headless rendering)

---

## Inventory of Implementation Diagrams (Figures 4.1 – 4.7)

| Figure | Report Section | Title | PlantUML Source | Rendered PNG | Traceability to Code & SQL |
| :-: | :-: | :--- | :--- | :--- | :--- |
| **Figure 4.1** | `4.1` | Integrated Subsystem Final Design Class Diagram (UC1–UC4 Combined) | [`models/01_IntegratedSubsystemDCD.puml`](./01_IntegratedSubsystemDCD.puml) | [`models/01_IntegratedSubsystemDCD.png`](./01_IntegratedSubsystemDCD.png) | `src/view/`, `src/api/`, `src/controller/`, `src/domain/`, `src/dao/` |
| **Figure 4.2** | `4.2` | Subsystem Architecture Package Diagram | [`models/02_PackageDiagram.puml`](./02_PackageDiagram.puml) | [`models/02_PackageDiagram.png`](./02_PackageDiagram.png) | Strict top-down layered architecture (`view → api → controller → domain/dto → dao → SQLite`) |
| **Figure 4.3** | `4.3.1` | Relational Database Entity-Relationship Diagram (11 Tables) | [`models/03_DatabaseERD.puml`](./03_DatabaseERD.puml) | [`models/03_DatabaseERD.png`](./03_DatabaseERD.png) | [`sql/02_create_tables.sql`](../sql/02_create_tables.sql) (11 tables + 5 indexes) |
| **Figure 4.4** | `4.3.2` | Modified Multilayer Sequence Diagram with Data Access: UC1 Place an Order | [`UC1_PlaceOrder/UC1_ModifiedSequence.puml`](../UC1_PlaceOrder/UC1_ModifiedSequence.puml) | [`UC1_PlaceOrder/UC1_ModifiedSequence.png`](../UC1_PlaceOrder/UC1_ModifiedSequence.png) | `OrderController`, `OrderDAO`, `VoucherDAO`, `PaymentDAO`, persist-before-gateway (`DR-01`) |
| **Figure 4.5** | `4.3.2` | Modified Multilayer Sequence Diagram with Data Access: UC2 Manage Hubs & Capacity | [`UC2_ManageHubs/UC2_ModifiedSequence.puml`](../UC2_ManageHubs/UC2_ModifiedSequence.puml) | [`UC2_ManageHubs/UC2_ModifiedSequence.png`](../UC2_ManageHubs/UC2_ModifiedSequence.png) | `HubController`, `HubDAO`, `suspend_hub`/`activate_hub` (`DR-04`), `admin_audit_logs` |
| **Figure 4.6** | `4.3.2` | Modified Multilayer Sequence Diagram with Data Access: UC3 Confirm or Reject Order | [`UC3_KitchenOrder/UC3_ModifiedSequence.puml`](../UC3_KitchenOrder/UC3_ModifiedSequence.puml) | [`UC3_KitchenOrder/UC3_ModifiedSequence.png`](../UC3_KitchenOrder/UC3_ModifiedSequence.png) | `KitchenController`, `KitchenDAO`, PII masking (`NFR-04`), `BEGIN IMMEDIATE/COMMIT/ROLLBACK` (`NFR-03`) |
| **Figure 4.7** | `4.3.2` | Modified Multilayer Sequence Diagram with Data Access: UC4 Produce Management Reports | [`UC4_ManagementReports/UC4_ModifiedSequence.puml`](../UC4_ManagementReports/UC4_ModifiedSequence.puml) | [`UC4_ManagementReports/UC4_ModifiedSequence.png`](../UC4_ManagementReports/UC4_ModifiedSequence.png) | `ReportController`, `ReportDAO`, indexed SQL + xu scaling (`NFR-02`, `NFR-05`), CSV/PDF export |
