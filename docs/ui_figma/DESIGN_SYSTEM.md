# SaigonBite Culinary OS — Design System & Tokens (`v3.1` · Fresh Saigon Emerald)

- **Author**: Le Trung Hung (`522H0032`) — Team A1
- **Figma File**: [`SaigonBite_OFDH_TeamA1_UI_UX`](https://www.figma.com/design/gkbqR6zUI61bO64CfhfAnH) (`fileKey: gkbqR6zUI61bO64CfhfAnH`)
- **Design System Page**: `00 · Design System & Tokens` (Node ID `0:1`, Root Frame `2:63`)
- **Variable Collection**: `SaigonBite Culinary OS Tokens` (`VariableCollectionId:2:4` — 29 Color Variables + 29 Paint Styles)
- **Live Web UI Alignment**: Storefront `v3.1` (Fresh Saigon Emerald `#00B14F`, Location Modal + Food-First Grid + Sticky Bag), Role-Based 1-Click Staff Sign-In (`Administrator`, `Kitchen Staff`, `Operations Manager`), Staff Portal (`#portal`), and Hidden Demo & QA Drawer (`Ctrl+Shift+D`).

---

## 1. Multi-Persona Adaptive Color Architecture

SaigonBite OFDH adapts its visual surface across three operating environments — **Customer Storefront v3.1 (`consumer`)**, **Obsidian Dark KDS (`kds`)**, and **Executive Bento Ops & BI (`ops`)** — gated cleanly between public ordering and the authenticated Staff Portal:

### Persona A · Customer Storefront v3.1 — Fresh Saigon Emerald (`UC1` — Local & Foreign Tourist)
| Token Name | Hex | Role / Usage |
| :--- | :---: | :--- |
| `Consumer/Canvas Mint-White` | `#F7FAF8` | Fresh Saigon Emerald storefront page canvas *(replaces legacy `#FAF7F2`)* |
| `Consumer/Surface Paper` | `#FFFFFF` | DishCards, Location Modal, Sticky Bag & Checkout drawer |
| `Consumer/Border Mint-Slate` | `#E2EAE5` | 1px soft card & input hairline *(legacy fallback `#ECE7DF`)* |
| `Consumer/Primary Emerald` | `#00B14F` | Primary brand mark, CTA (`Review Total & Checkout` / `Place Order`), `+` stepper, active cart outline *(replaces legacy `#E54826`)* |
| `Consumer/Primary Emerald Hover` | `#009944` | Hover/pressed state on primary emerald CTAs & brand gradient *(replaces legacy `#C93818`)* |
| `Consumer/Emerald Soft BG` | `#E6F9EE` | Active payment selector, selected hub highlight, promo & emerald chips *(replaces legacy `#FFF1ED`)* |
| `Consumer/Quiet Jade` | `#0F766E` | Quiet Kitchen (`-5%`) off-peak discount & eligible map badge |
| `Consumer/Quiet Mint BG` | `#CCFBF1` | Quiet Kitchen pill & eligible radius badge background |
| `Consumer/Brand Pho Red` | `#DC2626` | Virtual Brand badge — *Phở Sài Gòn* |
| `Consumer/Brand BanhMi Honey` | `#D97706` | Virtual Brand badge — *Bánh Mì 365* |
| `Consumer/Brand GreenBowl` | `#16A34A` | Virtual Brand badge — *GreenBowl Salad* |
| `Consumer/Text Espresso` | `#1C1917` | Primary storefront typography |
| `Consumer/Text Stone` | `#78716C` | Secondary dish descriptions, distance meta & helper hints |
| `Semantic/Busy & Error Crimson` | `#E11D48` | **Strictly semantic** Busy (`>= 80%`), `OUT_OF_RADIUS`, `HUB_OVERLOADED`, & validation error states |

### Persona B · Obsidian Dark KDS (`UC3` — Kitchen Staff / Kitchen Display System)
| Token Name | Hex | Role / Usage |
| :--- | :---: | :--- |
| `KDS/Canvas Obsidian` | `#0B1120` | Glare-free dark kitchen canvas (2m readability) |
| `KDS/Card Slate Elevated` | `#131C31` | Order ticket card surface |
| `KDS/Confirm Emerald` | `#10B981` | `46px` live CSS / `54px` Figma target atomic Confirm button (`NFR-03`) & `Mark Delivered` |
| `KDS/Reject Rose` | `#F43F5E` | `46px` live CSS / `54px` Figma target Reject trigger & `Mark Delivery Failed` |
| `KDS/Allergen Yellow` | `#FEF08A` | High-contrast culinary & allergy notes highlight |
| `KDS/Allergen Text` | `#713F12` | High-contrast ink on allergen note chip |
| `KDS/SLA Cyan` | `#38BDF8` | Normal kitchen queue SLA (`< 5 min`) & active filter pill |
| `KDS/SLA Amber` | `#F59E0B` | Rule A-06 `SLA > 5m • ALERT ONLY (NO AUTO-REJECT)` |
| `KDS/PII Indigo` | `#818CF8` | `NFR-04` Privacy Protected shield border & ink |

### Persona C · Executive Bento Ops & BI (`UC2` Administrator & `UC4` Operations Manager)
| Token Name | Hex | Role / Usage |
| :--- | :---: | :--- |
| `Ops/Canvas Cool Cloud` | `#F8FAFC` | Precision operational dashboard & Staff Sign-In card surface |
| `Ops/Surface White` | `#FFFFFF` | Bento KPI cards, Hub cards, chart containers |
| `Ops/Border Slate` | `#E2E8F0` | 1px card & table borders |
| `Ops/Text Midnight` | `#0F172A` | Primary ops/BI headings, Portal header (`#portal-header`) & KPI figures |
| `Ops/Text Muted` | `#64748B` | Captions, axis labels, archived state |
| `Ops/Load Quiet Emerald` | `#10B981` | Kitchen load `<= 30%` (`5%` Quiet incentive ON) |
| `Ops/Load Active Cobalt` | `#2563EB` | Kitchen load `31% – 79%` (Standard active & Portal tab active accent) |
| `Ops/Load Busy Crimson` | `#E11D48` | Kitchen load `>= 80%` (Auto-blocks new orders; strictly semantic Busy/Error) |
| `Ops/Status Inactive Amber` | `#D97706` | Suspended / Inactive hub state |

---

## 2. Typography Scale & Numeric Precision

| Role | Font Family | Weights / Styles (Figma) | Size | Usage |
| :--- | :--- | :--- | :---: | :--- |
| **Display / Hero** | `Plus Jakarta Sans` | `ExtraBold` (800) | `26–28px` | Hero headline, Storefront branding, Portal section headers |
| **Section Heading** | `Plus Jakarta Sans` | `Bold` (700) | `18–20px` | Location Modal, Bag header, Staff Sign-In modal, panel titles |
| **Card Title** | `Plus Jakarta Sans` | `SemiBold` (600) / `Bold` (700) | `14–16px` | Bilingual dish titles (`15px`), Hub names, KDS ticket headers |
| **Body & Forms** | `Inter` | `Regular` (400) / `Medium` (500) / `Semi Bold` (600) | `12–14px` | Addresses, dish descriptions, role cards, validation messages |
| **Numbers, IDs & Geo** | `JetBrains Mono` | `Regular` (400) / `Medium` (500) / `Bold` (700) | `10–24px` | `tabular-nums` VND currency (`167,000 VND`), masked Order IDs (`SB-••`), GPS coordinates (`10.7745, 106.7035`), SLA timers, `VND 0.00` delta |

---

## 3. 8pt Spatial Grid & Accessibility Targets

- **Desktop Canvas**: `1440 × 900 px` (12-column grid — `8 cols` Food-first menu grid + `4 cols` sticky Bag on Storefront; `32px` outer margin, `20px` column gutter, `24px` panel padding).
- **Mobile Canvas (`UC1-Mobile`)**: `390 × 844 px` (iPhone 15 — 4-column grid, `16px` margin).
- **Spacing Scale**: `4px` (xs), `8px` (sm), `12px`, `16px` (md), `24px` (lg), `32px` (xl), `40px` (canvas outer).
- **Corner Radii**: `6px` status/brand pills, `8–10px` buttons & inputs, `12–16px` dish/bento cards (`1.1rem`), `16–20px` modals & hero banner, `9999px` full pill filters/location triggers.
- **Touch & Readability Targets**:
  - UC3 KDS `Confirm Order` / `Reject Order` buttons: `46px` min-height in live CSS (`min-height: 46px` in `src/view/styles.css`) / `54px` Figma target for wet-hand kitchen touchscreens.
  - UC1 Mobile sticky `Submit Order` / `Place Order` CTA: `48px` height (`>= 44px` iOS HIG target).

---

## 4. Application Shell Architecture (`Storefront v3.1` + `1-Click Staff Sign-In` + `Demo Drawer`)

### Mode 1 · Customer Storefront v3.1 (`/`)
1. **Sticky Emerald Storefront Header (`#storefront-header`)**: Brand mark (`SaigonBite` in `#00B14F`), clickable **Delivery Location & Kitchen Pill** (`#btn-open-location-modal` showing address, Hub name, and `-5%` quiet chip), live bilingual **Menu Search** (`#menu-search-input`), `VI | EN` switcher, conditional **Pending Payment** recovery pill (`#btn-toggle-pending-drawer`), and **Cart/Bag Badge** (`#btn-scroll-cart`).
2. **Location & Kitchen Picker Modal (`#location-modal`)**: Combines selectable HCMC Hub cards (live distance, `active/max` order ratio, `-5%` / `Busy` / `Closed` state) with an interactive Leaflet OpenStreetMap (`10 km` radius ring, `Ben Thanh Market (Q1)` & `Landmark 81 (Binh Thanh)` quick spots, draggable pin) and synced address/district inputs.
3. **Food-First Grid (`#uc1-menu-grid`)**: Compact Hero banner (`hero_saigonbite.webp`), Virtual Brand filter pills (`All Kitchens`, *Phở Sài Gòn*, *Bánh Mì 365*, *GreenBowl Salad*), and 2-column `aspect-[4/3]` food-photography dish cards (`item_1.webp`–`item_9.webp`) with inline `− qty +` steppers and `Sold Out` overlay.
4. **Sticky Bag & Checkout (`#bag-panel`)**: Selected kitchen strip (`Change` trigger), brand-grouped cart items with expandable per-item kitchen notes, `Review Total & Checkout` quotation breakdown (`-5%` Off-Peak + `SAIGON10` / `TOURIST20` chips), `Local Resident` vs. `Tourist / Hotel` selector, `Cash on Delivery` vs. `Online Payment` (`VNPAY`/`MOMO` or `VISA`/`MASTERCARD`), `Place Order` CTA, `#pending-payment-modal` (10-minute retry window), and `#receipt-modal` (4-step tracking timeline).

### Mode 2 · Role-Based 1-Click Staff Sign-In & Staff Portal (`#portal`)
- Entry from subtle storefront footer (`Partner & Staff Portal →`, `#btn-open-portal`) or hash URLs (`#portal`, `#portal/kitchen`, `#portal/analytics`).
- **1-Click Staff Sign-In Gate**: Presents three role-based 1-click sign-in cards mapped directly to SaigonBite's internal SRS actors:
  1. **`Administrator`** → opens **Hub Operations** (`UC2`, Bento Ops): Hub CRUD, 20-segment `SegmentedLoadMeter` (`30%` Quiet / `80%` Busy), Suspend/Activate, Soft-Archive guard, and Activity Audit Log.
  2. **`Kitchen Staff`** → opens **Kitchen Display** (`UC3`, Obsidian Dark KDS): incoming queue, `PIIShield` masked inspector (`090****766`, `SG****23`), A-06 `> 5m` alert, atomic Confirm/Reject/Fulfilment/Archive.
  3. **`Operations Manager`** → opens **Analytics** (`UC4`, Executive BI): NFR-02/05 reconciled KPIs (`VND 0.00` variance), Chart.js charts, Hub Performance Breakdown, and CSV/PDF export.
- **Staff Portal Header (`#portal-header`)**: `#0F172A` top bar with `← Back to Storefront` (return to customer view), `SaigonBite Operations`, role-scoped workspace tab + `Switch Role` & `Sign Out` controls (enforcing strict RBAC view isolation per persona), active staff role badge (`ADMIN-522H0032` / `KDS-HUB1` / `MGR-OPS`), and `VI | EN` toggle.

### Mode 3 · Hidden Demo & QA Drawer (`Ctrl+Shift+D`, `#demo-drawer`)
- Closed by default on initial load; toggled via **`Ctrl+Shift+D`** or the subtle footer `Demo Tools` link.
- Contains Quick View Switcher (Storefront / Hub Operations / Kitchen Display / Analytics), UC1 Edge-Case Triggers (Cu Chi `> 25 km` Out-of-Radius, Busy Hub Q7 `16/20`, Expired Promo `OLD2025`), Online Gateway Simulator (`APPROVED` / `DECLINED` + 10m timeout simulation), Swagger `/docs` shortcut, and `Reset Demo DB` (`POST /api/demo/reset`).

---

## 5. Core Component Library (8 Reusable Figma Components)

| # | Component Name | Figma Node ID | Persona | Purpose & Behavior |
| :-: | :--- | :---: | :---: | :--- |
| 1 | `WorkspaceSwitcher` | `2:249` | All | Maps across Storefront v3.1 (`UC1`), Staff Sign-In & Portal (`UC2` / `UC3` / `UC4`), `VI \| EN`, and `Reset DB` (`Ctrl+Shift+D` Drawer) |
| 2 | `Stepper3Step` | `2:265` | UC1 | Visualizes checkout stages (`① Quote & Distance` → `② Promo/Voucher` → `③ Payment & Lock`) inside Bag & Receipt timeline |
| 3 | `DishCard` | `2:278` | UC1 | Food-first `4:3` photo card with Virtual Brand pill, bilingual VI/EN name, VND price, `#00B14F` `− 1 +` stepper / `Sold Out` guard |
| 4 | `SegmentedLoadMeter` | `2:287` | UC2 | 20-slot visual capacity bar with `30% Quiet` and `80% Busy` (`#E11D48`) threshold markers |
| 5 | `KDSTicketCard` | `2:313` | UC3 | Dark `#131C31` ticket with `#1006`, `SLA > 5m` alert, `#FEF08A` allergen note, `46px` live CSS / `54px` Figma target Emerald/Rose buttons |
| 6 | `PIIShield` | `2:327` | UC3 | `NFR-04` indigo badge displaying masked phone (`090****766` live / `0909***766` mockup) & passport (`SG****23`) |
| 7 | `KPICard` | `2:330` | UC4 | Bento metric card with accent stripe and `JetBrains Mono` `tabular-nums` value |
| 8 | `AlertToast` | `2:334` | All | Unified validation banner/toast for `OUT_OF_RADIUS`, `HUB_OVERLOADED`, `ACTIVE_ORDERS_EXIST`, `INVALID_DATE_RANGE` (`#E11D48` semantic error) |
