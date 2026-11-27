-- ============================================================================
-- SaigonBite — Online Food Delivery Hub Platform (OFDH)
-- File: sql/03_sample_data.sql
-- Author: Le Trung Hung (522H0032) — Team A1
-- Purpose: Realistic HCMC seed dataset supporting UC1–UC4 live demo & tests.
--          All monetary totals reconcile with VND 0.00 tolerance (NFR-05).
-- ============================================================================

PRAGMA foreign_keys = ON;

-- ----------------------------------------------------------------------------
-- 1. CLOUD-KITCHEN HUBS (Real Ho Chi Minh City coordinates)
-- ----------------------------------------------------------------------------
INSERT INTO hubs (hub_id, hub_name, district, address, latitude, longitude, max_radius_km, operating_status, is_archived, archive_reason, updated_at) VALUES
(1, 'SaigonBite Hub Q1 - Ben Thanh',  'District 1', '45 Le Loi, Ben Nghe, District 1, HCMC',            10.7725, 106.6980, 10.0, 'Active',   0, NULL, '2026-11-27T08:00:00'),
(2, 'SaigonBite Hub Q3 - Vo Van Tan', 'District 3', '128 Vo Van Tan, Ward 6, District 3, HCMC',         10.7769, 106.6889, 10.0, 'Active',   0, NULL, '2026-11-27T08:00:00'),
(3, 'SaigonBite Hub Q7 - Phu My Hung','District 7', '88 Nguyen Duc Canh, Tan Phong, District 7, HCMC',  10.7295, 106.7218, 10.0, 'Busy',     0, NULL, '2026-11-27T08:00:00'),
(4, 'SaigonBite Hub TD - Thao Dien',  'Thu Duc',    '19 Xuan Thuy, Thao Dien, Thu Duc City, HCMC',      10.8045, 106.7332, 10.0, 'Inactive', 0, NULL, '2026-11-27T08:00:00');

-- ----------------------------------------------------------------------------
-- 2. KITCHEN CAPACITY (1:1 with Hubs)
--    Hub 1: 2/20  (10% <= 30% -> Quiet Kitchen 5% discount eligible!)
--    Hub 2: 10/20 (50% -> Active, standard pricing)
--    Hub 3: 16/20 (80% >= busyThreshold 16 -> Busy, blocks new orders!)
--    Hub 4: 0/15  (0% -> Inactive, eligible for Archive or Activate in UC2!)
-- ----------------------------------------------------------------------------
INSERT INTO kitchen_capacity (capacity_id, hub_id, max_concurrent_orders, busy_threshold, active_orders_count, quiet_incentive_rate) VALUES
(1, 1, 20, 16,  2, 0.05),
(2, 2, 20, 16, 10, 0.05),
(3, 3, 20, 16, 16, 0.05),
(4, 4, 15, 12,  0, 0.05);

-- ----------------------------------------------------------------------------
-- 3. VIRTUAL BRANDS
-- ----------------------------------------------------------------------------
INSERT INTO virtual_brands (brand_id, brand_name_vi, brand_name_en, cuisine_tag) VALUES
(1, 'Phở Sài Gòn',     'Pho Saigon Express',       'Vietnamese Noodle'),
(2, 'Bánh Mì 365',     'Banh Mi 365 Craft',        'Street Sandwich'),
(3, 'GreenBowl Salad', 'GreenBowl Healthy Kitchen','Healthy & Bowls');

-- ----------------------------------------------------------------------------
-- 4. MENU ITEMS (Bilingual VI/EN)
-- ----------------------------------------------------------------------------
INSERT INTO menu_items (menu_item_id, brand_id, item_name_vi, item_name_en, description_vi, description_en, unit_price) VALUES
(1, 1, 'Phở Bò Tái Nạm Đặc Biệt',     'Special Rare & Brisket Beef Pho',   'Nước dùng hầm xương 12 giờ',       '12-hour slow-simmered beef broth',    75000.00),
(2, 1, 'Phở Gà Ta Xé Phay',           'Free-Range Shredded Chicken Pho',   'Thịt gà ta mềm, lá chanh thơm',    'Tender chicken with lime leaves',     65000.00),
(3, 1, 'Chả Giò Hải Sản (4 cuốn)',    'Crispy Seafood Spring Rolls (4pc)', 'Giòn rụm kèm nước mắm chua ngọt',  'Golden rolls with dipping sauce',     45000.00),
(4, 2, 'Bánh Mì Thịt Nướng Mật Ong',  'Honey-Glazed Grilled Pork Banh Mi', 'Bánh mì giòn, đồ chua nhà làm',    'Crusty baguette, house pickles',      45000.00),
(5, 2, 'Bánh Mì Bò Né Trứng Ốp La',   'Sizzling Beef & Fried Egg Banh Mi', 'Bò mềm xào bơ tỏi, trứng lòng đào','Garlic butter beef & sunny-side egg', 55000.00),
(6, 2, 'Cà Phê Sữa Đá Sài Gòn',       'Saigon Iced Milk Coffee',           'Robusta rang mộc đậm vị',          'Traditional Vietnamese robusta',      35000.00),
(7, 3, 'Salad Ức Gà Nướng Quinoa',    'Grilled Chicken Quinoa Salad',      'Sốt mè rang ít béo, rau hữu cơ',   'Organic greens & roasted sesame',     85000.00),
(8, 3, 'Tô Cá Hồi Na Uy Poke Bowl',   'Norwegian Salmon Poke Bowl',        'Cá hồi tươi, bơ sáp, gạo lứt',     'Fresh salmon, avocado, brown rice',  110000.00),
(9, 3, 'Nước Ép Cam Cà Rốt Tươi',     'Fresh Orange & Carrot Cold-Press',  'Không đường, ép lạnh nguyên chất', '100% cold-pressed, no added sugar',   40000.00);

-- ----------------------------------------------------------------------------
-- 5. HUB MENU AVAILABILITY (All available except item 9 out-of-stock at Hub 1)
-- ----------------------------------------------------------------------------
INSERT INTO hub_menu_availability (hub_id, menu_item_id, is_available) VALUES
(1,1,1),(1,2,1),(1,3,1),(1,4,1),(1,5,1),(1,6,1),(1,7,1),(1,8,1),(1,9,0),
(2,1,1),(2,2,1),(2,3,1),(2,4,1),(2,5,1),(2,6,1),(2,7,1),(2,8,1),(2,9,1),
(3,1,1),(3,2,1),(3,3,1),(3,4,1),(3,5,1),(3,6,1),(3,7,1),(3,8,1),(3,9,1),
(4,1,1),(4,2,1),(4,3,1),(4,4,1),(4,5,1),(4,6,1),(4,7,1),(4,8,1),(4,9,1);

-- ----------------------------------------------------------------------------
-- 6. VOUCHERS (Valid, VIP, Expired, Archived)
-- ----------------------------------------------------------------------------
INSERT INTO vouchers (voucher_code, discount_amount, min_order_value, expiry_date, is_archived) VALUES
('SAIGON10',   10000.00,  50000.00, '2026-12-31', 0),
('TOURIST20',  20000.00, 120000.00, '2026-12-31', 0),
('OLD2025',    15000.00,  50000.00, '2025-12-31', 0),
('ARCHIVED50', 50000.00, 100000.00, '2026-12-31', 1);

-- ----------------------------------------------------------------------------
-- 7. SAMPLE ORDERS (12 orders covering full lifecycle & UC4 analytics)
--    Formula check: final_total = subtotal_amount + delivery_fee - discount_amount
--    where discount_amount = quiet_discount + voucher_discount
-- ----------------------------------------------------------------------------
INSERT INTO orders (
    order_id, customer_id, customer_type, customer_name, customer_phone, customer_passport,
    hotel_name, room_number, hub_id, delivery_address, delivery_district, delivery_lat, delivery_lng,
    is_address_locked, distance_km, subtotal_amount, delivery_fee, quiet_discount, voucher_code,
    voucher_discount, discount_amount, final_total, payment_method, payment_channel, payment_status,
    order_status, rejection_reason, created_at, confirmed_at, rejected_at, delivered_at, is_archived
) VALUES
-- 1001: Hub 1 Delivered (Local, COD, quiet 5%)
(1001, 501, 'LOCAL', 'Nguyen Minh Anh', '0903123456', NULL, NULL, NULL, 1,
 '120 Nguyen Hue, Ben Nghe, District 1', 'District 1', 10.7745, 106.7035, 1, 2.50,
 140000.00, 15000.00, 7000.00, NULL, 0.00, 7000.00, 148000.00,
 'COD', 'CASH', 'Confirmed', 'Delivered', NULL,
 '2026-11-20T11:30:00', '2026-11-20T11:32:00', NULL, '2026-11-20T12:02:00', 0),

-- 1002: Hub 1 Delivered (Tourist, ONLINE Visa, quiet 5% + SAIGON10)
(1002, 502, 'TOURIST', 'Emma Watson', NULL, 'UK9823411', 'Caravelle Saigon Hotel', 'Room 1402', 1,
 '19 Lam Son Square, District 1 (Caravelle Hotel, Room 1402)', 'District 1', 10.7765, 106.7032, 1, 4.20,
 160000.00, 25000.00, 8000.00, 'SAIGON10', 10000.00, 18000.00, 167000.00,
 'ONLINE', 'VISA', 'Confirmed', 'Delivered', NULL,
 '2026-11-21T18:10:00', '2026-11-21T18:13:00', NULL, '2026-11-21T18:45:00', 0),

-- 1003: Hub 2 Delivered (Local, ONLINE VNPay)
(1003, 503, 'LOCAL', 'Tran Hoang Nam', '0918765432', NULL, NULL, NULL, 2,
 '215 Dien Bien Phu, Ward 6, District 3', 'District 3', 10.7812, 106.6915, 1, 3.00,
 110000.00, 15000.00, 0.00, NULL, 0.00, 0.00, 125000.00,
 'ONLINE', 'VNPAY', 'Confirmed', 'Delivered', NULL,
 '2026-11-22T12:05:00', '2026-11-22T12:07:00', NULL, '2026-11-22T12:35:00', 0),

-- 1004: Hub 2 Delivered (Local, COD, SAIGON10)
(1004, 504, 'LOCAL', 'Le Thi Bich Ngoc', '0938112233', NULL, NULL, NULL, 2,
 '54 Truong Dinh, Ward 7, District 3', 'District 3', 10.7795, 106.6840, 1, 5.50,
 150000.00, 30000.00, 0.00, 'SAIGON10', 10000.00, 10000.00, 170000.00,
 'COD', 'CASH', 'Confirmed', 'Delivered', NULL,
 '2026-11-23T19:00:00', '2026-11-23T19:03:00', NULL, '2026-11-23T19:41:00', 0),

-- 1005: Hub 3 Delivered (Tourist, ONLINE Mastercard, TOURIST20)
(1005, 505, 'TOURIST', 'Lucas Meyer', NULL, 'DE7741209', 'Oakwood Residence Saigon', 'Room 0905', 3,
 '1056A Nguyen Van Linh, District 7 (Oakwood, Room 0905)', 'District 7', 10.7289, 106.7055, 1, 2.00,
 180000.00, 15000.00, 0.00, 'TOURIST20', 20000.00, 20000.00, 175000.00,
 'ONLINE', 'MASTERCARD', 'Confirmed', 'Delivered', NULL,
 '2026-11-24T12:20:00', '2026-11-24T12:24:00', NULL, '2026-11-24T12:52:00', 0),

-- 1006: Hub 1 PendingKitchen (Local, COD, created 7 mins ago -> triggers SLA Alert A-06!)
(1006, 506, 'LOCAL', 'Pham Quoc Bao', '0909887766', NULL, NULL, NULL, 1,
 '72 Le Thanh Ton, Ben Nghe, District 1', 'District 1', 10.7772, 106.7018, 1, 1.80,
 120000.00, 15000.00, 6000.00, NULL, 0.00, 6000.00, 129000.00,
 'COD', 'CASH', 'Pending', 'PendingKitchen', NULL,
 strftime('%Y-%m-%dT%H:%M:%S', 'now', '-7 minutes', 'localtime'), NULL, NULL, NULL, 0),

-- 1007: Hub 1 PendingKitchen (Tourist, ONLINE Visa Confirmed -> normal <5m SLA & UC3 Reject -> RefundPending!)
(1007, 507, 'TOURIST', 'Sophia Chen', NULL, 'SG4498123', 'Rex Hotel Saigon', 'Room 0512', 1,
 '141 Nguyen Hue, District 1 (Rex Hotel, Room 0512)', 'District 1', 10.7757, 106.7011, 1, 3.40,
 140000.00, 20000.00, 7000.00, 'SAIGON10', 10000.00, 17000.00, 143000.00,
 'ONLINE', 'VISA', 'Confirmed', 'PendingKitchen', NULL,
 strftime('%Y-%m-%dT%H:%M:%S', 'now', '-2 minutes', 'localtime'), NULL, NULL, NULL, 0),

-- 1008: Hub 2 PendingKitchen (Local, ONLINE MoMo Confirmed)
(1008, 508, 'LOCAL', 'Vo Thanh Tung', '0987654321', NULL, NULL, NULL, 2,
 '302 Cach Mang Thang 8, District 3', 'District 3', 10.7801, 106.6785, 1, 2.20,
 100000.00, 15000.00, 0.00, NULL, 0.00, 0.00, 115000.00,
 'ONLINE', 'MOMO', 'Confirmed', 'PendingKitchen', NULL,
 strftime('%Y-%m-%dT%H:%M:%S', 'now', '-3 minutes', 'localtime'), NULL, NULL, NULL, 0),

-- 1009: Hub 1 Preparing (Active load order -> ready for Fulfilment Simulator!)
(1009, 509, 'LOCAL', 'Doan Kim Ngan', '0977113355', NULL, NULL, NULL, 1,
 '18 Hai Ba Trung, District 1', 'District 1', 10.7798, 106.7042, 1, 2.00,
 85000.00, 15000.00, 4250.00, NULL, 0.00, 4250.00, 95750.00,
 'COD', 'CASH', 'Pending', 'Preparing', NULL,
 strftime('%Y-%m-%dT%H:%M:%S', 'now', '-12 minutes', 'localtime'),
 strftime('%Y-%m-%dT%H:%M:%S', 'now', '-10 minutes', 'localtime'), NULL, NULL, 0),

-- 1010: Hub 2 Rejected (ONLINE Visa RefundPending -> ready for UC3 Archive!)
(1010, 510, 'TOURIST', 'Kenji Takahashi', NULL, 'JP3310982', 'Sheraton Saigon Hotel', 'Room 1810', 2,
 '88 Dong Khoi, District 1 (Sheraton, Room 1810)', 'District 1', 10.7753, 106.7040, 1, 2.80,
 130000.00, 15000.00, 0.00, NULL, 0.00, 0.00, 145000.00,
 'ONLINE', 'VISA', 'RefundPending', 'Rejected', 'Ingredient out of stock',
 '2026-11-25T13:10:00', NULL, '2026-11-25T13:14:00', NULL, 0),

-- 1011: Hub 3 DeliveryFailed (Local, COD -> feeds UC4 Delivery Performance KPI)
(1011, 511, 'LOCAL', 'Bui Duc Long', '0902445566', NULL, NULL, NULL, 3,
 '420 Huynh Tan Phat, District 7', 'District 7', 10.7420, 106.7310, 1, 6.00,
 90000.00, 30000.00, 0.00, NULL, 0.00, 0.00, 120000.00,
 'COD', 'CASH', 'Failed', 'DeliveryFailed', NULL,
 '2026-11-25T19:30:00', '2026-11-25T19:32:00', NULL, NULL, 0),

-- 1012: Hub 1 PendingPayment (Tourist, ONLINE Mastercard Failed -> ready for UC1 Retry Payment with live +10m window!)
(1012, 512, 'TOURIST', 'Claire Dubois', NULL, 'FR5512904', 'Park Hyatt Saigon', 'Room 0704', 1,
 '2 Lam Son Square, District 1 (Park Hyatt, Room 0704)', 'District 1', 10.7771, 106.7028, 1, 1.50,
 150000.00, 15000.00, 7500.00, NULL, 0.00, 7500.00, 157500.00,
 'ONLINE', 'MASTERCARD', 'Failed', 'PendingPayment', NULL,
 strftime('%Y-%m-%dT%H:%M:%S', 'now', '-4 minutes', 'localtime'), NULL, NULL, NULL, 0);

-- ----------------------------------------------------------------------------
-- 8. SAMPLE ORDER LINES (Exact sum matches orders.subtotal_amount)
-- ----------------------------------------------------------------------------
INSERT INTO order_lines (order_id, menu_item_id, item_name, quantity, unit_price, line_total, item_notes) VALUES
(1001, 1, 'Phở Bò Tái Nạm Đặc Biệt',     1,  75000.00,  75000.00, 'Ít hành, thêm giá'),
(1001, 2, 'Phở Gà Ta Xé Phay',           1,  65000.00,  65000.00, ''),
(1002, 1, 'Special Rare & Brisket Beef Pho', 1, 75000.00, 75000.00, 'No chili please'),
(1002, 7, 'Grilled Chicken Quinoa Salad',1,  85000.00,  85000.00, 'Dressing on the side'),
(1003, 8, 'Tô Cá Hồi Na Uy Poke Bowl',   1, 110000.00, 110000.00, 'Không hành tây'),
(1004, 1, 'Phở Bò Tái Nạm Đặc Biệt',     2,  75000.00, 150000.00, 'Tách nước dùng riêng'),
(1005, 8, 'Norwegian Salmon Poke Bowl',  1, 110000.00, 110000.00, 'Extra avocado'),
(1005, 6, 'Saigon Iced Milk Coffee',     2,  35000.00,  70000.00, 'Less sweet'),
(1006, 1, 'Phở Bò Tái Nạm Đặc Biệt',     1,  75000.00,  75000.00, 'Thêm nước béo'),
(1006, 3, 'Chả Giò Hải Sản (4 cuốn)',    1,  45000.00,  45000.00, ''),
(1007, 5, 'Sizzling Beef & Fried Egg Banh Mi', 1, 55000.00, 55000.00, 'No coriander'),
(1007, 7, 'Grilled Chicken Quinoa Salad',1,  85000.00,  85000.00, ''),
(1008, 4, 'Bánh Mì Thịt Nướng Mật Ong',  1,  45000.00,  45000.00, 'Thêm ớt'),
(1008, 5, 'Bánh Mì Bò Né Trứng Ốp La',   1,  55000.00,  55000.00, 'Không pate'),
(1009, 7, 'Salad Ức Gà Nướng Quinoa',    1,  85000.00,  85000.00, ''),
(1010, 2, 'Free-Range Shredded Chicken Pho', 2, 65000.00, 130000.00, ''),
(1011, 4, 'Bánh Mì Thịt Nướng Mật Ong',  2,  45000.00,  90000.00, ''),
(1012, 1, 'Special Rare & Brisket Beef Pho', 2, 75000.00, 150000.00, 'Extra lime');

-- ----------------------------------------------------------------------------
-- 9. SAMPLE PAYMENT TRANSACTIONS
-- ----------------------------------------------------------------------------
INSERT INTO payment_transactions (order_id, payment_method, payment_channel, amount, gateway_ref, payment_status, retry_deadline, created_at, updated_at) VALUES
(1001, 'COD',    'CASH',       148000.00, NULL,               'Confirmed',     NULL,                  '2026-11-20T11:30:00', '2026-11-20T12:02:00'),
(1002, 'ONLINE', 'VISA',       167000.00, 'GW-VISA-20261121', 'Confirmed',     NULL,                  '2026-11-21T18:10:00', '2026-11-21T18:10:05'),
(1003, 'ONLINE', 'VNPAY',      125000.00, 'GW-VNP-20261122',  'Confirmed',     NULL,                  '2026-11-22T12:05:00', '2026-11-22T12:05:04'),
(1004, 'COD',    'CASH',       170000.00, NULL,               'Confirmed',     NULL,                  '2026-11-23T19:00:00', '2026-11-23T19:41:00'),
(1005, 'ONLINE', 'MASTERCARD', 175000.00, 'GW-MC-20261124',   'Confirmed',     NULL,                  '2026-11-24T12:20:00', '2026-11-24T12:20:03'),
(1006, 'COD',    'CASH',       129000.00, NULL,               'Pending',       NULL,                  strftime('%Y-%m-%dT%H:%M:%S', 'now', '-7 minutes', 'localtime'),  strftime('%Y-%m-%dT%H:%M:%S', 'now', '-7 minutes', 'localtime')),
(1007, 'ONLINE', 'VISA',       143000.00, 'GW-VISA-20261127', 'Confirmed',     NULL,                  strftime('%Y-%m-%dT%H:%M:%S', 'now', '-2 minutes', 'localtime'),  strftime('%Y-%m-%dT%H:%M:%S', 'now', '-2 minutes', 'localtime')),
(1008, 'ONLINE', 'MOMO',       115000.00, 'GW-MOMO-20261127', 'Confirmed',     NULL,                  strftime('%Y-%m-%dT%H:%M:%S', 'now', '-3 minutes', 'localtime'),  strftime('%Y-%m-%dT%H:%M:%S', 'now', '-3 minutes', 'localtime')),
(1009, 'COD',    'CASH',        95750.00, NULL,               'Pending',       NULL,                  strftime('%Y-%m-%dT%H:%M:%S', 'now', '-12 minutes', 'localtime'), strftime('%Y-%m-%dT%H:%M:%S', 'now', '-12 minutes', 'localtime')),
(1010, 'ONLINE', 'VISA',       145000.00, 'GW-VISA-20261125', 'RefundPending', NULL,                  '2026-11-25T13:10:00', '2026-11-25T13:14:00'),
(1011, 'COD',    'CASH',       120000.00, NULL,               'Failed',        NULL,                  '2026-11-25T19:30:00', '2026-11-25T20:15:00'),
(1012, 'ONLINE', 'MASTERCARD', 157500.00, 'GW-MC-DECLINED01', 'Failed',        strftime('%Y-%m-%dT%H:%M:%S', 'now', '+10 minutes', 'localtime'), strftime('%Y-%m-%dT%H:%M:%S', 'now', '-4 minutes', 'localtime'), strftime('%Y-%m-%dT%H:%M:%S', 'now', '-4 minutes', 'localtime'));

-- ----------------------------------------------------------------------------
-- 10. INITIAL ADMIN AUDIT LOGS
-- ----------------------------------------------------------------------------
INSERT INTO admin_audit_logs (hub_id, action, actor_id, details, created_at) VALUES
(1, 'CREATE_HUB', 'ADMIN-522H0032', 'Initialized Hub Q1 - Ben Thanh (max=20, busy=16, quiet=5%)', '2026-11-01T08:00:00'),
(2, 'CREATE_HUB', 'ADMIN-522H0032', 'Initialized Hub Q3 - Vo Van Tan (max=20, busy=16, quiet=5%)', '2026-11-01T08:05:00'),
(3, 'CREATE_HUB', 'ADMIN-522H0032', 'Initialized Hub Q7 - Phu My Hung (max=20, busy=16, quiet=5%)', '2026-11-01T08:10:00'),
(4, 'SUSPEND_HUB','ADMIN-522H0032', 'Temporary maintenance window while activeOrdersCount = 0', '2026-11-26T22:00:00');
