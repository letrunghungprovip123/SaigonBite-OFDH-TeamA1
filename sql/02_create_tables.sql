-- ============================================================================
-- SaigonBite — Online Food Delivery Hub Platform (OFDH)
-- File: sql/02_create_tables.sql
-- Author: Le Trung Hung (522H0032) — Team A1
-- Purpose: Relational DDL mapping all persistent domain classes (Section 4.3.1 & 4.3.4)
--          Exact decimal columns (NUMERIC(12,2)) enforce NFR-05 (VND 0.00 tolerance).
--          Composite indexes enforce NFR-02 (< 3.0s across 50,000 historical orders).
-- ============================================================================

PRAGMA foreign_keys = ON;

-- ----------------------------------------------------------------------------
-- 1. HUBS (UC2 Admin CRUD; referenced by UC1, UC3, UC4)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS hubs (
    hub_id            INTEGER PRIMARY KEY AUTOINCREMENT,
    hub_name          VARCHAR(120) NOT NULL UNIQUE,
    district          VARCHAR(80)  NOT NULL,
    address           VARCHAR(255) NOT NULL,
    latitude          REAL         NOT NULL,
    longitude         REAL         NOT NULL,
    max_radius_km     REAL         NOT NULL DEFAULT 10.0 CHECK (max_radius_km > 0),
    operating_status  VARCHAR(20)  NOT NULL DEFAULT 'Active'
                      CHECK (operating_status IN ('Active', 'Busy', 'Inactive', 'Archived')),
    is_archived       INTEGER      NOT NULL DEFAULT 0 CHECK (is_archived IN (0, 1)),
    archive_reason    VARCHAR(255),
    updated_at        TEXT         NOT NULL
);

-- ----------------------------------------------------------------------------
-- 2. KITCHEN_CAPACITY (1:1 Composition owned by Hub)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS kitchen_capacity (
    capacity_id           INTEGER PRIMARY KEY AUTOINCREMENT,
    hub_id                INTEGER NOT NULL UNIQUE,
    max_concurrent_orders INTEGER NOT NULL DEFAULT 20 CHECK (max_concurrent_orders > 0),
    busy_threshold        INTEGER NOT NULL DEFAULT 16 CHECK (busy_threshold > 0),
    active_orders_count   INTEGER NOT NULL DEFAULT 0  CHECK (active_orders_count >= 0),
    quiet_incentive_rate  REAL    NOT NULL DEFAULT 0.05 CHECK (quiet_incentive_rate >= 0.0 AND quiet_incentive_rate <= 0.5),
    CHECK (busy_threshold <= max_concurrent_orders),
    FOREIGN KEY (hub_id) REFERENCES hubs(hub_id) ON DELETE RESTRICT
);

-- ----------------------------------------------------------------------------
-- 3. VIRTUAL_BRANDS (Reference catalogue data)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS virtual_brands (
    brand_id        INTEGER PRIMARY KEY AUTOINCREMENT,
    brand_name_vi   VARCHAR(100) NOT NULL UNIQUE,
    brand_name_en   VARCHAR(100) NOT NULL,
    cuisine_tag     VARCHAR(60)  NOT NULL
);

-- ----------------------------------------------------------------------------
-- 4. MENU_ITEMS (Composition owned by VirtualBrand; bilingual VI/EN)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS menu_items (
    menu_item_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    brand_id        INTEGER       NOT NULL,
    item_name_vi    VARCHAR(140)  NOT NULL,
    item_name_en    VARCHAR(140)  NOT NULL,
    description_vi  VARCHAR(255)  NOT NULL DEFAULT '',
    description_en  VARCHAR(255)  NOT NULL DEFAULT '',
    unit_price      NUMERIC(12,2) NOT NULL CHECK (unit_price > 0),
    FOREIGN KEY (brand_id) REFERENCES virtual_brands(brand_id) ON DELETE RESTRICT
);

-- ----------------------------------------------------------------------------
-- 5. HUB_MENU_AVAILABILITY (Per-hub stock status referenced by UC1)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS hub_menu_availability (
    hub_id          INTEGER NOT NULL,
    menu_item_id    INTEGER NOT NULL,
    is_available    INTEGER NOT NULL DEFAULT 1 CHECK (is_available IN (0, 1)),
    PRIMARY KEY (hub_id, menu_item_id),
    FOREIGN KEY (hub_id) REFERENCES hubs(hub_id) ON DELETE CASCADE,
    FOREIGN KEY (menu_item_id) REFERENCES menu_items(menu_item_id) ON DELETE CASCADE
);

-- ----------------------------------------------------------------------------
-- 6. VOUCHERS (Reference promotional data; max 1 per order in UC1)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS vouchers (
    voucher_code    VARCHAR(40)   PRIMARY KEY,
    discount_amount NUMERIC(12,2) NOT NULL CHECK (discount_amount > 0),
    min_order_value NUMERIC(12,2) NOT NULL DEFAULT 0 CHECK (min_order_value >= 0),
    expiry_date     TEXT          NOT NULL,
    is_archived     INTEGER       NOT NULL DEFAULT 0 CHECK (is_archived IN (0, 1))
);

-- ----------------------------------------------------------------------------
-- 7. ORDERS (Core operational aggregate across UC1, UC3, UC4)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS orders (
    order_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id       INTEGER       NOT NULL,
    customer_type     VARCHAR(20)   NOT NULL CHECK (customer_type IN ('LOCAL', 'TOURIST')),
    customer_name     VARCHAR(120)  NOT NULL,
    customer_phone    VARCHAR(30),
    customer_passport VARCHAR(40),
    hotel_name        VARCHAR(120),
    room_number       VARCHAR(30),
    hub_id            INTEGER       NOT NULL,
    delivery_address  VARCHAR(255)  NOT NULL,
    delivery_district VARCHAR(80)   NOT NULL DEFAULT 'District 1',
    delivery_lat      REAL          NOT NULL,
    delivery_lng      REAL          NOT NULL,
    is_address_locked INTEGER       NOT NULL DEFAULT 0 CHECK (is_address_locked IN (0, 1)),
    distance_km       REAL          NOT NULL CHECK (distance_km >= 0),
    subtotal_amount   NUMERIC(12,2) NOT NULL CHECK (subtotal_amount >= 0),
    delivery_fee      NUMERIC(12,2) NOT NULL CHECK (delivery_fee >= 0),
    quiet_discount    NUMERIC(12,2) NOT NULL DEFAULT 0 CHECK (quiet_discount >= 0),
    voucher_code      VARCHAR(40),
    voucher_discount  NUMERIC(12,2) NOT NULL DEFAULT 0 CHECK (voucher_discount >= 0),
    discount_amount   NUMERIC(12,2) NOT NULL DEFAULT 0 CHECK (discount_amount >= 0),
    final_total       NUMERIC(12,2) NOT NULL CHECK (final_total >= 0),
    payment_method    VARCHAR(20)   NOT NULL CHECK (payment_method IN ('COD', 'ONLINE')),
    payment_channel   VARCHAR(40)   NOT NULL DEFAULT 'CASH',
    payment_status    VARCHAR(25)   NOT NULL DEFAULT 'Pending'
                      CHECK (payment_status IN ('Pending', 'Confirmed', 'Failed', 'RefundPending')),
    order_status      VARCHAR(25)   NOT NULL
                      CHECK (order_status IN (
                          'Quoted', 'PendingPayment', 'PendingKitchen', 'Preparing',
                          'ReadyForPickup', 'Dispatched', 'Delivered',
                          'Rejected', 'Cancelled', 'DeliveryFailed', 'Archived'
                      )),
    rejection_reason  VARCHAR(255),
    created_at        TEXT          NOT NULL,
    confirmed_at      TEXT,
    rejected_at       TEXT,
    delivered_at      TEXT,
    is_archived       INTEGER       NOT NULL DEFAULT 0 CHECK (is_archived IN (0, 1)),
    FOREIGN KEY (hub_id) REFERENCES hubs(hub_id) ON DELETE RESTRICT,
    FOREIGN KEY (voucher_code) REFERENCES vouchers(voucher_code) ON DELETE RESTRICT
);

-- ----------------------------------------------------------------------------
-- 8. ORDER_LINES (Association class Order <-> MenuItem)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS order_lines (
    order_line_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id        INTEGER       NOT NULL,
    menu_item_id    INTEGER       NOT NULL,
    item_name       VARCHAR(140)  NOT NULL,
    quantity        INTEGER       NOT NULL CHECK (quantity > 0),
    unit_price      NUMERIC(12,2) NOT NULL CHECK (unit_price > 0),
    line_total      NUMERIC(12,2) NOT NULL CHECK (line_total >= 0),
    item_notes      VARCHAR(255)  NOT NULL DEFAULT '',
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (menu_item_id) REFERENCES menu_items(menu_item_id) ON DELETE RESTRICT
);

-- ----------------------------------------------------------------------------
-- 9. PAYMENT_TRANSACTIONS (Closes Part 2 Section 2.3.5 persistence gap)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS payment_transactions (
    transaction_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id        INTEGER       NOT NULL,
    payment_method  VARCHAR(20)   NOT NULL CHECK (payment_method IN ('COD', 'ONLINE')),
    payment_channel VARCHAR(40)   NOT NULL,
    amount          NUMERIC(12,2) NOT NULL CHECK (amount >= 0),
    gateway_ref     VARCHAR(80),
    payment_status  VARCHAR(25)   NOT NULL
                    CHECK (payment_status IN ('Pending', 'Confirmed', 'Failed', 'RefundPending')),
    retry_deadline  TEXT,
    created_at      TEXT          NOT NULL,
    updated_at      TEXT          NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE
);

-- ----------------------------------------------------------------------------
-- 10. REPORT_AUDIT_LOGS (UC4 execution audit trail)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS report_audit_logs (
    report_id                 VARCHAR(40)   PRIMARY KEY,
    report_type               VARCHAR(40)   NOT NULL,
    start_date                TEXT          NOT NULL,
    end_date                  TEXT          NOT NULL,
    hub_filter_id             INTEGER,
    report_state              VARCHAR(30)   NOT NULL
                              CHECK (report_state IN ('Rendered', 'EmptyDataset', 'Exported')),
    total_delivered_orders    INTEGER       NOT NULL DEFAULT 0,
    gross_sales_amount        NUMERIC(12,2) NOT NULL DEFAULT 0,
    net_sales_amount          NUMERIC(12,2) NOT NULL DEFAULT 0,
    acceptance_rate_pct       REAL          NOT NULL DEFAULT 0,
    peak_utilization_pct      REAL          NOT NULL DEFAULT 0,
    delivery_success_rate_pct REAL          NOT NULL DEFAULT 0,
    generated_at              TEXT          NOT NULL,
    FOREIGN KEY (hub_filter_id) REFERENCES hubs(hub_id) ON DELETE RESTRICT
);

-- ----------------------------------------------------------------------------
-- 11. ADMIN_AUDIT_LOGS (UC2 administrative change trail)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS admin_audit_logs (
    audit_id        INTEGER PRIMARY KEY AUTOINCREMENT,
    hub_id          INTEGER      NOT NULL,
    action          VARCHAR(40)  NOT NULL,
    actor_id        VARCHAR(40)  NOT NULL DEFAULT 'ADMIN-522H0032',
    details         VARCHAR(255) NOT NULL,
    created_at      TEXT         NOT NULL,
    FOREIGN KEY (hub_id) REFERENCES hubs(hub_id) ON DELETE CASCADE
);

-- ----------------------------------------------------------------------------
-- PERFORMANCE INDEXES (Supports NFR-01 <= 1.5s & NFR-02 <= 3.0s @ 50,000 rows)
-- ----------------------------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_orders_created_hub_status
    ON orders (created_at, hub_id, order_status);

CREATE INDEX IF NOT EXISTS idx_orders_hub_status_archived
    ON orders (hub_id, order_status, is_archived);

CREATE INDEX IF NOT EXISTS idx_order_lines_order_id
    ON order_lines (order_id);

CREATE INDEX IF NOT EXISTS idx_payment_tx_order_id
    ON payment_transactions (order_id);

CREATE INDEX IF NOT EXISTS idx_hubs_status_archived
    ON hubs (operating_status, is_archived);
