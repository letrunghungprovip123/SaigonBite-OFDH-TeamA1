# SaigonBite OFDH — Figma Design Kit (`v2.0` Baseline) & Storefront `v3.1` Reference

- **Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)
- **Author**: Le Trung Hung (`522H0032`) — Team A1
- **Design System**: *SaigonBite Culinary OS* — Figma Baseline `v2.0` (Warm Coral `#E54826`) → Live Production Storefront `v3.1` (Fresh Saigon Emerald `#00B14F`, Multi-Persona Adaptive UI/UX)
- **Figma File Key**: `gkbqR6zUI61bO64CfhfAnH`
- **Design File URL**: https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH
- **Interactive Prototype URL**: https://www.figma.com/proto/gkbqR6zUI61bO64CfhfAnH?page-id=2%3A3&node-id=3-3&starting-point-node-id=3%3A3

> **v2.0 → v3.1 UI Iteration Note**: The interactive Figma file (`gkbqR6zUI61bO64CfhfAnH`) establishes the baseline **v2.0 Warm Coral (`#E54826`)** visual design system and complete 4-stage design progression (`Sketch → Wireframe → Mockup → Prototype`, built cleanly across Figma Starter Tier's 3-page limit using Sections and Auto Layout plus the visual `SSD-to-UI Map`). During Sprint 2 implementation, the live production storefront (`src/view/`) iterated to **Fresh Saigon Emerald (`#00B14F`, Storefront `v3.1`)** — reserving crimson (`#E11D48`) strictly for semantic Busy/Error states — and introduced **1-Click Role-Based Staff Sign-In** (`Administrator`, `Kitchen Staff — Hub Q1`, `Operations Manager`) while maintaining **100% functional parity across all 15 SSD operations (`UC1–UC4`)**.

---

## 1. File Structure (3 Pages, 4 Sections, 19 Top-Level Frames)

| Page | Page Node ID | Section / Area | Node ID | Frame Name & Purpose |
| :--- | :---: | :--- | :---: | :--- |
| **`00 · Design System & Tokens`** | `0:1` | Design System Canvas | `2:63` | 29 Color Variables/Paint Styles (3 Personas), Typography Scale (`Plus Jakarta Sans`, `Inter`, `JetBrains Mono`), 8pt Grid, and 8 Reusable Components (`WorkspaceSwitcher`, `Stepper3Step`, `DishCard`, `SegmentedLoadMeter`, `KDSTicketCard`, `PIIShield`, `KPICard`, `AlertToast`) |
| **`01 · Sketch → Wireframe`** | `2:2` | `Sketches (Lo-Fi)` | `2:337` | `2:338` Lo-Fi Sketch 01 · UC1 Customer Ordering |
| **`01 · Sketch → Wireframe`** | `2:2` | `Sketches (Lo-Fi)` | `2:337` | `2:349` Lo-Fi Sketch 02 · UC2 Admin Hub & Capacity |
| **`01 · Sketch → Wireframe`** | `2:2` | `Sketches (Lo-Fi)` | `2:337` | `2:360` Lo-Fi Sketch 03 · UC3 Dark Kitchen KDS |
| **`01 · Sketch → Wireframe`** | `2:2` | `Sketches (Lo-Fi)` | `2:337` | `2:371` Lo-Fi Sketch 04 · UC4 Manager Executive BI |
| **`01 · Sketch → Wireframe`** | `2:2` | `Wireframes (Mid-Fi 1440x900)` | `2:382` | `2:383` WF-UC1 · Customer Ordering (SSD badges ①②③④) |
| **`01 · Sketch → Wireframe`** | `2:2` | `Wireframes (Mid-Fi 1440x900)` | `2:382` | `2:417` WF-UC2 · Admin Hub & Capacity Console (SSD badges ①②③④) |
| **`01 · Sketch → Wireframe`** | `2:2` | `Wireframes (Mid-Fi 1440x900)` | `2:382` | `2:451` WF-UC3 · Dark Kitchen Display System (SSD badges ①②③④) |
| **`01 · Sketch → Wireframe`** | `2:2` | `Wireframes (Mid-Fi 1440x900)` | `2:382` | `2:485` WF-UC4 · Manager Executive BI Dashboard (SSD badges ①②③④) |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `3:3` **UC1-A** · Customer Ordering — Quiet Hub (-5%) & EN/VI *(Prototype Entry)* |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `3:122` **UC1-B** · Customer Ordering — Error Recovery (`Out of Radius` / `Busy`) |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `3:183` **UC1-C** · Customer Ordering — PendingPayment 10m Retry & Receipt |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `3:239` **UC1-Mobile** · Consumer Checkout (`390×844` iPhone 15 Tourist Flow) |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `3:273` **UC2-A** · Admin Hub & Capacity Console (Segmented Load Meter) |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `3:431` **UC2-B** · Admin Archive Guard Modal (`ACTIVE_ORDERS_EXIST`) |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `5:2` **UC3-A** · Kitchen Display System (Obsidian Dark KDS + Masked PII) |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `5:73` **UC3-B** · Kitchen Reject Modal (`RefundPending`) & Fulfilment Bar |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `5:91` **UC4-A** · Manager Executive BI Dashboard (`Delta VND 0.00`) |
| **`02 · Mockups & Prototype`** | `2:3` | `High-Fi Mockups (10 Screens)` | `3:2` | `5:172` **UC4-B** · Manager Report — `EmptyDataset` & `INVALID_DATE_RANGE` |
| **`02 · Mockups & Prototype`** | `2:3` | `SSD-to-UI Map` | `5:209` | `5:210` Visual 15-Row Traceability Matrix Card (`UC1–UC4`) |

---

## 2. Exported PNG Previews (For Report Section 4.3.3 & Final Video)

- Lo-Fi Sketch (UC1): [`01_UC1_LoFi_Sketch.png`](./screenshots/01_UC1_LoFi_Sketch.png)
- Mid-Fi Wireframe (UC1): [`02_UC1_MidFi_Wireframe.png`](./screenshots/02_UC1_MidFi_Wireframe.png)
- High-Fi Mockup (UC1-A Consumer Warm): [`03_UC1A_HighFi_Consumer.png`](./screenshots/03_UC1A_HighFi_Consumer.png)
- High-Fi Mockup (UC3-A Obsidian Dark KDS): [`04_UC3A_HighFi_DarkKDS.png`](./screenshots/04_UC3A_HighFi_DarkKDS.png)
- High-Fi Mockup (UC4-A Executive BI): [`05_UC4A_HighFi_ExecutiveBI.png`](./screenshots/05_UC4A_HighFi_ExecutiveBI.png)

Related UI Docs: [`DESIGN_SYSTEM.md`](./DESIGN_SYSTEM.md) · [`SSD_TO_UI_MAPPING.md`](./SSD_TO_UI_MAPPING.md)
