# SaigonBite Culinary OS — Design System & Tokens (`v2.0`)

- **Author**: Le Trung Hung (`522H0032`) — Team A1
- **Figma File**: [`SaigonBite_OFDH_TeamA1_UI_UX`](https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH) (`fileKey: gkbqR6zUI61bO64CfhfAnH`)
- **Design System Page**: `00 · Design System & Tokens` (Node ID `0:1`, Root Frame `2:63`)
- **Variable Collection**: `SaigonBite Culinary OS Tokens` (`VariableCollectionId:2:4` — 29 Color Variables + 29 Paint Styles)

---

## 1. Multi-Persona Adaptive Color Architecture

SaigonBite OFDH adapts its visual surface across three real-world operating environments under one unified `WorkspaceSwitcher` bar:

### Persona A · Consumer Culinary Warm (`UC1` — Local & Foreign Tourist)
| Token Name | Hex | Role / Usage |
| :--- | :---: | :--- |
| `Consumer/Canvas Alabaster` | `#FAF7F2` | Warm culinary page canvas |
| `Consumer/Surface Paper` | `#FFFFFF` | Menu DishCards, Cart & Checkout drawer |
| `Consumer/Border Linen` | `#ECE7DF` | 1px soft card hairline |
| `Consumer/Primary Vermilion` | `#E54826` | Primary CTA (`Submit Order & Lock Address`) |
| `Consumer/Quiet Jade` | `#0F766E` | Quiet Kitchen (`-5%`) discount & eligible badge |
| `Consumer/Quiet Mint BG` | `#CCFBF1` | Quiet Kitchen pill & active stepper background |
| `Consumer/Brand Pho Red` | `#DC2626` | Virtual Brand badge — *Phở Sài Gòn* |
| `Consumer/Brand BanhMi Honey` | `#D97706` | Virtual Brand badge — *Bánh Mì 365* |
| `Consumer/Brand GreenBowl` | `#16A34A` | Virtual Brand badge — *GreenBowl Salad* |
| `Consumer/Text Espresso` | `#1C1917` | Primary consumer typography |
| `Consumer/Text Stone` | `#78716C` | Secondary dish descriptions & helper hints |

### Persona B · Obsidian Dark KDS (`UC3` — Kitchen Display System)
| Token Name | Hex | Role / Usage |
| :--- | :---: | :--- |
| `KDS/Canvas Obsidian` | `#0B1120` | Glare-free dark kitchen canvas (2m readability) |
| `KDS/Card Slate Elevated` | `#131C31` | Order ticket card surface |
| `KDS/Confirm Emerald` | `#10B981` | `>= 52px` atomic Confirm button (`NFR-03`) |
| `KDS/Reject Rose` | `#F43F5E` | `>= 52px` Reject trigger & modal confirmation |
| `KDS/Allergen Yellow` | `#FEF08A` | High-contrast culinary & allergy notes highlight |
| `KDS/Allergen Text` | `#713F12` | High-contrast ink on allergen sticky note |
| `KDS/SLA Cyan` | `#38BDF8` | Normal kitchen queue SLA (`< 5 min`) |
| `KDS/SLA Amber` | `#F59E0B` | Rule A-06 `SLA > 5m • ALERT ONLY (NO AUTO-REJECT)` |
| `KDS/PII Indigo` | `#818CF8` | `NFR-04 PII MASKED` security shield border & ink |

### Persona C · Executive Bento Ops & BI (`UC2` Admin & `UC4` Manager)
| Token Name | Hex | Role / Usage |
| :--- | :---: | :--- |
| `Ops/Canvas Cool Cloud` | `#F8FAFC` | Precision operational dashboard canvas |
| `Ops/Surface White` | `#FFFFFF` | Bento KPI cards, Hub cards, chart containers |
| `Ops/Border Slate` | `#E2E8F0` | 1px card & table borders |
| `Ops/Text Midnight` | `#0F172A` | Primary ops/BI headings & figures |
| `Ops/Text Muted` | `#64748B` | Captions, axis labels, archived state |
| `Ops/Load Quiet Emerald` | `#10B981` | Kitchen load `<= 30%` (5% Quiet incentive ON) |
| `Ops/Load Active Cobalt` | `#2563EB` | Kitchen load `31% – 79%` (Standard active) |
| `Ops/Load Busy Crimson` | `#E11D48` | Kitchen load `>= 80%` (Auto-blocks new orders) |
| `Ops/Status Inactive Amber` | `#D97706` | Suspended / Inactive hub state |

---

## 2. Typography Scale & Numeric Precision

| Role | Font Family | Weights / Styles (Figma) | Size | Usage |
| :--- | :--- | :--- | :---: | :--- |
| **Display / Hero** | `Plus Jakarta Sans` | `ExtraBold` (800) | `26–28px` | Page headers, branding, hero titles |
| **Section Heading** | `Plus Jakarta Sans` | `Bold` (700) | `18–20px` | Panel headers, modal titles, section headings |
| **Card Title** | `Plus Jakarta Sans` | `SemiBold` (600) / `Bold` (700) | `14–16px` | Bilingual dish titles, Hub names, KDS actions |
| **Body & Forms** | `Inter` | `Regular` (400) / `Medium` (500) / `Semi Bold` (600) | `12–14px` | Addresses, descriptions, validation messages |
| **Numbers, IDs & Geo** | `JetBrains Mono` | `Regular` (400) / `Medium` (500) / `Bold` (700) | `10–24px` | `tabular-nums` VND currency (`167,000 ₫`), Order IDs (`#1006`), GPS coordinates (`10.7725, 106.6980`), SLA timers, `Delta VND 0.00` |

---

## 3. 8pt Spatial Grid & Accessibility Targets

- **Desktop Canvas**: `1440 × 900 px` (12-column grid, `32px` outer margin, `20px` column gutter, `24px` panel padding).
- **Mobile Canvas (`UC1-Mobile`)**: `390 × 844 px` (iPhone 15 — 4-column grid, `16px` margin).
- **Spacing Scale**: `4px` (xs), `8px` (sm), `12px`, `16px` (md), `24px` (lg), `32px` (xl), `40px` (canvas outer).
- **Corner Radii**: `6px` status/brand pills, `8–10px` buttons & inputs, `12–14px` cards, `16px` modals & desktop frames, `32px` mobile viewport frame.
- **Touch & Readability Targets**:
  - UC3 KDS `CONFIRM` / `REJECT` buttons: `54px` height (`>= 52px` target) for wet-hand kitchen touchscreens.
  - UC1 Mobile sticky `Submit Order` CTA: `48px` height (`>= 44px` iOS HIG target).

---

## 4. Core Component Library (8 Reusable Figma Components)

| # | Component Name | Figma Node ID | Persona | Purpose & Behavior |
| :-: | :--- | :---: | :---: | :--- |
| 1 | `WorkspaceSwitcher` | `2:249` | All | Switches `UC1 Order`, `UC2 Hubs`, `UC3 KDS`, `UC4 BI`, `EN \| VI`, and `Reset DB` |
| 2 | `Stepper3Step` | `2:265` | UC1 | Visualizes `① Quote & Distance` → `② Voucher` → `③ Payment & Lock` |
| 3 | `DishCard` | `2:278` | UC1 | Virtual Brand accent tag, bilingual VI/EN name, VND price, `− 1 +` stepper / `Out of Stock` |
| 4 | `SegmentedLoadMeter` | `2:287` | UC2 | 20-slot visual capacity bar with `30% Quiet` and `80% Busy` threshold markers |
| 5 | `KDSTicketCard` | `2:313` | UC3 | Dark `#131C31` ticket with `#1006`, `SLA > 5m • ALERT ONLY`, `#FEF08A` allergen note, `>=52px` buttons |
| 6 | `PIIShield` | `2:327` | UC3 | `NFR-04` indigo badge displaying masked phone (`090****766` live / `0909***766` mockup) & passport (`SG****23`) |
| 7 | `KPICard` | `2:330` | UC4 | Bento metric card with accent stripe and `JetBrains Mono` `tabular-nums` value |
| 8 | `AlertToast` | `2:334` | All | Unified validation banner for `OUT_OF_RADIUS`, `HUB_OVERLOADED`, `ACTIVE_ORDERS_EXIST`, `INVALID_DATE_RANGE` |
