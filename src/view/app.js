/**
 * SaigonBite v3.1 — Fresh Saigon Emerald Storefront, Role-Scoped Staff Portal & QA Drawer
 * Strictly aligned with FastAPI endpoints (/api/catalog/*, /api/uc1/*, /api/uc2/*, /api/uc3/*, /api/uc4/*, /api/demo/reset)
 */

(() => {
  'use strict';

  // ==========================================================================
  // BILINGUAL DICTIONARY (EN / VI) — Storefront + Portal
  // ==========================================================================
  const I18N = {
    en: {
      search_placeholder: 'Search pho, banh mi, salad...',
      header_pending_payment: 'Pending Payment',
      portal_back_storefront: '← Back to Storefront',
      portal_title_suffix: 'Operations',
      portal_tab_hubs: 'Hub Operations',
      portal_tab_kitchen: 'Kitchen Display',
      portal_tab_analytics: 'Analytics',
      btn_switch_role: 'Switch Role',
      btn_staff_signout: 'Sign Out',
      signin_eyebrow: 'SaigonBite Staff & Partner Portal',
      signin_heading: 'Sign in to your workspace',
      signin_subheading: 'Choose an operational role for 1-click scoped access across hubs, kitchen display, and analytics.',
      signin_admin_title: 'Administrator',
      signin_admin_desc: 'Manage Hubs & Kitchen Capacity',
      signin_admin_cta: 'Open Hub Operations →',
      signin_kitchen_title: 'Kitchen Staff — Hub Q1',
      signin_kitchen_desc: 'View Masked Queue, Confirm or Reject Orders',
      signin_kitchen_cta: 'Open Kitchen Display →',
      signin_manager_title: 'Operations Manager',
      signin_manager_desc: 'Analytics, Hub Utilization & Export Reports',
      signin_manager_cta: 'Open Analytics →',
      signin_footer_hint: 'Your role session persists in this browser tab. Switch roles or sign out anytime from the header.',
      role_badge_admin: 'Administrator',
      role_badge_kitchen: 'Kitchen Staff — Hub Q1',
      role_badge_manager: 'Operations Manager',
      hero_quiet_pill: 'Off-Peak Kitchen Savings (-{pct}% on subtotal)',
      hero_headline: "Saigon's virtual kitchens — one bag, one delivery fee",
      hero_subtitle: 'Mix & match pho, craft banh mi, and fresh bowls from one neighborhood kitchen with instant local delivery.',
      hero_change_kitchen: 'Change Kitchen / Map',
      bag_heading: 'Your Bag & Checkout',
      btn_clear_cart: 'Clear bag',
      bag_change_hub: 'Change',
      bag_items_subtotal: 'Items subtotal',
      btn_review_checkout: 'Review Total & Checkout',
      uc1_alt_hubs_title: 'Switch to a nearby available kitchen:',
      quote_summary_title: 'Order Summary',
      lbl_subtotal: 'Subtotal',
      lbl_delivery_fee: 'Delivery Fee',
      lbl_quiet_discount: 'Off-Peak Kitchen (-{pct}%)',
      lbl_voucher_discount: 'Promo Discount',
      lbl_final_total: 'Total',
      lbl_promo_code: 'Promo Code',
      promo_placeholder: 'Enter promo code',
      btn_apply_promo: 'Apply',
      delivery_details_heading: 'Delivery Details',
      cust_local: 'Local Resident',
      cust_tourist: 'Tourist / Hotel',
      btn_edit: 'Edit',
      lbl_customer_name: 'Full Name',
      lbl_vn_phone: 'Phone Number',
      lbl_guest_name: 'Guest Name',
      lbl_passport: 'Passport',
      lbl_hotel_name: 'Hotel',
      lbl_room_number: 'Room',
      lbl_payment_method: 'Payment',
      pay_cod_title: 'Cash on Delivery',
      pay_cod_sub: 'Pay courier CASH',
      pay_online_title: 'Online Payment',
      pay_online_sub: 'E-Wallet / Card',
      lbl_pay_channel: 'Payment Channel',
      btn_place_order: 'Place Order',
      all_brands: 'All Kitchens',
      out_of_stock: 'Sold Out',
      add_to_cart: 'Add',
      cart_empty: 'Your bag is empty. Add dishes from our virtual kitchens to start an order.',
      item_note_placeholder: 'Kitchen note (e.g., less chili, no herbs)...',
      item_add_note: '+ Add kitchen note',
      item_edit_note: 'Edit note',
      within_radius: 'Within',
      outside_radius: 'Outside',
      eligible_badge: 'Eligible',
      oob_badge: 'Out of Range',
      footer_copyright: '© 2026 SaigonBite · Ho Chi Minh City Virtual Food Hall',
      footer_portal_link: 'Partner & Staff Portal →',
      loc_modal_title: 'Delivery Location & Kitchen Hub',
      loc_modal_sub: 'Drop your delivery pin in Ho Chi Minh City and choose a fulfillment kitchen within 10 km.',
      loc_choose_kitchen: 'Choose Kitchen',
      loc_quick_spots: 'Quick spots:',
      preset_benthanh: 'Ben Thanh Market (Q1)',
      preset_landmark81: 'Landmark 81 (Binh Thanh)',
      map_hint: 'Click map or drag the pin to update your drop-off location.',
      lbl_delivery_address: 'Delivery Address',
      lbl_delivery_district: 'District',
      btn_cancel: 'Cancel',
      btn_confirm_location: 'Confirm Location',
      pending_modal_title: 'Pending Online Payments (10-Minute Recovery Window)',
      pending_modal_sub: 'Switch payment channel or retry authorization before the 10-minute timer expires.',
      receipt_retry_heading: 'Retry Payment Before Expiry',
      btn_retry_payment: 'Retry Payment',
      btn_cancel_order: 'Cancel',
      btn_close: 'Close',
      btn_start_new_order: 'Order More Food',
      uc2_title: 'Hub Operations & Capacity',
      uc2_subtitle: 'Manage SaigonBite kitchen hubs, live 20-segment load thresholds (30% off-peak / configurable busy threshold), lifecycle status, and activity logs.',
      uc2_activity_title: 'Activity Log',
      uc2_activity_sub: 'Audit trail of hub creations, capacity edits, suspensions, and archives.',
      uc3_title: 'Kitchen Display',
      uc3_subtitle: 'Live preparation queue, masked customer privacy view, and instant kitchen dispatch actions.',
      uc3_queue_heading: 'Kitchen Queue',
      uc3_inspector_title: 'Preparation Ticket',
      uc3_inspector_sub: 'Select an order from the queue to confirm, prepare, or update fulfilment.',
      uc3_privacy_badge: 'Privacy Protected',
      uc3_prep_ticket: 'Items to Prepare',
      uc4_title: 'Operations Analytics & Reports',
      uc4_subtitle: 'Reconciled revenue KPIs, kitchen acceptance & capacity utilization across all SaigonBite hubs.',
      btn_export_csv: '⬇ Export CSV',
      btn_export_pdf: '⬇ Export PDF',
      lbl_report_type: 'Report Type',
      lbl_start_date: 'Start Date',
      lbl_end_date: 'End Date',
      lbl_hub_filter: 'Hub Filter (Includes Archived)',
      btn_generate_report: 'Generate Report',
    },
    vi: {
      search_placeholder: 'Tìm phở, bánh mì, salad...',
      header_pending_payment: 'Chờ Thanh Toán',
      portal_back_storefront: '← Về Trang Đặt Món',
      portal_title_suffix: 'Vận Hành',
      portal_tab_hubs: 'Quản Lý Bếp Hub',
      portal_tab_kitchen: 'Màn Hình Bếp',
      portal_tab_analytics: 'Phân Tích & Báo Cáo',
      btn_switch_role: 'Đổi vai trò',
      btn_staff_signout: 'Đăng xuất',
      signin_eyebrow: 'Cổng Nhân Viên & Đối Tác SaigonBite',
      signin_heading: 'Đăng nhập khu vực làm việc',
      signin_subheading: 'Chọn vai trò vận hành để truy cập nhanh một chạm vào quản lý bếp Hub, màn hình bếp hoặc báo cáo phân tích.',
      signin_admin_title: 'Quản Trị Viên',
      signin_admin_desc: 'Quản lý Hub & Công suất bếp',
      signin_admin_cta: 'Mở Quản Lý Bếp Hub →',
      signin_kitchen_title: 'Nhân Viên Bếp — Hub Q1',
      signin_kitchen_desc: 'Xem hàng đợi ẩn thông tin, xác nhận hoặc từ chối đơn',
      signin_kitchen_cta: 'Mở Màn Hình Bếp →',
      signin_manager_title: 'Quản Lý Vận Hành',
      signin_manager_desc: 'Phân tích, hiệu suất Hub & xuất báo cáo',
      signin_manager_cta: 'Mở Phân Tích & Báo Cáo →',
      signin_footer_hint: 'Phiên vai trò được lưu trên tab trình duyệt này. Bạn có thể đổi vai trò hoặc đăng xuất bất kỳ lúc nào.',
      role_badge_admin: 'Quản Trị Viên',
      role_badge_kitchen: 'Nhân Viên Bếp — Hub Q1',
      role_badge_manager: 'Quản Lý Vận Hành',
      hero_quiet_pill: 'Ưu Đãi Giờ Thấp Điểm (-{pct}% tạm tính)',
      hero_headline: 'Các bếp ảo Sài Gòn — một giỏ hàng, một phí giao',
      hero_subtitle: 'Kết hợp phở, bánh mì thủ công và salad tươi từ cùng một bếp khu vực chỉ với một lần giao.',
      hero_change_kitchen: 'Đổi Bếp / Bản Đồ',
      bag_heading: 'Giỏ Hàng & Thanh Toán',
      btn_clear_cart: 'Xóa giỏ',
      bag_change_hub: 'Đổi',
      bag_items_subtotal: 'Tạm tính món ăn',
      btn_review_checkout: 'Xem Tổng Tiền & Đặt Món',
      uc1_alt_hubs_title: 'Chuyển nhanh sang bếp lân cận đang mở:',
      quote_summary_title: 'Chi Tiết Đơn Hàng',
      lbl_subtotal: 'Tạm Tính',
      lbl_delivery_fee: 'Phí Giao Hàng',
      lbl_quiet_discount: 'Ưu Đãi Bếp Ít Tải (-{pct}%)',
      lbl_voucher_discount: 'Mã Khuyến Mãi',
      lbl_final_total: 'Tổng Cộng',
      lbl_promo_code: 'Mã Khuyến Mãi',
      promo_placeholder: 'Nhập mã giảm giá',
      btn_apply_promo: 'Áp Dụng',
      delivery_details_heading: 'Thông Tin Giao Hàng',
      cust_local: 'Khách Nội Địa',
      cust_tourist: 'Khách Du Lịch / Khách Sạn',
      btn_edit: 'Sửa',
      lbl_customer_name: 'Họ Tên',
      lbl_vn_phone: 'Số Điện Thoại',
      lbl_guest_name: 'Tên Khách',
      lbl_passport: 'Hộ Chiếu',
      lbl_hotel_name: 'Khách Sạn',
      lbl_room_number: 'Số Phòng',
      lbl_payment_method: 'Thanh Toán',
      pay_cod_title: 'Tiền Mặt (COD)',
      pay_cod_sub: 'Trả tiền mặt khi nhận',
      pay_online_title: 'Thanh Toán Online',
      pay_online_sub: 'Ví / Thẻ quốc tế',
      lbl_pay_channel: 'Kênh Thanh Toán',
      btn_place_order: 'Đặt Đơn Ngay',
      all_brands: 'Tất Cả Bếp',
      out_of_stock: 'Hết Món',
      add_to_cart: 'Thêm',
      cart_empty: 'Giỏ hàng đang trống. Chọn món từ thực đơn để bắt đầu đặt hàng.',
      item_note_placeholder: 'Ghi chú cho bếp (VD: ít cay, không hành)...',
      item_add_note: '+ Thêm ghi chú',
      item_edit_note: 'Sửa ghi chú',
      within_radius: 'Trong',
      outside_radius: 'Ngoài',
      eligible_badge: 'Hợp Lệ',
      oob_badge: 'Ngoài Phạm Vi',
      footer_copyright: '© 2026 SaigonBite · Nền Tảng Bếp Ảo TP.HCM',
      footer_portal_link: 'Cổng Đối Tác & Nhân Viên →',
      loc_modal_title: 'Địa Chỉ Giao & Bếp Thực Hiện',
      loc_modal_sub: 'Chọn vị trí giao hàng tại TP.HCM và bếp trung tâm trong bán kính 10 km.',
      loc_choose_kitchen: 'Chọn Bếp Hub',
      loc_quick_spots: 'Điểm nhanh:',
      preset_benthanh: 'Chợ Bến Thành (Q1)',
      preset_landmark81: 'Landmark 81 (Bình Thạnh)',
      map_hint: 'Nhấn trên bản đồ hoặc kéo ghim để đổi vị trí giao hàng.',
      lbl_delivery_address: 'Địa Chỉ Giao Hàng',
      lbl_delivery_district: 'Quận / Huyện',
      btn_cancel: 'Hủy',
      btn_confirm_location: 'Xác Nhận Vị Trí',
      pending_modal_title: 'Đơn Chờ Thanh Toán Lại (Cửa Sổ 10 Phút)',
      pending_modal_sub: 'Đổi kênh thanh toán hoặc thử lại trước khi hết hạn 10 phút.',
      receipt_retry_heading: 'Thử Lại Thanh Toán Trước Khi Hết Hạn',
      btn_retry_payment: 'Thanh Toán Lại',
      btn_cancel_order: 'Hủy Đơn',
      btn_close: 'Đóng',
      btn_start_new_order: 'Đặt Thêm Món',
      uc2_title: 'Quản Lý Bếp Hub & Công Suất',
      uc2_subtitle: 'Điều phối các bếp trung tâm TP.HCM, thanh tải 20 mức (30% thấp điểm / ngưỡng quá tải tùy chỉnh), trạng thái hoạt động và nhật ký.',
      uc2_activity_title: 'Nhật Ký Hoạt Động',
      uc2_activity_sub: 'Lịch sử tạo mới, chỉnh công suất, tạm ngưng và lưu trữ bếp Hub.',
      uc3_title: 'Màn Hình Bếp',
      uc3_subtitle: 'Hàng đợi chế biến trực tiếp, bảo vệ thông tin khách hàng và thao tác xác nhận tức thì.',
      uc3_queue_heading: 'Danh Sách Đơn Bếp',
      uc3_inspector_title: 'Phiếu Chế Biến',
      uc3_inspector_sub: 'Chọn một đơn bên trái để xác nhận, chế biến hoặc cập nhật giao hàng.',
      uc3_privacy_badge: 'Bảo Mật Thông Tin',
      uc3_prep_ticket: 'Món Cần Chuẩn Bị',
      uc4_title: 'Phân Tích Vận Hành & Báo Cáo',
      uc4_subtitle: 'Doanh thu đối soát chính xác, tỷ lệ nhận đơn và hiệu suất công suất các bếp SaigonBite.',
      btn_export_csv: '⬇ Xuất CSV',
      btn_export_pdf: '⬇ Xuất PDF',
      lbl_report_type: 'Loại Báo Cáo',
      lbl_start_date: 'Từ Ngày',
      lbl_end_date: 'Đến Ngày',
      lbl_hub_filter: 'Lọc Theo Bếp (Gồm Đã Lưu Trữ)',
      btn_generate_report: 'Tạo Báo Cáo',
    },
  };

  // ==========================================================================
  // PRESET HCMC LANDMARKS & PERSONA METADATA
  // ==========================================================================
  const HCMC_PRESETS = {
    benthanh: {
      lat: 10.7745,
      lng: 106.7035,
      address: '120 Nguyen Hue, Ben Nghe, District 1',
      district: 'District 1',
    },
    landmark81: {
      lat: 10.7950,
      lng: 106.7218,
      address: '720A Dien Bien Phu, Vinhomes Central Park, Binh Thanh',
      district: 'Binh Thanh',
    },
    cuchi: {
      lat: 10.9733,
      lng: 106.4932,
      address: 'TL15, Phu Hiep Commune, Cu Chi District, HCMC',
      district: 'Cu Chi',
    },
  };

  const TERMINAL_ORDER_STATUSES = new Set([
    'Delivered',
    'Rejected',
    'Cancelled',
    'DeliveryFailed',
  ]);

  const PERSONA_META = {
    uc1: 'consumer',
    uc2: 'ops',
    uc3: 'kds',
    uc4: 'ops',
    'portal-signin': 'ops',
  };

  const STAFF_ROLE_STORAGE_KEY = 'saigonbite_staff_role';

  const STAFF_ROLES = {
    admin: {
      role: 'admin',
      tab: 'uc2',
      code: 'ADMIN-522H0032',
      hash: '#portal/admin',
      badgeKey: 'role_badge_admin',
    },
    kitchen: {
      role: 'kitchen',
      tab: 'uc3',
      code: 'KDS-HUB1',
      hash: '#portal/kitchen',
      badgeKey: 'role_badge_kitchen',
    },
    manager: {
      role: 'manager',
      tab: 'uc4',
      code: 'MGR-OPS',
      hash: '#portal/analytics',
      badgeKey: 'role_badge_manager',
    },
  };

  const TAB_TO_ROLE = {
    uc2: 'admin',
    uc3: 'kitchen',
    uc4: 'manager',
  };

  function readStoredStaffRole() {
    try {
      const saved = sessionStorage.getItem(STAFF_ROLE_STORAGE_KEY);
      return saved && Object.prototype.hasOwnProperty.call(STAFF_ROLES, saved) ? saved : null;
    } catch {
      return null;
    }
  }

  // ==========================================================================
  // APPLICATION STATE
  // ==========================================================================
  const state = {
    activeTab: 'uc1',
    staffRole: readStoredStaffRole(),
    lang: 'en',
    hubs: [],
    // Storefront (UC1)
    uc1: {
      customerType: 'LOCAL',
      selectedHubId: 1,
      deliveryLat: 10.7745,
      deliveryLng: 106.7035,
      menu: [],
      selectedBrandId: 'ALL',
      searchQuery: '',
      cart: {}, // { [menu_item_id]: { item, quantity, notes } }
      expandedNoteIds: new Set(),
      activeQuote: null,
      latestReceipt: null,
      paymentMethod: 'COD',
      pendingOrders: [],
      map: null,
      hubMarkers: [],
      radiusCircle: null,
      distanceLine: null,
      deliveryMarker: null,
    },
    // Portal: Hub Operations (UC2)
    uc2: {
      statusFilter: 'ALL',
      hubs: [],
      auditLogs: [],
      editingHubId: null,
    },
    // Portal: Kitchen Display (UC3)
    uc3: {
      selectedHubId: 1,
      queueFilter: 'ALL',
      queue: [],
      selectedOrderId: null,
      selectedOrderDetail: null,
    },
    // Portal: Analytics (UC4)
    uc4: {
      filtersLoaded: false,
      currentReport: null,
      salesChart: null,
      statusChart: null,
      auditLogs: [],
    },
  };

  // ==========================================================================
  // UTILITIES & FORMATTING
  // ==========================================================================
  const $ = (id) => document.getElementById(id);

  function t(key) {
    return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
  }

  function escapeHtml(value) {
    if (value === null || value === undefined) return '';
    return String(value)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function normalizeSearch(value) {
    return String(value || '')
      .toLowerCase()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .replace(/đ/g, 'd');
  }

  function formatVND(amount) {
    const num = Number(amount || 0);
    if (!Number.isFinite(num)) return '0 VND';
    return `${Math.round(num).toLocaleString('en-US')} VND`;
  }

  function formatVNDExact(amount) {
    const num = Number(amount || 0);
    if (!Number.isFinite(num)) return 'VND 0.00';
    return `VND ${num.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
  }

  function formatMaskedOrderId(orderId) {
    const str = String(orderId || '');
    if (str.length <= 2) return `SB-••${str}`;
    return `SB-••${str.slice(-2)}`;
  }

  function formatMaskedGatewayRef(ref) {
    const str = String(ref || '');
    if (!str) return '';
    if (str.length <= 6) return `•••${str}`;
    return `••••${str.slice(-6)}`;
  }

  function shortHubLabel(hubName) {
    if (!hubName) return 'Kitchen Hub';
    return String(hubName).replace(/^SaigonBite\s+Hub\s+/i, '');
  }

  function todayISO() {
    const d = new Date();
    const yyyy = d.getFullYear();
    const mm = String(d.getMonth() + 1).padStart(2, '0');
    const dd = String(d.getDate()).padStart(2, '0');
    return `${yyyy}-${mm}-${dd}`;
  }

  function formatCountdown(deadlineIso) {
    if (!deadlineIso) return null;
    const ms = new Date(deadlineIso).getTime() - Date.now();
    if (!Number.isFinite(ms)) return null;
    if (ms <= 0) return { expired: true, label: 'EXPIRED' };
    const totalSec = Math.floor(ms / 1000);
    const m = String(Math.floor(totalSec / 60)).padStart(2, '0');
    const s = String(totalSec % 60).padStart(2, '0');
    return { expired: false, label: `${m}:${s} LEFT` };
  }

  function formatDateTime(iso) {
    if (!iso) return '—';
    try {
      const d = new Date(iso);
      if (Number.isNaN(d.getTime())) return String(iso).replace('T', ' ').slice(0, 19);
      return d.toLocaleString('en-GB', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
        hour12: false,
      });
    } catch {
      return String(iso);
    }
  }

  function haversineKm(lat1, lon1, lat2, lon2) {
    const R = 6371.0;
    const toRad = (deg) => (deg * Math.PI) / 180;
    const dLat = toRad(lat2 - lat1);
    const dLon = toRad(lon2 - lon1);
    const a =
      Math.sin(dLat / 2) ** 2 +
      Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) ** 2;
    return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  }

  function statusBadgeClass(status) {
    switch (status) {
      case 'Active': return 'badge-active';
      case 'Busy': return 'badge-busy';
      case 'Inactive': return 'badge-inactive';
      case 'Archived': return 'badge-archived';
      case 'PendingKitchen':
      case 'PendingPayment':
      case 'Quoted': return 'badge-pending';
      case 'Preparing':
      case 'ReadyForPickup':
      case 'Dispatched': return 'badge-preparing';
      case 'Delivered': return 'badge-delivered';
      case 'Rejected':
      case 'DeliveryFailed': return 'badge-rejected';
      case 'Cancelled': return 'badge-cancelled';
      default: return 'badge-archived';
    }
  }

  function getBrandVisualMeta(item) {
    const brandName = `${item.brand_name_en || ''} ${item.brand_name_vi || ''}`.toLowerCase();
    if (brandName.includes('pho') || brandName.includes('phở') || item.brand_id === 1) {
      return {
        color: '#DC2626',
        softBg: '#FEF2F2',
        border: '#FECACA',
        gradient: 'linear-gradient(135deg, #7F1D1D 0%, #DC2626 55%, #F97316 100%)',
        icon: '🍜',
      };
    }
    if (brandName.includes('banh mi') || brandName.includes('bánh mì') || item.brand_id === 2) {
      return {
        color: '#D97706',
        softBg: '#FFFBEB',
        border: '#FDE68A',
        gradient: 'linear-gradient(135deg, #78350F 0%, #D97706 60%, #FBBF24 100%)',
        icon: '🥖',
      };
    }
    if (brandName.includes('green') || brandName.includes('salad') || item.brand_id === 3) {
      return {
        color: '#16A34A',
        softBg: '#F0FDF4',
        border: '#BBF7D0',
        gradient: 'linear-gradient(135deg, #14532D 0%, #16A34A 60%, #4ADE80 100%)',
        icon: '🥗',
      };
    }
    return {
      color: '#0F766E',
      softBg: '#F0FDFA',
      border: '#99F6E4',
      gradient: 'linear-gradient(135deg, #134E4A 0%, #0F766E 60%, #2DD4BF 100%)',
      icon: '🍱',
    };
  }

  function quietPct(rate) {
    return Math.round(Number(rate || 0) * 100);
  }

  function busyThresholdPct(hub) {
    const max = Number(hub && hub.max_concurrent_orders) || 0;
    const busy = Number(hub && hub.busy_threshold) || 0;
    if (max <= 0) return 80;
    return Math.min(100, Math.max(0, Math.round((busy / max) * 100)));
  }

  function getGatewaySimResult() {
    const el = $('demo-gateway-sim');
    return el ? el.value : 'APPROVED';
  }

  // ==========================================================================
  // TOAST & MODAL SYSTEM
  // ==========================================================================
  function showToast(message, type = 'info', durationMs = 4000) {
    const container = $('toast-container');
    if (!container) return;
    const icons = { success: '✓', error: '✕', warning: '⚠', info: 'ℹ' };
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `
      <span class="font-bold text-sm leading-tight mt-0.5">${icons[type] || 'ℹ'}</span>
      <div class="flex-1 leading-snug">${escapeHtml(message)}</div>
      <button type="button" class="opacity-70 hover:opacity-100 text-xs font-bold ml-1 cursor-pointer" aria-label="Dismiss">✕</button>
    `;
    const closeBtn = toast.querySelector('button');
    const remove = () => {
      toast.style.opacity = '0';
      toast.style.transform = 'translateY(6px)';
      toast.style.transition = 'all 0.18s ease';
      setTimeout(() => toast.remove(), 180);
    };
    closeBtn.addEventListener('click', remove);
    container.appendChild(toast);
    setTimeout(remove, durationMs);
  }

  let modalConfirmHandler = null;
  function openModal({ title, description, confirmLabel = 'Confirm', confirmClass = 'btn-primary', requireInput = false, inputLabel = 'Reason *', inputPlaceholder = '' }, onConfirm) {
    $('modal-title').textContent = title;
    $('modal-description').textContent = description;
    const confirmBtn = $('modal-confirm');
    confirmBtn.textContent = confirmLabel;
    confirmBtn.className = `${confirmClass} px-4 py-2 text-xs`;

    const inputWrap = $('modal-input-wrap');
    const inputEl = $('modal-input');
    if (requireInput) {
      inputWrap.classList.remove('hidden');
      $('modal-input-label').textContent = inputLabel;
      inputEl.value = '';
      inputEl.placeholder = inputPlaceholder;
      setTimeout(() => inputEl.focus(), 40);
    } else {
      inputWrap.classList.add('hidden');
    }

    modalConfirmHandler = async () => {
      if (requireInput) {
        const val = inputEl.value.trim();
        if (!val) {
          showToast('Please enter a reason before continuing.', 'warning');
          inputEl.focus();
          return;
        }
        closeModal();
        await onConfirm(val);
      } else {
        closeModal();
        await onConfirm();
      }
    };

    $('app-modal').classList.remove('hidden');
  }

  function closeModal() {
    $('app-modal').classList.add('hidden');
    modalConfirmHandler = null;
  }

  // ==========================================================================
  // API CLIENT WITH ROBUST ERROR HANDLING
  // ==========================================================================
  async function apiFetch(url, options = {}) {
    const config = {
      headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
      ...options,
    };
    let response;
    try {
      response = await fetch(url, config);
    } catch (networkErr) {
      throw new Error(`Network error reaching ${url}: ${networkErr.message}`);
    }

    let payload = null;
    const contentType = response.headers.get('content-type') || '';
    if (contentType.includes('application/json')) {
      try {
        payload = await response.json();
      } catch {
        payload = null;
      }
    }

    if (!response.ok) {
      let detail = `HTTP ${response.status} ${response.statusText}`;
      if (payload) {
        if (typeof payload.detail === 'string') {
          detail = payload.detail;
        } else if (payload.detail && typeof payload.detail === 'object' && !Array.isArray(payload.detail)) {
          const code = payload.detail.error_code ? `[${payload.detail.error_code}] ` : '';
          detail = `${code}${payload.detail.message || JSON.stringify(payload.detail)}`;
        } else if (Array.isArray(payload.detail)) {
          detail = payload.detail.map((d) => `${(d.loc || []).slice(-1)[0] || 'field'}: ${d.msg}`).join('; ');
        } else if (payload.message) {
          detail = payload.message;
        } else if (payload.error_reason) {
          detail = payload.error_reason;
        }
      }
      const err = new Error(detail);
      err.status = response.status;
      err.payload = payload;
      throw err;
    }

    return payload;
  }

  // ==========================================================================
  // MODE SWITCHING, ROLE-BASED PORTAL SIGN-IN, HASH ROUTING & TRANSLATIONS
  // ==========================================================================
  function setPersonaTheme(tabName) {
    const persona = PERSONA_META[tabName] || 'consumer';
    document.body.setAttribute('data-persona', persona);
  }

  function persistStaffRole(role) {
    state.staffRole = role && STAFF_ROLES[role] ? role : null;
    try {
      if (state.staffRole) {
        sessionStorage.setItem(STAFF_ROLE_STORAGE_KEY, state.staffRole);
      } else {
        sessionStorage.removeItem(STAFF_ROLE_STORAGE_KEY);
      }
    } catch {
      // Ignore storage failures in restricted contexts
    }
  }

  function updatePortalChrome() {
    const roleMeta = state.staffRole ? STAFF_ROLES[state.staffRole] : null;
    const isSignedIn = Boolean(roleMeta);
    const tabsEl = $('portal-tabs');
    const roleBadgeEl = $('portal-role-badge');
    const switchBtn = $('btn-switch-role');
    const signoutBtn = $('btn-staff-signout');

    if (tabsEl) {
      tabsEl.classList.toggle('hidden', !isSignedIn);
      document.querySelectorAll('.portal-tab').forEach((btn) => {
        const isAllowed = Boolean(roleMeta && btn.dataset.tab === roleMeta.tab);
        btn.classList.toggle('hidden', !isAllowed);
        const active = isAllowed && state.activeTab === roleMeta.tab;
        btn.classList.toggle('active', active);
        btn.setAttribute('aria-selected', active ? 'true' : 'false');
      });
    }

    if (roleBadgeEl) {
      roleBadgeEl.classList.toggle('hidden', !isSignedIn);
      if (roleMeta) {
        if ($('portal-role-label')) $('portal-role-label').textContent = t(roleMeta.badgeKey);
        if ($('portal-role-code')) $('portal-role-code').textContent = roleMeta.code;
      }
    }
    if (switchBtn) switchBtn.classList.toggle('hidden', !isSignedIn);
    if (signoutBtn) signoutBtn.classList.toggle('hidden', !isSignedIn);
  }

  function applyTranslations() {
    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.getAttribute('data-i18n');
      if (key) el.textContent = t(key);
    });
    document.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
      const key = el.getAttribute('data-i18n-placeholder');
      if (key) el.setAttribute('placeholder', t(key));
    });

    ['lang-vi', 'portal-lang-vi'].forEach((id) => {
      if ($(id)) $(id).classList.toggle('active', state.lang === 'vi');
    });
    ['lang-en', 'portal-lang-en'].forEach((id) => {
      if ($(id)) $(id).classList.toggle('active', state.lang === 'en');
    });

    updatePortalChrome();
    renderUC1BrandFilters();
    renderUC1Menu();
    renderUC1Cart();
    renderLocationHubCards();
    updateUC1LiveDistance();
    updateStorefrontChrome();
    if (state.uc1.activeQuote && $('uc1-q-quiet-label')) {
      const qPct = quietPct(state.uc1.activeQuote.quiet_incentive_rate);
      $('uc1-q-quiet-label').textContent = t('lbl_quiet_discount').replace('{pct}', String(qPct));
    }
  }

  async function showStaffSignInView(syncHash = true) {
    state.activeTab = 'portal-signin';
    setPersonaTheme('portal-signin');
    window.scrollTo({ top: 0, behavior: 'instant' });

    $('storefront-header').classList.add('hidden');
    $('portal-header').classList.remove('hidden');
    if ($('btn-open-portal')) $('btn-open-portal').classList.add('hidden');

    document.querySelectorAll('.tab-panel').forEach((panel) => {
      panel.classList.add('hidden');
    });
    if ($('staff-signin-view')) $('staff-signin-view').classList.remove('hidden');

    updatePortalChrome();

    if (syncHash && window.location.hash !== '#portal') {
      history.replaceState(null, '', '#portal');
    }
  }

  async function openStaffPortal(syncHash = true) {
    const storedRole = readStoredStaffRole();
    if (storedRole && !state.staffRole) {
      state.staffRole = storedRole;
    }
    if (state.staffRole && STAFF_ROLES[state.staffRole]) {
      await switchTab(STAFF_ROLES[state.staffRole].tab, syncHash);
    } else {
      await showStaffSignInView(syncHash);
    }
  }

  async function signInStaffRole(role, syncHash = true) {
    const meta = STAFF_ROLES[role];
    if (!meta) {
      await showStaffSignInView(syncHash);
      return;
    }
    persistStaffRole(role);
    if (role === 'kitchen') {
      state.uc3.selectedHubId = 1;
    }
    await switchTab(meta.tab, syncHash);
  }

  async function switchStaffRole() {
    persistStaffRole(null);
    await showStaffSignInView(true);
  }

  async function signOutStaff() {
    persistStaffRole(null);
    await switchTab('uc1', true);
  }

  async function switchTab(tabName, syncHash = true) {
    const isStorefront = tabName === 'uc1';
    if (!isStorefront) {
      const requiredRole = TAB_TO_ROLE[tabName];
      if (!requiredRole) {
        await showStaffSignInView(syncHash);
        return;
      }
      if (!state.staffRole) {
        await showStaffSignInView(syncHash);
        return;
      }
      if (state.staffRole !== requiredRole) {
        tabName = STAFF_ROLES[state.staffRole].tab;
      }
    }

    state.activeTab = tabName;
    setPersonaTheme(tabName);
    window.scrollTo({ top: 0, behavior: 'instant' });

    $('storefront-header').classList.toggle('hidden', !isStorefront);
    $('portal-header').classList.toggle('hidden', isStorefront);
    if ($('btn-open-portal')) $('btn-open-portal').classList.toggle('hidden', !isStorefront);
    if ($('staff-signin-view')) $('staff-signin-view').classList.add('hidden');

    updatePortalChrome();

    document.querySelectorAll('.tab-panel').forEach((panel) => {
      panel.classList.toggle('hidden', panel.id !== `tab-${tabName}`);
    });

    if (syncHash) {
      if (isStorefront) {
        if (window.location.hash) {
          history.replaceState(null, '', window.location.pathname + window.location.search);
        }
      } else {
        const subHash = STAFF_ROLES[state.staffRole]?.hash || '#portal';
        if (window.location.hash !== subHash) {
          history.replaceState(null, '', subHash);
        }
      }
    }

    if (tabName === 'uc1') {
      await refreshHubsCache();
      renderLocationHubCards();
      updateStorefrontChrome();
      updateUC1LiveDistance();
      await loadUC1PendingPayments();
    } else if (tabName === 'uc2') {
      await loadUC2Data();
    } else if (tabName === 'uc3') {
      await refreshHubsCache();
      renderUC3HubSelector();
      await loadUC3Queue();
    } else if (tabName === 'uc4') {
      await loadUC4Filters();
      if (!state.uc4.currentReport) {
        await generateUC4Report();
      } else {
        await loadUC4AuditLogs();
      }
    }
  }

  async function navigateFromHash(syncHash = false) {
    const h = (window.location.hash || '').toLowerCase().replace(/\/+$/, '');
    if (h === '#portal/admin' || h === '#uc2') {
      await signInStaffRole('admin', syncHash);
      return;
    }
    if (h === '#portal/kitchen' || h === '#uc3') {
      await signInStaffRole('kitchen', syncHash);
      return;
    }
    if (h === '#portal/analytics' || h === '#portal/manager' || h === '#uc4') {
      await signInStaffRole('manager', syncHash);
      return;
    }
    if (h === '#portal') {
      await openStaffPortal(syncHash);
      return;
    }
    if (state.activeTab !== 'uc1') {
      await switchTab('uc1', syncHash);
    } else {
      setPersonaTheme('uc1');
      updatePortalChrome();
    }
  }

  async function refreshHubsCache() {
    try {
      const hubs = await apiFetch('/api/uc2/hubs?status_filter=ALL');
      state.hubs = Array.isArray(hubs) ? hubs : [];
    } catch (err) {
      showToast(`Failed to load kitchens: ${err.message}`, 'error');
    }
  }

  // ==========================================================================
  // DEMO & QA DRAWER (MODE 3 — CLOSED BY DEFAULT)
  // ==========================================================================
  function openDemoDrawer() {
    $('demo-drawer').classList.remove('hidden');
  }

  function closeDemoDrawer() {
    $('demo-drawer').classList.add('hidden');
  }

  function toggleDemoDrawer() {
    const drawer = $('demo-drawer');
    if (drawer.classList.contains('hidden')) openDemoDrawer();
    else closeDemoDrawer();
  }

  // ==========================================================================
  // STOREFRONT CHROME, LOCATION MODAL, MAP & MENU (MODE 1)
  // ==========================================================================
  function updateStorefrontChrome() {
    const selectedHub = state.hubs.find((h) => h.hub_id === Number(state.uc1.selectedHubId));
    const address = ($('uc1-address')?.value || '120 Nguyen Hue').trim();
    const district = ($('uc1-district')?.value || 'District 1').trim();
    const shortAddr = address.split(',')[0] || address;

    if ($('header-delivery-summary')) {
      $('header-delivery-summary').textContent = `${shortAddr} · ${district}`;
    }
    if ($('bag-address-preview')) {
      $('bag-address-preview').textContent = address;
    }
    if ($('bag-district-preview')) {
      $('bag-district-preview').textContent = district;
    }

    if (selectedHub) {
      const isQuiet = Boolean(selectedHub.is_quiet_kitchen && selectedHub.operating_status === 'Active');
      const isBusy = selectedHub.operating_status === 'Busy';
      const dist = haversineKm(
        selectedHub.latitude,
        selectedHub.longitude,
        state.uc1.deliveryLat,
        state.uc1.deliveryLng
      );

      const qPct = quietPct(selectedHub.quiet_incentive_rate);
      if ($('header-hub-name')) $('header-hub-name').textContent = shortHubLabel(selectedHub.hub_name);
      if ($('storefront-header-quiet-badge')) {
        $('storefront-header-quiet-badge').textContent = `-${qPct}%`;
        $('storefront-header-quiet-badge').classList.toggle('hidden', !isQuiet);
      }
      if ($('hero-quiet-pill-text')) {
        $('hero-quiet-pill-text').textContent = t('hero_quiet_pill').replace('{pct}', String(qPct));
      }
      if ($('hero-quiet-pill')) $('hero-quiet-pill').classList.toggle('hidden', !isQuiet);

      if ($('bag-hub-name')) $('bag-hub-name').textContent = selectedHub.hub_name;
      if ($('bag-hub-quiet-badge')) {
        $('bag-hub-quiet-badge').textContent = `-${qPct}%`;
        $('bag-hub-quiet-badge').classList.toggle('hidden', !isQuiet);
      }
      if ($('bag-hub-busy-badge')) $('bag-hub-busy-badge').classList.toggle('hidden', !isBusy);
      if ($('bag-hub-distance')) {
        const outOfRange = dist > selectedHub.max_radius_km;
        $('bag-hub-distance').textContent = outOfRange
          ? `${dist.toFixed(2)} km · ${t('oob_badge')}`
          : `${dist.toFixed(2)} km`;
        $('bag-hub-distance').className = outOfRange
          ? 'text-[11px] text-[#E11D48] font-mono tabular-nums font-semibold'
          : 'text-[11px] text-[#78716C] font-mono tabular-nums';
      }
    }

    // Header Cart Badge
    const entries = Object.values(state.uc1.cart);
    const totalQty = entries.reduce((sum, e) => sum + e.quantity, 0);
    const subtotal = entries.reduce((sum, e) => sum + Number(e.item.unit_price) * e.quantity, 0);
    const cartBadge = $('header-cart-badge');
    if (cartBadge) {
      cartBadge.textContent = totalQty > 0 ? `${totalQty} · ${formatVND(subtotal)}` : '0';
    }
  }

  function openLocationModal() {
    $('location-modal').classList.remove('hidden');
    renderLocationHubCards();
    updateUC1LiveDistance();
    setTimeout(() => {
      initUC1Map();
      if (state.uc1.map) {
        state.uc1.map.invalidateSize();
        renderUC1MapLayers();
        const selectedHub = state.hubs.find((h) => h.hub_id === Number(state.uc1.selectedHubId));
        if (selectedHub) {
          const bounds = L.latLngBounds(
            [selectedHub.latitude, selectedHub.longitude],
            [state.uc1.deliveryLat, state.uc1.deliveryLng]
          );
          state.uc1.map.fitBounds(bounds.pad(0.35), { maxZoom: 13 });
        }
      }
    }, 60);
  }

  function closeLocationModal() {
    $('location-modal').classList.add('hidden');
    updateStorefrontChrome();
  }

  function initUC1Map() {
    if (state.uc1.map || typeof L === 'undefined') return;
    const el = $('uc1-map');
    if (!el) return;

    const map = L.map('uc1-map', { zoomControl: true }).setView([10.7725, 106.6980], 12);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    }).addTo(map);

    const deliveryIcon = L.divIcon({
      className: '',
      html: '<div class="delivery-map-pin"><span>📍</span></div>',
      iconSize: [32, 32],
      iconAnchor: [16, 32],
    });

    const marker = L.marker([state.uc1.deliveryLat, state.uc1.deliveryLng], {
      draggable: true,
      icon: deliveryIcon,
      zIndexOffset: 500,
    }).addTo(map);

    marker.bindTooltip('Delivery Pin (Drag me)', { direction: 'top', offset: [0, -28] });

    marker.on('dragend', () => {
      const pos = marker.getLatLng();
      setDeliveryCoords(pos.lat, pos.lng, null, null);
    });

    map.on('click', (ev) => {
      setDeliveryCoords(ev.latlng.lat, ev.latlng.lng, null, null);
    });

    state.uc1.map = map;
    state.uc1.deliveryMarker = marker;
    renderUC1MapLayers();
  }

  function renderUC1MapLayers() {
    const map = state.uc1.map;
    if (!map || typeof L === 'undefined') return;

    state.uc1.hubMarkers.forEach((m) => m.remove());
    state.uc1.hubMarkers = [];
    if (state.uc1.radiusCircle) {
      state.uc1.radiusCircle.remove();
      state.uc1.radiusCircle = null;
    }
    if (state.uc1.distanceLine) {
      state.uc1.distanceLine.remove();
      state.uc1.distanceLine = null;
    }

    const selectedHub = state.hubs.find((h) => h.hub_id === Number(state.uc1.selectedHubId));

    state.hubs.forEach((hub) => {
      if (hub.is_archived) return;
      let bg = '#2563EB';
      if (hub.operating_status === 'Busy') bg = '#E11D48';
      else if (hub.operating_status === 'Inactive') bg = '#D97706';
      else if (hub.is_quiet_kitchen) bg = '#0F766E';

      const isSelected = selectedHub && hub.hub_id === selectedHub.hub_id;
      const pinIcon = L.divIcon({
        className: '',
        html: `<div class="hub-map-pin" style="background:${bg};${isSelected ? 'transform:scale(1.18);outline:3px solid #1C1917;' : ''}">H${hub.hub_id}</div>`,
        iconSize: [28, 28],
        iconAnchor: [14, 14],
      });

      const m = L.marker([hub.latitude, hub.longitude], { icon: pinIcon }).addTo(map);
      m.bindPopup(`
        <div style="font-family:Inter,sans-serif;font-size:12px;line-height:1.45;">
          <strong>${escapeHtml(hub.hub_name)}</strong><br/>
          Status: <b>${escapeHtml(hub.operating_status)}</b> (${hub.active_orders_count}/${hub.max_concurrent_orders})<br/>
          ${hub.is_quiet_kitchen ? `<span style="color:#0F766E;font-weight:700;">⚡ Off-Peak -${quietPct(hub.quiet_incentive_rate)}% Off</span><br/>` : ''}
          Radius: ${hub.max_radius_km} km
        </div>
      `);
      m.on('click', () => {
        if (state.uc1.selectedHubId !== hub.hub_id) {
          selectUC1Hub(hub.hub_id);
        }
      });
      state.uc1.hubMarkers.push(m);
    });

    if (selectedHub) {
      const dist = haversineKm(
        selectedHub.latitude,
        selectedHub.longitude,
        state.uc1.deliveryLat,
        state.uc1.deliveryLng
      );
      const outOfRange = dist > selectedHub.max_radius_km;
      const stroke = outOfRange ? '#E11D48' : '#0F766E';

      state.uc1.radiusCircle = L.circle([selectedHub.latitude, selectedHub.longitude], {
        radius: selectedHub.max_radius_km * 1000,
        color: stroke,
        weight: 2,
        dashArray: '6 6',
        fillColor: stroke,
        fillOpacity: 0.08,
      }).addTo(map);

      state.uc1.distanceLine = L.polyline(
        [
          [selectedHub.latitude, selectedHub.longitude],
          [state.uc1.deliveryLat, state.uc1.deliveryLng],
        ],
        {
          color: outOfRange ? '#E11D48' : '#00B14F',
          weight: 2.5,
          dashArray: '7 7',
          opacity: 0.9,
        }
      ).addTo(map);
    }

    if (state.uc1.deliveryMarker) {
      state.uc1.deliveryMarker.setLatLng([state.uc1.deliveryLat, state.uc1.deliveryLng]);
    }
  }

  function setDeliveryCoords(lat, lng, address, district, panMap = false) {
    state.uc1.deliveryLat = Number(lat.toFixed(4));
    state.uc1.deliveryLng = Number(lng.toFixed(4));
    if ($('uc1-coords-readout')) {
      $('uc1-coords-readout').textContent = `${state.uc1.deliveryLat.toFixed(4)}, ${state.uc1.deliveryLng.toFixed(4)}`;
    }
    if (address !== null && address !== undefined && $('uc1-address')) $('uc1-address').value = address;
    if (district !== null && district !== undefined && $('uc1-district')) $('uc1-district').value = district;

    if (state.uc1.deliveryMarker) {
      state.uc1.deliveryMarker.setLatLng([state.uc1.deliveryLat, state.uc1.deliveryLng]);
    }
    if (panMap && state.uc1.map) {
      const selectedHub = state.hubs.find((h) => h.hub_id === Number(state.uc1.selectedHubId));
      if (selectedHub) {
        const bounds = L.latLngBounds(
          [selectedHub.latitude, selectedHub.longitude],
          [state.uc1.deliveryLat, state.uc1.deliveryLng]
        );
        state.uc1.map.fitBounds(bounds.pad(0.35), { maxZoom: 13 });
      } else {
        state.uc1.map.setView([state.uc1.deliveryLat, state.uc1.deliveryLng], 12);
      }
    }
    invalidateUC1Quote();
    updateUC1LiveDistance();
    renderLocationHubCards();
    renderUC1MapLayers();
    updateStorefrontChrome();
  }

  function updateUC1LiveDistance() {
    const selectedHub = state.hubs.find((h) => h.hub_id === Number(state.uc1.selectedHubId));
    const valEl = $('uc1-live-distance-val');
    const stEl = $('uc1-live-distance-status');
    const floatBadge = $('uc1-map-floating-badge');
    const floatText = $('uc1-map-badge-text');
    if (!selectedHub) return;

    const dist = haversineKm(
      selectedHub.latitude,
      selectedHub.longitude,
      state.uc1.deliveryLat,
      state.uc1.deliveryLng
    );
    if (valEl) valEl.textContent = `${dist.toFixed(2)} km`;

    const ok = dist <= selectedHub.max_radius_km;
    if (stEl) {
      stEl.textContent = ok
        ? `${t('within_radius')} ${selectedHub.max_radius_km} km`
        : `${t('outside_radius')} ${selectedHub.max_radius_km} km`;
      stEl.className = ok
        ? 'text-[11px] font-semibold px-2 py-0.5 rounded-full bg-[#CCFBF1] text-[#0F766E]'
        : 'text-[11px] font-semibold px-2 py-0.5 rounded-full bg-rose-100 text-[#E11D48]';
    }

    if (floatBadge && floatText) {
      floatBadge.className = `map-floating-badge tabular-nums ${ok ? 'is-eligible' : 'is-oob'}`;
      floatText.textContent = `${dist.toFixed(2)} km • ${ok ? t('eligible_badge') : t('oob_badge')}`;
    }
  }

  function renderLocationHubCards() {
    const wrap = $('location-hub-cards');
    if (!wrap) return;
    const activeHubs = state.hubs.filter((h) => !h.is_archived);
    if (activeHubs.length === 0) {
      wrap.innerHTML = `<div class="text-xs text-[#78716C] py-4 text-center">No kitchens available.</div>`;
      return;
    }

    wrap.innerHTML = activeHubs.map((hub) => {
      const isSelected = Number(state.uc1.selectedHubId) === hub.hub_id;
      const dist = haversineKm(hub.latitude, hub.longitude, state.uc1.deliveryLat, state.uc1.deliveryLng);
      const outOfRange = dist > hub.max_radius_km;
      const pct = Math.min(100, Math.max(0, Number(hub.utilization_pct || 0)));
      const isQuiet = Boolean(hub.is_quiet_kitchen && hub.operating_status === 'Active');
      const isBusy = hub.operating_status === 'Busy';
      const isInactive = hub.operating_status === 'Inactive';

      let badgeHtml = `<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-blue-50 text-blue-700">Open</span>`;
      let barColor = '#2563EB';
      if (isQuiet) {
        badgeHtml = `<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-[#CCFBF1] text-[#0F766E]">⚡ Quiet -${quietPct(hub.quiet_incentive_rate)}%</span>`;
        barColor = '#10B981';
      } else if (isBusy) {
        badgeHtml = `<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-rose-100 text-[#E11D48]">Busy</span>`;
        barColor = '#E11D48';
      } else if (isInactive) {
        badgeHtml = `<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-amber-100 text-amber-800">Closed</span>`;
        barColor = '#D97706';
      }

      return `
        <button type="button" data-loc-hub="${hub.hub_id}" class="loc-hub-card ${isSelected ? 'selected' : ''}">
          <div class="flex items-start justify-between gap-2">
            <div class="min-w-0">
              <div class="font-display font-bold text-xs text-[#1C1917] truncate">${escapeHtml(hub.hub_name)}</div>
              <div class="text-[11px] text-[#78716C] truncate">${escapeHtml(hub.district)}</div>
            </div>
            ${badgeHtml}
          </div>
          <div class="mt-2 flex items-center justify-between gap-2 text-[11px]">
            <span class="font-mono tabular-nums ${outOfRange ? 'text-[#E11D48] font-bold' : 'text-[#57534E]'}">
              ${dist.toFixed(2)} km ${outOfRange ? '· Out of range' : ''}
            </span>
            <span class="font-mono tabular-nums text-[#78716C]">${hub.active_orders_count}/${hub.max_concurrent_orders} orders</span>
          </div>
          <div class="mt-1.5 w-full h-1.5 rounded-full bg-stone-200 overflow-hidden">
            <div class="h-full rounded-full transition-all" style="width:${pct}%;background:${barColor};"></div>
          </div>
        </button>
      `;
    }).join('');

    wrap.querySelectorAll('[data-loc-hub]').forEach((btn) => {
      btn.addEventListener('click', () => {
        selectUC1Hub(Number(btn.dataset.locHub));
      });
    });
  }

  async function selectUC1Hub(hubId) {
    state.uc1.selectedHubId = Number(hubId);
    invalidateUC1Quote();
    updateUC1LiveDistance();
    renderLocationHubCards();
    renderUC1MapLayers();
    updateStorefrontChrome();
    await loadUC1Menu(state.uc1.selectedHubId);
  }

  async function loadUC1Menu(hubId) {
    try {
      const menu = await apiFetch(`/api/catalog/hubs/${hubId}/menu`);
      state.uc1.menu = Array.isArray(menu) ? menu : [];
      let removedCount = 0;
      Object.keys(state.uc1.cart).forEach((idStr) => {
        const item = state.uc1.menu.find((m) => m.menu_item_id === Number(idStr));
        if (!item || !item.is_available) {
          delete state.uc1.cart[idStr];
          state.uc1.expandedNoteIds.delete(Number(idStr));
          removedCount += 1;
        } else {
          state.uc1.cart[idStr].item = item;
        }
      });
      if (removedCount > 0) {
        showToast(`${removedCount} unavailable dish(es) removed after switching kitchen.`, 'warning');
      }
      renderUC1BrandFilters();
      renderUC1Menu();
      renderUC1Cart();
      updateStorefrontChrome();
    } catch (err) {
      showToast(`Could not load kitchen menu: ${err.message}`, 'error');
    }
  }

  function renderUC1BrandFilters() {
    const wrap = $('uc1-brand-filters');
    if (!wrap) return;
    const brands = new Map();
    state.uc1.menu.forEach((m) => {
      if (!brands.has(m.brand_id)) {
        brands.set(m.brand_id, {
          id: m.brand_id,
          name: state.lang === 'vi' ? m.brand_name_vi : m.brand_name_en,
          meta: getBrandVisualMeta(m),
        });
      }
    });

    const buttons = [
      `<button type="button" class="brand-pill ${state.uc1.selectedBrandId === 'ALL' ? 'active' : ''}" data-brand="ALL">${escapeHtml(t('all_brands'))}</button>`,
    ];
    brands.forEach((b) => {
      const active = String(state.uc1.selectedBrandId) === String(b.id);
      const activeStyle = active ? `style="background:${b.meta.color};border-color:${b.meta.color};color:#FFFFFF;"` : '';
      buttons.push(
        `<button type="button" class="brand-pill ${active ? 'active' : ''}" data-brand="${b.id}" ${activeStyle}>${b.meta.icon} ${escapeHtml(b.name)}</button>`
      );
    });
    wrap.innerHTML = buttons.join('');
    wrap.querySelectorAll('.brand-pill').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.uc1.selectedBrandId = btn.dataset.brand;
        renderUC1BrandFilters();
        renderUC1Menu();
      });
    });
  }

  function renderUC1Menu() {
    const grid = $('uc1-menu-grid');
    if (!grid) return;

    const queryNorm = normalizeSearch(state.uc1.searchQuery.trim());
    const items = state.uc1.menu.filter((m) => {
      const brandMatch = state.uc1.selectedBrandId === 'ALL' || String(m.brand_id) === String(state.uc1.selectedBrandId);
      if (!brandMatch) return false;
      if (!queryNorm) return true;
      const haystack = normalizeSearch([
        m.item_name_en,
        m.item_name_vi,
        m.description_en,
        m.description_vi,
        m.brand_name_en,
        m.brand_name_vi,
        m.cuisine_tag,
      ].join(' '));
      return haystack.includes(queryNorm);
    });

    if ($('menu-results-count')) {
      $('menu-results-count').textContent = state.lang === 'vi'
        ? `${items.length} món`
        : `${items.length} ${items.length === 1 ? 'dish' : 'dishes'}`;
    }

    if (items.length === 0) {
      grid.innerHTML = `
        <div class="col-span-full py-12 px-4 text-center rounded-2xl bg-white border border-[#E2ECE7]">
          <p class="text-sm font-semibold text-[#1C1917]">No dishes match your search.</p>
          <button type="button" id="btn-reset-menu-filter" class="mt-3 btn-outline text-xs py-1.5 px-3">Show all dishes</button>
        </div>
      `;
      if ($('btn-reset-menu-filter')) {
        $('btn-reset-menu-filter').addEventListener('click', () => {
          state.uc1.selectedBrandId = 'ALL';
          state.uc1.searchQuery = '';
          if ($('menu-search-input')) $('menu-search-input').value = '';
          if ($('btn-clear-search')) $('btn-clear-search').classList.add('hidden');
          renderUC1BrandFilters();
          renderUC1Menu();
        });
      }
      return;
    }

    grid.innerHTML = items.map((m) => {
      const name = state.lang === 'vi' ? m.item_name_vi : m.item_name_en;
      const altName = state.lang === 'vi' ? m.item_name_en : m.item_name_vi;
      const desc = state.lang === 'vi' ? m.description_vi : m.description_en;
      const brand = state.lang === 'vi' ? m.brand_name_vi : m.brand_name_en;
      const cartEntry = state.uc1.cart[m.menu_item_id];
      const qty = cartEntry ? cartEntry.quantity : 0;
      const oos = !m.is_available;
      const brandMeta = getBrandVisualMeta(m);

      return `
        <article class="menu-card ${oos ? 'menu-card-oos' : ''} ${qty > 0 ? 'in-cart' : ''}">
          <!-- Dish Photography (aspect-[4/3] with graceful brand culinary fallback) -->
          <div class="menu-card-photo-wrap" style="background:${brandMeta.gradient};">
            <div class="absolute inset-0 flex flex-col items-center justify-center text-white/90 select-none pointer-events-none">
              <span class="text-4xl drop-shadow">${brandMeta.icon}</span>
              <span class="text-[10px] font-bold uppercase tracking-widest mt-1.5 opacity-80">${escapeHtml(brand)}</span>
            </div>
            <img src="/static/assets/food/item_${m.menu_item_id}.webp"
                 loading="lazy"
                 alt="${escapeHtml(name)}"
                 class="menu-card-photo relative z-10 w-full aspect-[4/3] object-cover"
                 onerror="this.style.opacity='0'" />
            <div class="absolute top-2.5 left-2.5 z-20 flex items-center gap-1.5">
              <span class="inline-flex items-center gap-1 text-[10px] font-bold px-2.5 py-1 rounded-full bg-white/95 backdrop-blur-sm shadow-sm border"
                    style="color:${brandMeta.color};border-color:${brandMeta.border};">
                <span>${brandMeta.icon}</span>
                <span>${escapeHtml(brand)}</span>
              </span>
            </div>
            ${oos ? `
              <div class="absolute inset-0 z-20 bg-stone-900/45 flex items-center justify-center">
                <span class="px-3 py-1 rounded-full text-xs font-bold bg-white text-[#E11D48] shadow-md">${escapeHtml(t('out_of_stock'))}</span>
              </div>
            ` : ''}
          </div>

          <!-- Dish Content -->
          <div class="p-4 flex-1 flex flex-col justify-between gap-3">
            <div>
              <h3 class="font-display font-bold text-[15px] text-[#1C1917] leading-snug">${escapeHtml(name)}</h3>
              <p class="text-[11px] font-medium text-[#78716C] mt-0.5 truncate">${escapeHtml(altName)}</p>
              <p class="text-xs text-[#78716C] mt-1.5 line-clamp-2 leading-relaxed">${escapeHtml(desc)}</p>
            </div>

            <div class="flex items-center justify-between gap-2 pt-2.5 border-t border-[#E2ECE7]">
              <span class="font-mono font-bold tabular-nums text-[15px] text-[#1C1917]">${formatVND(m.unit_price)}</span>
              ${oos
                ? `<button type="button" disabled class="px-3 py-1.5 rounded-full text-xs font-semibold bg-stone-200 text-stone-500 cursor-not-allowed">${escapeHtml(t('out_of_stock'))}</button>`
                : qty === 0
                  ? `<button type="button" data-add="${m.menu_item_id}" class="btn-primary text-xs py-1.5 px-4 rounded-full">+ ${escapeHtml(t('add_to_cart'))}</button>`
                  : `<div class="inline-flex items-center gap-1 bg-[#F7FAF8] rounded-full p-0.5 border border-[#E2ECE7]">
                      <button type="button" data-dec="${m.menu_item_id}" class="w-7 h-7 rounded-full bg-white hover:bg-stone-100 border border-[#E2ECE7] font-bold text-[#1C1917] cursor-pointer">−</button>
                      <span class="w-6 text-center font-mono tabular-nums text-xs font-bold text-[#1C1917]">${qty}</span>
                      <button type="button" data-inc="${m.menu_item_id}" class="w-7 h-7 rounded-full bg-[#00B14F] hover:bg-[#009944] font-bold text-white cursor-pointer">+</button>
                    </div>`
              }
            </div>
          </div>
        </article>
      `;
    }).join('');

    grid.querySelectorAll('[data-add]').forEach((b) => b.addEventListener('click', () => updateCartQty(Number(b.dataset.add), 1)));
    grid.querySelectorAll('[data-inc]').forEach((b) => b.addEventListener('click', () => updateCartQty(Number(b.dataset.inc), 1)));
    grid.querySelectorAll('[data-dec]').forEach((b) => b.addEventListener('click', () => updateCartQty(Number(b.dataset.dec), -1)));
  }

  function updateCartQty(menuItemId, delta) {
    const item = state.uc1.menu.find((m) => m.menu_item_id === menuItemId);
    if (!item || !item.is_available) return;
    const current = state.uc1.cart[menuItemId];
    const nextQty = (current ? current.quantity : 0) + delta;
    if (nextQty <= 0) {
      delete state.uc1.cart[menuItemId];
      state.uc1.expandedNoteIds.delete(menuItemId);
    } else {
      state.uc1.cart[menuItemId] = {
        item,
        quantity: nextQty,
        notes: current ? current.notes : '',
      };
    }
    invalidateUC1Quote();
    renderUC1Menu();
    renderUC1Cart();
    updateStorefrontChrome();
  }

  function renderUC1Cart() {
    const wrap = $('uc1-cart-items');
    if (!wrap) return;
    const entries = Object.values(state.uc1.cart);
    const hasItems = entries.length > 0;

    if ($('btn-clear-cart')) $('btn-clear-cart').classList.toggle('hidden', !hasItems);
    if ($('bag-prequote-summary')) $('bag-prequote-summary').classList.toggle('hidden', !hasItems);
    if ($('btn-request-quote')) $('btn-request-quote').disabled = !hasItems;

    if (!hasItems) {
      wrap.innerHTML = `<div class="p-4 rounded-xl bg-[#F7FAF8] border border-dashed border-[#E2ECE7] text-xs text-[#78716C] text-center leading-relaxed">${escapeHtml(t('cart_empty'))}</div>`;
      return;
    }

    const subtotal = entries.reduce((sum, e) => sum + Number(e.item.unit_price) * e.quantity, 0);
    if ($('bag-prequote-subtotal')) $('bag-prequote-subtotal').textContent = formatVND(subtotal);

    // Group entries neatly by virtual brand
    const groups = new Map();
    entries.forEach((entry) => {
      const bid = entry.item.brand_id;
      if (!groups.has(bid)) {
        groups.set(bid, {
          brandName: state.lang === 'vi' ? entry.item.brand_name_vi : entry.item.brand_name_en,
          meta: getBrandVisualMeta(entry.item),
          items: [],
        });
      }
      groups.get(bid).items.push(entry);
    });

    wrap.innerHTML = Array.from(groups.values()).map((g) => `
      <div class="space-y-1.5">
        <div class="flex items-center gap-1.5 px-1 text-[10.5px] font-bold uppercase tracking-wider" style="color:${g.meta.color};">
          <span>${g.meta.icon}</span>
          <span>${escapeHtml(g.brandName)}</span>
        </div>
        ${g.items.map(({ item, quantity, notes }) => {
          const name = state.lang === 'vi' ? item.item_name_vi : item.item_name_en;
          const lineTotal = Number(item.unit_price) * quantity;
          const noteOpen = state.uc1.expandedNoteIds.has(item.menu_item_id) || Boolean(notes);
          return `
            <div class="p-2.5 rounded-xl bg-[#F7FAF8] border border-[#E2ECE7] text-xs space-y-1.5">
              <div class="flex items-center justify-between gap-2">
                <div class="min-w-0 flex-1">
                  <div class="font-semibold text-[#1C1917] truncate">${escapeHtml(name)}</div>
                  <div class="flex items-center gap-2 mt-1">
                    <div class="inline-flex items-center gap-1 bg-white rounded-full p-0.5 border border-[#E2ECE7]">
                      <button type="button" data-cart-dec="${item.menu_item_id}" class="w-5 h-5 rounded-full hover:bg-stone-100 font-bold text-[#1C1917] cursor-pointer">−</button>
                      <span class="w-5 text-center font-mono tabular-nums text-[11px] font-bold text-[#1C1917]">${quantity}</span>
                      <button type="button" data-cart-inc="${item.menu_item_id}" class="w-5 h-5 rounded-full bg-[#00B14F] hover:bg-[#009944] text-white font-bold cursor-pointer">+</button>
                    </div>
                    <button type="button" data-toggle-note="${item.menu_item_id}" class="text-[11px] font-medium text-[#009944] hover:underline cursor-pointer">
                      ${notes ? escapeHtml(t('item_edit_note')) : escapeHtml(t('item_add_note'))}
                    </button>
                  </div>
                </div>
                <div class="text-right shrink-0">
                  <div class="font-mono font-bold tabular-nums text-[#1C1917]">${formatVND(lineTotal)}</div>
                </div>
              </div>
              ${noteOpen ? `
                <input type="text" data-note="${item.menu_item_id}" value="${escapeHtml(notes || '')}"
                       placeholder="${escapeHtml(t('item_note_placeholder'))}"
                       class="w-full px-2.5 py-1.5 text-[11px] rounded-lg border border-[#E2ECE7] bg-white focus:border-[#00B14F] outline-none" />
              ` : ''}
            </div>
          `;
        }).join('')}
      </div>
    `).join('');

    wrap.querySelectorAll('[data-cart-inc]').forEach((b) => b.addEventListener('click', () => updateCartQty(Number(b.dataset.cartInc), 1)));
    wrap.querySelectorAll('[data-cart-dec]').forEach((b) => b.addEventListener('click', () => updateCartQty(Number(b.dataset.cartDec), -1)));
    wrap.querySelectorAll('[data-toggle-note]').forEach((b) => {
      b.addEventListener('click', () => {
        const id = Number(b.dataset.toggleNote);
        if (state.uc1.expandedNoteIds.has(id)) {
          if (!state.uc1.cart[id]?.notes) state.uc1.expandedNoteIds.delete(id);
        } else {
          state.uc1.expandedNoteIds.add(id);
        }
        renderUC1Cart();
      });
    });
    wrap.querySelectorAll('[data-note]').forEach((inp) => {
      inp.addEventListener('input', () => {
        const id = Number(inp.dataset.note);
        if (state.uc1.cart[id]) {
          state.uc1.cart[id].notes = inp.value;
          invalidateUC1Quote();
        }
      });
    });
  }

  function invalidateUC1Quote() {
    state.uc1.activeQuote = null;
    if ($('uc1-quote-result')) $('uc1-quote-result').classList.add('hidden');
    if ($('uc1-quote-error')) $('uc1-quote-error').classList.add('hidden');
    if ($('uc1-voucher-error')) $('uc1-voucher-error').classList.add('hidden');
    if ($('btn-submit-order')) $('btn-submit-order').disabled = true;
  }

  function setCustomerType(type) {
    state.uc1.customerType = type;
    $('btn-cust-local').classList.toggle('active', type === 'LOCAL');
    $('btn-cust-tourist').classList.toggle('active', type === 'TOURIST');
    $('uc1-local-fields').classList.toggle('hidden', type !== 'LOCAL');
    $('uc1-tourist-fields').classList.toggle('hidden', type !== 'TOURIST');
    updateAllowedChannelsUI();
    invalidateUC1Quote();
  }

  function updateAllowedChannelsUI() {
    const isLocal = state.uc1.customerType === 'LOCAL';
    const allowedAll = isLocal ? ['CASH', 'VNPAY', 'MOMO'] : ['CASH', 'VISA', 'MASTERCARD'];
    if ($('uc1-allowed-channels-badges')) {
      $('uc1-allowed-channels-badges').innerHTML = allowedAll
        .map((ch) => `<span class="px-1.5 py-0.5 rounded bg-[#F7FAF8] border border-[#E2ECE7] font-mono text-[10px] font-semibold text-[#57534E]">${ch}</span>`)
        .join('');
    }

    const channelSel = $('uc1-pay-channel');
    if (channelSel) {
      const isCod = state.uc1.paymentMethod === 'COD';
      const channels = isCod ? ['CASH'] : (isLocal ? ['VNPAY', 'MOMO'] : ['VISA', 'MASTERCARD']);
      channelSel.innerHTML = channels.map((c) => `<option value="${c}">${c}</option>`).join('');
    }
  }

  function setPaymentMethod(method) {
    state.uc1.paymentMethod = method;
    $('btn-pay-cod').classList.toggle('active', method === 'COD');
    $('btn-pay-online').classList.toggle('active', method === 'ONLINE');
    updateAllowedChannelsUI();
  }

  async function requestUC1Quotation() {
    const entries = Object.values(state.uc1.cart);
    if (entries.length === 0) {
      showToast('Please add at least one dish to your bag first.', 'warning');
      return;
    }

    const isLocal = state.uc1.customerType === 'LOCAL';
    const customerName = (isLocal ? $('uc1-local-name').value : $('uc1-tourist-name').value).trim();
    if (!customerName) {
      showToast('Please enter a recipient name.', 'warning');
      return;
    }
    const deliveryAddress = $('uc1-address').value.trim();
    if (deliveryAddress.length < 3) {
      showToast('Please enter a valid delivery address.', 'warning');
      return;
    }

    const payload = {
      customer_id: isLocal ? 9001 : 9002,
      customer_type: state.uc1.customerType,
      customer_name: customerName,
      customer_phone: isLocal ? ($('uc1-local-phone').value.trim() || null) : null,
      customer_passport: !isLocal ? ($('uc1-tourist-passport').value.trim() || null) : null,
      hotel_name: !isLocal ? ($('uc1-tourist-hotel').value.trim() || null) : null,
      room_number: !isLocal ? ($('uc1-tourist-room').value.trim() || null) : null,
      hub_id: Number(state.uc1.selectedHubId),
      items: entries.map(({ item, quantity, notes }) => ({
        menu_item_id: item.menu_item_id,
        quantity,
        item_notes: notes || '',
      })),
      delivery_address: deliveryAddress,
      delivery_district: $('uc1-district').value.trim() || 'District 1',
      delivery_lat: state.uc1.deliveryLat,
      delivery_lng: state.uc1.deliveryLng,
    };

    const btn = $('btn-request-quote');
    btn.disabled = true;
    try {
      const quote = await apiFetch('/api/uc1/quotations', {
        method: 'POST',
        body: JSON.stringify(payload),
      });
      renderUC1Quote(quote);
    } catch (err) {
      showToast(`Could not calculate order total: ${err.message}`, 'error');
    } finally {
      btn.disabled = Object.values(state.uc1.cart).length === 0;
    }
  }

  function renderUC1Quote(quote, options = {}) {
    const { silent = false } = options;
    const errBox = $('uc1-quote-error');
    const okBox = $('uc1-quote-result');
    const vErrBox = $('uc1-voucher-error');
    if (vErrBox) vErrBox.classList.add('hidden');

    if (!quote.eligible) {
      state.uc1.activeQuote = null;
      okBox.classList.add('hidden');
      errBox.classList.remove('hidden');
      if ($('btn-submit-order')) $('btn-submit-order').disabled = true;

      const titleMap = {
        OUT_OF_RADIUS: 'Outside Delivery Radius',
        HUB_OVERLOADED: 'Kitchen Currently Busy',
        HUB_INACTIVE: 'Kitchen Closed',
        HUB_ARCHIVED: 'Kitchen Unavailable',
        ITEM_UNAVAILABLE_AT_HUB: 'Dish Sold Out at This Kitchen',
      };
      $('uc1-quote-err-title').textContent = titleMap[quote.error_code] || 'Kitchen Unavailable';
      $('uc1-quote-err-reason').textContent = quote.error_reason || 'Selected kitchen cannot fulfil this order.';

      const altWrap = $('uc1-alt-hubs-wrap');
      const altList = $('uc1-alt-hubs-list');
      const alts = Array.isArray(quote.alternative_quiet_hubs) ? quote.alternative_quiet_hubs : [];
      if (alts.length > 0) {
        altWrap.classList.remove('hidden');
        altList.innerHTML = alts.map((h) => `
          <button type="button" data-switch-hub="${h.hub_id}"
                  class="w-full text-left p-2.5 rounded-xl bg-white hover:bg-[#E6F9EE]/60 border border-[#E2ECE7] hover:border-[#00B14F] flex items-center justify-between gap-2 transition cursor-pointer">
            <div class="min-w-0">
              <div class="text-xs font-bold text-[#1C1917] truncate">${escapeHtml(h.hub_name)}</div>
              <div class="text-[11px] text-[#78716C] tabular-nums">
                ${escapeHtml(h.district)} • ${h.distance_km != null ? `${Number(h.distance_km).toFixed(2)} km` : ''}
              </div>
            </div>
            <div class="flex items-center gap-1.5 shrink-0">
              ${h.is_quiet_kitchen ? `<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-[#E6F9EE] text-[#009944] border border-[#A7F3D0]">-${quietPct(h.quiet_incentive_rate)}%</span>` : ''}
              <span class="text-xs font-bold text-[#00B14F]">Switch →</span>
            </div>
          </button>
        `).join('');

        altList.querySelectorAll('[data-switch-hub]').forEach((b) => {
          b.addEventListener('click', async () => {
            const targetHubId = Number(b.dataset.switchHub);
            await selectUC1Hub(targetHubId);
            if (Object.values(state.uc1.cart).length > 0) {
              await requestUC1Quotation();
            }
          });
        });
      } else {
        altWrap.classList.add('hidden');
      }
      return;
    }

    // Eligible quotation
    state.uc1.activeQuote = quote;
    errBox.classList.add('hidden');
    okBox.classList.remove('hidden');
    if ($('btn-submit-order')) $('btn-submit-order').disabled = false;

    $('uc1-q-hub-meta').textContent = `${shortHubLabel(quote.hub_name)} · ${Number(quote.distance_km).toFixed(2)} km`;
    $('uc1-q-subtotal').textContent = formatVND(quote.subtotal_amount);
    $('uc1-q-dist').textContent = `(${Number(quote.distance_km).toFixed(2)} km)`;
    $('uc1-q-fee').textContent = formatVND(quote.delivery_fee);

    const quietAmt = Number(quote.quiet_discount || 0);
    const quoteQuietPct = quietPct(quote.quiet_incentive_rate);
    if ($('uc1-q-quiet-label')) {
      $('uc1-q-quiet-label').textContent = t('lbl_quiet_discount').replace('{pct}', String(quoteQuietPct));
    }
    $('uc1-q-quiet-row').classList.toggle('hidden', quietAmt <= 0);
    $('uc1-q-quiet').textContent = `-${formatVND(quietAmt)}`;

    const voucherAmt = Number(quote.voucher_discount || 0);
    $('uc1-q-voucher-row').classList.toggle('hidden', voucherAmt <= 0);
    $('uc1-q-voucher-code').textContent = quote.voucher_code || '';
    $('uc1-q-voucher').textContent = `-${formatVND(voucherAmt)}`;

    $('uc1-q-total').textContent = formatVND(quote.final_total);
    updateAllowedChannelsUI();

    if (!silent) {
      showToast('Total updated — ready to place order.', 'success', 2600);
    }
  }

  async function applyUC1Voucher() {
    if (!state.uc1.activeQuote || !state.uc1.activeQuote.order_id) {
      showToast('Click "Review Total & Checkout" first to apply a promo code.', 'warning');
      return;
    }
    const vErrBox = $('uc1-voucher-error');
    if (vErrBox) vErrBox.classList.add('hidden');

    const code = $('uc1-voucher-input').value.trim().toUpperCase();
    if (!code) {
      if (vErrBox) {
        vErrBox.textContent = 'Please enter a promo code.';
        vErrBox.classList.remove('hidden');
      }
      return;
    }

    try {
      const updatedQuote = await apiFetch(`/api/uc1/orders/${state.uc1.activeQuote.order_id}/voucher`, {
        method: 'POST',
        body: JSON.stringify({ voucher_code: code }),
      });
      if (!updatedQuote.eligible) {
        // Inline rose error WITHOUT clearing active quote or showing a false toast
        const msg = updatedQuote.error_reason || `Promo code '${code}' is invalid or cannot be applied.`;
        if (vErrBox) {
          vErrBox.textContent = msg;
          vErrBox.classList.remove('hidden');
        }
        return;
      }
      renderUC1Quote(updatedQuote, { silent: true });
      showToast(`Promo code ${code} applied!`, 'success');
    } catch (err) {
      // Inline rose error WITHOUT clearing active quote or showing a false toast
      if (vErrBox) {
        vErrBox.textContent = err.message;
        vErrBox.classList.remove('hidden');
      }
    }
  }

  async function submitUC1Order() {
    if (!state.uc1.activeQuote || !state.uc1.activeQuote.order_id) {
      showToast('Click "Review Total & Checkout" before placing your order.', 'warning');
      return;
    }
    const orderId = state.uc1.activeQuote.order_id;
    const payload = {
      payment_method: state.uc1.paymentMethod,
      payment_channel: $('uc1-pay-channel').value,
      simulate_gateway_result: state.uc1.paymentMethod === 'ONLINE' ? getGatewaySimResult() : 'APPROVED',
    };

    const btn = $('btn-submit-order');
    btn.disabled = true;
    try {
      const conf = await apiFetch(`/api/uc1/orders/${orderId}/submit`, {
        method: 'POST',
        body: JSON.stringify(payload),
      });
      state.uc4.currentReport = null;

      // Clear active draft bag cleanly after submission so order cannot be double-submitted
      state.uc1.cart = {};
      state.uc1.expandedNoteIds.clear();
      invalidateUC1Quote();
      if ($('uc1-voucher-input')) $('uc1-voucher-input').value = '';
      renderUC1Menu();
      renderUC1Cart();
      updateStorefrontChrome();

      renderUC1Receipt(conf);
      await loadUC1PendingPayments();

      if (conf.order_status === 'PendingPayment') {
        showToast('Online payment declined — you can retry within 10 minutes.', 'warning');
      } else {
        showToast('Order placed! Sent to kitchen.', 'success');
      }
    } catch (err) {
      showToast(`Could not place order: ${err.message}`, 'error');
      btn.disabled = !state.uc1.activeQuote;
    }
  }

  function renderReceiptTimeline(status) {
    const tl = $('receipt-timeline');
    if (!tl) return;
    let activeStep = 2;
    let isWarn = false;
    let isCancelled = false;

    if (status === 'PendingPayment') {
      activeStep = 1;
      isWarn = true;
    } else if (status === 'Cancelled') {
      activeStep = 1;
      isCancelled = true;
    } else if (status === 'PendingKitchen') {
      activeStep = 2;
    } else if (status === 'Preparing' || status === 'ReadyForPickup' || status === 'Dispatched') {
      activeStep = 3;
    } else if (status === 'Delivered') {
      activeStep = 4;
    }

    const steps = [
      { n: 1, label: 'Placed' },
      { n: 2, label: status === 'PendingPayment' ? 'Payment Pending' : (isCancelled ? 'Cancelled' : 'Paid / COD') },
      { n: 3, label: 'Kitchen' },
      { n: 4, label: 'Delivered' },
    ];

    tl.innerHTML = steps.map((s) => {
      let circleCls = 'bg-stone-200 text-stone-500';
      let textCls = 'text-[#78716C]';
      if (isCancelled && s.n === 2) {
        circleCls = 'bg-slate-600 text-white';
        textCls = 'text-slate-700 font-semibold';
      } else if (isWarn && s.n === 2) {
        circleCls = 'bg-amber-500 text-white animate-pulse';
        textCls = 'text-amber-800 font-bold';
      } else if (s.n <= activeStep) {
        circleCls = 'bg-[#00B14F] text-white';
        textCls = 'text-[#009944] font-semibold';
      }
      return `
        <div class="flex flex-col items-center gap-1">
          <span class="w-6 h-6 rounded-full flex items-center justify-center font-mono text-[11px] font-bold ${circleCls}">${s.n}</span>
          <span class="leading-tight ${textCls}">${escapeHtml(s.label)}</span>
        </div>
      `;
    }).join('');
  }

  function renderUC1Receipt(conf) {
    state.uc1.latestReceipt = conf;
    const modal = $('receipt-modal');
    const card = $('uc1-receipt-card');
    const hdr = $('uc1-receipt-header');
    modal.classList.remove('hidden');

    const isPendingPay = conf.order_status === 'PendingPayment';
    const isCancelled = conf.order_status === 'Cancelled';
    if (isPendingPay) {
      hdr.className = 'px-5 py-4 bg-amber-600 text-white flex items-center justify-between';
      card.className = 'bg-white rounded-2xl shadow-2xl border-2 border-amber-400 max-w-lg w-full overflow-hidden animate-modal';
      $('uc1-receipt-icon').textContent = '!';
      $('uc1-receipt-title').textContent = 'Payment Declined — Retry Available';
    } else if (isCancelled) {
      hdr.className = 'px-5 py-4 bg-slate-700 text-white flex items-center justify-between';
      card.className = 'bg-white rounded-2xl shadow-2xl border-2 border-slate-400 max-w-lg w-full overflow-hidden animate-modal';
      $('uc1-receipt-icon').textContent = '✕';
      $('uc1-receipt-title').textContent = 'Order Cancelled (Payment Timeout)';
    } else {
      hdr.className = 'px-5 py-4 bg-[#009944] text-white flex items-center justify-between';
      card.className = 'bg-white rounded-2xl shadow-2xl border-2 border-[#00B14F] max-w-lg w-full overflow-hidden animate-modal';
      $('uc1-receipt-icon').textContent = '✓';
      $('uc1-receipt-title').textContent = 'Order Confirmed & Sent to Kitchen';
    }

    renderReceiptTimeline(conf.order_status);

    $('uc1-receipt-subtitle').textContent = conf.hub_name || `Kitchen #${conf.hub_id}`;
    $('uc1-receipt-status-badge').textContent = conf.order_status;
    $('uc1-rec-order-id').textContent = formatMaskedOrderId(conf.order_id);
    $('uc1-rec-total').textContent = formatVND(conf.final_total);
    $('uc1-rec-payment').textContent = `${conf.payment_method} • ${conf.payment_channel} (${conf.payment_status})`;
    $('uc1-rec-locked').textContent = conf.is_address_locked ? '🔒 Address Locked' : 'Unlocked';
    $('uc1-rec-message').textContent = conf.message || '';

    const extras = [];
    if (conf.gateway_ref) extras.push(`Ref: ${formatMaskedGatewayRef(conf.gateway_ref)}`);
    if (conf.collect_cash_on_delivery) extras.push('Driver collects cash on delivery');
    if (conf.retry_deadline && isPendingPay) extras.push(`Expires: ${formatDateTime(conf.retry_deadline)}`);
    $('uc1-rec-extra').textContent = extras.join('  •  ');

    // Inline PendingPayment Retry Box inside Receipt Modal
    const retryBox = $('receipt-retry-box');
    if (isPendingPay) {
      retryBox.classList.remove('hidden');
      const isTourist = ['VISA', 'MASTERCARD'].includes(String(conf.payment_channel || '').toUpperCase());
      const channels = isTourist ? ['VISA', 'MASTERCARD'] : ['VNPAY', 'MOMO'];
      $('receipt-retry-channel').innerHTML = channels
        .map((ch) => `<option value="${ch}" ${ch === conf.payment_channel ? 'selected' : ''}>${ch}</option>`)
        .join('');
      const cdEl = $('receipt-retry-countdown');
      if (conf.retry_deadline) {
        cdEl.dataset.retryCountdown = conf.retry_deadline;
        const cd = formatCountdown(conf.retry_deadline);
        cdEl.textContent = cd ? cd.label : '10:00 LEFT';
      } else {
        cdEl.dataset.retryCountdown = '';
        cdEl.textContent = '10:00 WINDOW';
      }
    } else {
      retryBox.classList.add('hidden');
    }
  }

  async function retryPendingOrder(orderId, channel, simulateResult) {
    try {
      const conf = await apiFetch(`/api/uc1/orders/${orderId}/retry-payment`, {
        method: 'POST',
        body: JSON.stringify({
          payment_channel: channel || null,
          simulate_gateway_result: simulateResult,
        }),
      });
      state.uc4.currentReport = null;
      await loadUC1PendingPayments();
      renderUC1Receipt(conf);
      if (conf.order_status === 'PendingKitchen') {
        $('pending-payment-modal').classList.add('hidden');
        showToast('Payment approved! Your order is now with the kitchen.', 'success');
      } else if (conf.order_status === 'Cancelled') {
        showToast('Order cancelled due to payment expiry/cancellation.', 'info');
      } else {
        showToast('Payment declined — retry window remains active.', 'warning');
      }
    } catch (err) {
      showToast(`Retry failed: ${err.message}`, 'error');
    }
  }

  async function loadUC1PendingPayments() {
    try {
      const list = await apiFetch('/api/uc1/orders/pending-payment');
      state.uc1.pendingOrders = Array.isArray(list) ? list : [];
      const count = state.uc1.pendingOrders.length;
      if ($('uc1-pending-count')) $('uc1-pending-count').textContent = String(count);
      if ($('btn-toggle-pending-drawer')) {
        $('btn-toggle-pending-drawer').classList.toggle('hidden', count === 0);
      }
      renderUC1PendingPayments();
    } catch (err) {
      console.warn('PendingPayment fetch warning:', err.message);
    }
  }

  function renderUC1PendingPayments() {
    const container = $('uc1-pending-list');
    if (!container) return;
    if (state.uc1.pendingOrders.length === 0) {
      container.innerHTML = `<div class="py-6 text-center text-xs text-[#78716C]">No pending online payments remaining.</div>`;
      return;
    }

    container.innerHTML = state.uc1.pendingOrders.map((o) => {
      const cd = formatCountdown(o.retry_deadline);
      const isTourist = ['VISA', 'MASTERCARD'].includes(String(o.payment_channel || '').toUpperCase());
      const channels = isTourist ? ['VISA', 'MASTERCARD'] : ['VNPAY', 'MOMO'];
      const chOptions = channels.map((ch) => `<option value="${ch}" ${ch === o.payment_channel ? 'selected' : ''}>${ch}</option>`).join('');
      return `
      <div class="py-3.5 flex flex-wrap items-center justify-between gap-3">
        <div class="space-y-0.5">
          <div class="flex items-center gap-2 flex-wrap">
            <span class="font-mono font-bold tabular-nums text-sm text-[#1C1917]">${escapeHtml(formatMaskedOrderId(o.order_id))}</span>
            <span class="status-badge badge-pending">${escapeHtml(o.order_status)}</span>
            ${cd ? `<span data-retry-countdown="${escapeHtml(o.retry_deadline)}" class="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold tabular-nums ${cd.expired ? 'bg-rose-100 text-[#E11D48]' : 'bg-amber-100 text-amber-900'}">${cd.label}</span>` : ''}
            <span class="text-xs font-mono font-semibold tabular-nums text-[#00B14F]">${formatVND(o.final_total)}</span>
          </div>
          <div class="text-xs text-[#78716C]">
            ${escapeHtml(o.hub_name)} • ${escapeHtml(o.payment_channel)} •
            <span class="font-mono tabular-nums text-amber-800">Deadline: ${formatDateTime(o.retry_deadline)}</span>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <select data-retry-channel-for="${o.order_id}" class="field-input w-auto text-xs py-1.5 px-2 font-mono">${chOptions}</select>
          <button type="button" data-retry-pay="${o.order_id}" class="btn-teal text-xs py-1.5 px-3.5">${escapeHtml(t('btn_retry_payment'))}</button>
          <button type="button" data-retry-cancel="${o.order_id}" class="btn-outline text-xs py-1.5 px-2.5 text-rose-700 border-rose-200 hover:bg-rose-50">${escapeHtml(t('btn_cancel_order'))}</button>
        </div>
      </div>
    `;
    }).join('');

    container.querySelectorAll('[data-retry-pay]').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const oid = Number(btn.dataset.retryPay);
        const chSel = container.querySelector(`[data-retry-channel-for="${oid}"]`);
        await retryPendingOrder(oid, chSel ? chSel.value : null, getGatewaySimResult());
      });
    });

    container.querySelectorAll('[data-retry-cancel]').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const oid = Number(btn.dataset.retryCancel);
        const chSel = container.querySelector(`[data-retry-channel-for="${oid}"]`);
        await retryPendingOrder(oid, chSel ? chSel.value : null, 'EXPIRED');
      });
    });
  }

  // ==========================================================================
  // PORTAL TAB 1: HUB OPERATIONS (UC2)
  // ==========================================================================
  async function loadUC2Data() {
    try {
      const [hubs, logs] = await Promise.all([
        apiFetch(`/api/uc2/hubs?status_filter=${encodeURIComponent(state.uc2.statusFilter)}`),
        apiFetch('/api/uc2/audit-logs'),
      ]);
      state.uc2.hubs = Array.isArray(hubs) ? hubs : [];
      state.uc2.auditLogs = Array.isArray(logs) ? logs : [];
      if (state.uc2.statusFilter === 'ALL') {
        state.hubs = state.uc2.hubs;
      }
      renderUC2Hubs();
      renderUC2AuditLogs();
    } catch (err) {
      showToast(`Failed to load Hub Operations: ${err.message}`, 'error');
    }
  }

  function renderUC2Hubs() {
    const grid = $('uc2-hubs-grid');
    if (!grid) return;
    if (state.uc2.hubs.length === 0) {
      grid.innerHTML = `<div class="col-span-2 card bento-card p-8 text-center text-sm text-[#64748B]">No hubs match filter "${escapeHtml(state.uc2.statusFilter)}".</div>`;
      return;
    }

    grid.innerHTML = state.uc2.hubs.map((h) => {
      const pct = Math.min(100, Math.max(0, Number(h.utilization_pct || 0)));
      const busyPct = busyThresholdPct(h);
      const qPct = quietPct(h.quiet_incentive_rate);
      let gaugeColor = '#2563EB';
      let gaugeLabel = 'Normal Load';
      if (h.is_archived || h.operating_status === 'Archived') {
        gaugeColor = '#64748B';
        gaugeLabel = 'Archived';
      } else if (h.operating_status === 'Inactive') {
        gaugeColor = '#D97706';
        gaugeLabel = 'Inactive (Suspended)';
      } else if (h.operating_status === 'Busy' || h.active_orders_count >= h.busy_threshold || pct >= busyPct) {
        gaugeColor = '#E11D48';
        gaugeLabel = `Busy / Peak (≥${busyPct}%)`;
      } else if (pct <= 30 && h.operating_status === 'Active') {
        gaugeColor = '#10B981';
        gaugeLabel = `Quiet Zone (-${qPct}%)`;
      }

      const canSuspend = (h.operating_status === 'Active' || h.operating_status === 'Busy') && !h.is_archived;
      const canActivate = h.operating_status === 'Inactive' && !h.is_archived;
      const canArchive = !h.is_archived;
      const isEditing = state.uc2.editingHubId === h.hub_id;

      return `
        <div class="card bento-card p-4 flex flex-col justify-between gap-3 ${isEditing ? 'ring-2 ring-[#2563EB]' : ''}">
          <div>
            <div class="flex items-start justify-between gap-2">
              <div>
                <div class="flex items-center gap-1.5 flex-wrap">
                  <span class="font-mono tabular-nums text-xs font-bold text-[#64748B]">HUB #${h.hub_id}</span>
                  <span class="status-badge ${statusBadgeClass(h.operating_status)}">${escapeHtml(h.operating_status)}</span>
                  ${(h.is_quiet_kitchen && h.operating_status === 'Active' && !h.is_archived) ? `<span class="status-badge badge-quiet">⚡ Quiet -${qPct}%</span>` : ''}
                </div>
                <h3 class="font-display font-bold text-base text-[#0F172A] mt-1">${escapeHtml(h.hub_name)}</h3>
              </div>
            </div>

            <p class="text-xs text-[#64748B] mt-1">${escapeHtml(h.district)} • ${escapeHtml(h.address)}</p>
            <div class="flex flex-wrap gap-x-3 gap-y-1 text-[11px] font-mono tabular-nums text-[#64748B] mt-1.5">
              <span>GPS: ${Number(h.latitude).toFixed(4)}, ${Number(h.longitude).toFixed(4)}</span>
              <span>Radius: ${h.max_radius_km} km</span>
            </div>
            ${h.archive_reason ? `<p class="text-[11px] text-[#475569] bg-slate-100 rounded-lg px-2.5 py-1.5 mt-2"><strong>${h.operating_status === 'Inactive' ? 'Suspend Reason:' : 'Archive Reason:'}</strong> ${escapeHtml(h.archive_reason)}</p>` : ''}
          </div>

          <!-- 20-Segment Kitchen Load Meter -->
          <div class="load-meter-box space-y-1.5">
            <div class="flex items-center justify-between text-xs">
              <span class="font-semibold text-[#0F172A] flex items-center gap-1.5">
                <span class="w-2 h-2 rounded-full" style="background:${gaugeColor};"></span>
                ${gaugeLabel}
              </span>
              <span class="font-mono font-bold tabular-nums text-[#0F172A]">${pct.toFixed(0)}%</span>
            </div>
            <div class="load-meter-track">
              <div class="load-meter-fill" style="width:${pct}%;background:${gaugeColor};"></div>
              <div class="load-tick" style="left:30%;" title="30% Quiet Threshold"></div>
              <div class="load-tick" style="left:${busyPct}%;" title="${busyPct}% Busy Threshold"></div>
            </div>
            <div class="load-tick-labels tabular-nums">
              <span class="load-tick-label-30">30% Quiet</span>
              <span class="load-tick-label-80" style="left:${busyPct}%;">${busyPct}% Busy</span>
            </div>
            <div class="flex items-center justify-between text-[11px] font-mono tabular-nums text-[#64748B] pt-1 border-t border-slate-200/70">
              <span>Active: <strong class="text-[#0F172A]">${h.active_orders_count}</strong></span>
              <span>Busy: <strong>${h.busy_threshold}</strong></span>
              <span>Max: <strong>${h.max_concurrent_orders}</strong></span>
            </div>
          </div>

          <!-- Action Buttons -->
          <div class="flex flex-wrap gap-1.5 pt-1">
            ${!h.is_archived ? `<button type="button" data-uc2-edit="${h.hub_id}" class="btn-outline text-xs py-1.5 px-2.5 flex-1 justify-center">Edit Capacity</button>` : ''}
            ${canSuspend ? `<button type="button" data-uc2-suspend="${h.hub_id}" class="btn-amber text-xs py-1.5 px-2.5" title="${h.active_orders_count > 0 ? 'Requires 0 active orders' : 'Suspend Hub'}">Suspend</button>` : ''}
            ${canActivate ? `<button type="button" data-uc2-activate="${h.hub_id}" class="btn-teal text-xs py-1.5 px-2.5">Activate</button>` : ''}
            ${canArchive ? `<button type="button" data-uc2-archive="${h.hub_id}" class="btn-danger text-xs py-1.5 px-2.5">Archive</button>` : ''}
          </div>
        </div>
      `;
    }).join('');

    grid.querySelectorAll('[data-uc2-edit]').forEach((b) => {
      b.addEventListener('click', () => startEditUC2Hub(Number(b.dataset.uc2Edit)));
    });
    grid.querySelectorAll('[data-uc2-suspend]').forEach((b) => {
      b.addEventListener('click', () => promptSuspendHub(Number(b.dataset.uc2Suspend)));
    });
    grid.querySelectorAll('[data-uc2-activate]').forEach((b) => {
      b.addEventListener('click', () => activateHub(Number(b.dataset.uc2Activate)));
    });
    grid.querySelectorAll('[data-uc2-archive]').forEach((b) => {
      b.addEventListener('click', () => promptArchiveHub(Number(b.dataset.uc2Archive)));
    });
  }

  function startEditUC2Hub(hubId) {
    const hub = state.uc2.hubs.find((h) => h.hub_id === hubId);
    if (!hub) return;
    state.uc2.editingHubId = hub.hub_id;
    $('uc2-edit-hub-id').value = String(hub.hub_id);
    $('uc2-hub-name').value = hub.hub_name;
    $('uc2-district').value = hub.district;
    $('uc2-address').value = hub.address;
    $('uc2-lat').value = hub.latitude;
    $('uc2-lng').value = hub.longitude;
    $('uc2-radius').value = hub.max_radius_km;
    $('uc2-max-orders').value = hub.max_concurrent_orders;
    $('uc2-busy-thresh').value = hub.busy_threshold;
    $('uc2-quiet-rate').value = hub.quiet_incentive_rate;

    $('uc2-form-title').textContent = `Edit Hub #${hub.hub_id}`;
    $('uc2-form-subtitle').textContent = `Updating profile & capacity for ${hub.hub_name}`;
    $('btn-uc2-submit').textContent = 'Save Hub Changes';
    $('btn-uc2-reset-form').classList.remove('hidden');
    $('btn-uc2-cancel-edit').classList.remove('hidden');
    renderUC2Hubs();
  }

  function resetUC2Form() {
    state.uc2.editingHubId = null;
    if ($('uc2-hub-form')) $('uc2-hub-form').reset();
    if ($('uc2-edit-hub-id')) $('uc2-edit-hub-id').value = '';
    if ($('uc2-radius')) $('uc2-radius').value = '10.0';
    if ($('uc2-lat')) $('uc2-lat').value = '10.7950';
    if ($('uc2-lng')) $('uc2-lng').value = '106.7218';
    if ($('uc2-max-orders')) $('uc2-max-orders').value = '20';
    if ($('uc2-busy-thresh')) $('uc2-busy-thresh').value = '16';
    if ($('uc2-quiet-rate')) $('uc2-quiet-rate').value = '0.05';

    if ($('uc2-form-title')) $('uc2-form-title').textContent = 'Create Hub';
    if ($('uc2-form-subtitle')) $('uc2-form-subtitle').textContent = 'Register a new kitchen hub & capacity profile.';
    if ($('btn-uc2-submit')) $('btn-uc2-submit').textContent = 'Create Hub';
    if ($('btn-uc2-reset-form')) $('btn-uc2-reset-form').classList.add('hidden');
    if ($('btn-uc2-cancel-edit')) $('btn-uc2-cancel-edit').classList.add('hidden');
    renderUC2Hubs();
  }

  async function submitUC2HubForm(ev) {
    ev.preventDefault();
    const body = {
      hub: {
        hub_name: $('uc2-hub-name').value.trim(),
        district: $('uc2-district').value.trim(),
        address: $('uc2-address').value.trim(),
        latitude: Number($('uc2-lat').value),
        longitude: Number($('uc2-lng').value),
        max_radius_km: Number($('uc2-radius').value),
      },
      capacity: {
        max_concurrent_orders: Number($('uc2-max-orders').value),
        busy_threshold: Number($('uc2-busy-thresh').value),
        quiet_incentive_rate: Number($('uc2-quiet-rate').value),
      },
    };

    const editingId = state.uc2.editingHubId;
    try {
      const res = editingId
        ? await apiFetch(`/api/uc2/hubs/${editingId}`, { method: 'PUT', body: JSON.stringify(body) })
        : await apiFetch('/api/uc2/hubs', { method: 'POST', body: JSON.stringify(body) });

      if (res && res.success === false) {
        showToast(res.message || 'Hub operation rejected.', 'error');
        return;
      }
      showToast(res.message || (editingId ? `Hub #${editingId} updated.` : 'New Hub created!'), 'success');
      state.uc4.currentReport = null;
      resetUC2Form();
      await loadUC2Data();
      await refreshHubsCache();
    } catch (err) {
      showToast(`Hub save failed: ${err.message}`, 'error');
    }
  }

  function promptSuspendHub(hubId) {
    const hub = state.uc2.hubs.find((h) => h.hub_id === hubId);
    openModal(
      {
        title: `Suspend Hub #${hubId}`,
        description: `Temporarily suspend "${hub ? hub.hub_name : hubId}" to Inactive. Hubs with active preparing orders cannot be suspended.`,
        confirmLabel: 'Suspend Hub',
        confirmClass: 'btn-amber',
        requireInput: true,
        inputLabel: 'Suspension Reason *',
        inputPlaceholder: 'e.g., Scheduled kitchen deep cleaning',
      },
      async (reason) => {
        try {
          const res = await apiFetch(`/api/uc2/hubs/${hubId}/suspend`, {
            method: 'POST',
            body: JSON.stringify({ reason }),
          });
          showToast(res.message || `Hub #${hubId} suspended.`, res.success === false ? 'error' : 'success');
          if (res.success !== false) state.uc4.currentReport = null;
          await loadUC2Data();
          await refreshHubsCache();
        } catch (err) {
          showToast(`Cannot suspend Hub #${hubId}: ${err.message}`, 'error');
        }
      }
    );
  }

  async function activateHub(hubId) {
    try {
      const res = await apiFetch(`/api/uc2/hubs/${hubId}/activate`, { method: 'POST' });
      showToast(res.message || `Hub #${hubId} activated!`, res.success === false ? 'error' : 'success');
      if (res.success !== false) state.uc4.currentReport = null;
      await loadUC2Data();
      await refreshHubsCache();
    } catch (err) {
      showToast(`Activate failed: ${err.message}`, 'error');
    }
  }

  function promptArchiveHub(hubId) {
    const hub = state.uc2.hubs.find((h) => h.hub_id === hubId);
    const activeCount = hub ? Number(hub.active_orders_count || 0) : 0;
    const guardHint = activeCount > 0
      ? ` Warning: Hub currently has ${activeCount} active preparing order(s) — archiving will be blocked until active orders complete.`
      : '';
    openModal(
      {
        title: `Archive Hub #${hubId}`,
        description: `Archive "${hub ? hub.hub_name : hubId}". Historical order records remain preserved for analytics.${guardHint}`,
        confirmLabel: 'Archive Hub',
        confirmClass: 'btn-danger',
        requireInput: true,
        inputLabel: 'Archive Reason *',
        inputPlaceholder: 'e.g., Lease ended — migrated volume to Hub Q1',
      },
      async (archiveReason) => {
        try {
          const res = await apiFetch(`/api/uc2/hubs/${hubId}/archive`, {
            method: 'POST',
            body: JSON.stringify({ archive_reason: archiveReason }),
          });
          showToast(res.message || `Hub #${hubId} archived.`, res.success === false ? 'error' : 'success');
          if (res.success !== false) state.uc4.currentReport = null;
          if (state.uc2.editingHubId === hubId) resetUC2Form();
          await loadUC2Data();
          await refreshHubsCache();
        } catch (err) {
          showToast(`Cannot archive Hub #${hubId}: ${err.message}`, 'error');
        }
      }
    );
  }

  function renderUC2AuditLogs() {
    const tbody = $('uc2-audit-tbody');
    if (!tbody) return;
    if (state.uc2.auditLogs.length === 0) {
      tbody.innerHTML = `<tr><td colspan="6" class="py-6 text-center text-[#64748B]">No activity logs recorded yet.</td></tr>`;
      return;
    }
    tbody.innerHTML = state.uc2.auditLogs.map((log) => `
      <tr class="hover:bg-slate-50">
        <td class="py-2.5 px-4 font-mono tabular-nums text-[#64748B] whitespace-nowrap">#${log.audit_id}</td>
        <td class="py-2.5 px-4 font-mono tabular-nums font-semibold text-[#0F172A] whitespace-nowrap">Hub #${log.hub_id}</td>
        <td class="py-2.5 px-4 whitespace-nowrap"><span class="px-2 py-0.5 rounded bg-slate-100 font-mono text-[11px] font-bold text-slate-700">${escapeHtml(log.action)}</span></td>
        <td class="py-2.5 px-4 font-mono text-[#64748B] whitespace-nowrap">${escapeHtml(log.actor_id)}</td>
        <td class="py-2.5 px-4 text-[#0F172A]">${escapeHtml(log.details)}</td>
        <td class="py-2.5 px-4 font-mono tabular-nums text-[#64748B] whitespace-nowrap">${formatDateTime(log.created_at)}</td>
      </tr>
    `).join('');
  }

  // ==========================================================================
  // PORTAL TAB 2: KITCHEN DISPLAY (UC3 — Obsidian Dark KDS)
  // ==========================================================================
  function renderUC3HubSelector() {
    const sel = $('uc3-hub-select');
    if (!sel) return;
    sel.innerHTML = state.hubs.map((h) => `
      <option value="${h.hub_id}">Hub #${h.hub_id} — ${escapeHtml(h.hub_name)} (${escapeHtml(h.operating_status)})</option>
    `).join('');
    if (state.hubs.some((h) => h.hub_id === Number(state.uc3.selectedHubId))) {
      sel.value = String(state.uc3.selectedHubId);
    } else if (state.hubs.length > 0) {
      state.uc3.selectedHubId = state.hubs[0].hub_id;
      sel.value = String(state.uc3.selectedHubId);
    }
    updateUC3HubLoadBadge();
  }

  function updateUC3HubLoadBadge() {
    const hub = state.hubs.find((h) => h.hub_id === Number(state.uc3.selectedHubId));
    if (!hub) return;
    $('uc3-load-numbers').textContent = `${hub.active_orders_count} / ${hub.busy_threshold} / ${hub.max_concurrent_orders}`;
    const badge = $('uc3-load-status');
    badge.textContent = hub.operating_status;
    badge.className = `status-badge ${statusBadgeClass(hub.operating_status)}`;
  }

  async function loadUC3Queue(preserveSelection = true) {
    try {
      await refreshHubsCache();
      updateUC3HubLoadBadge();
      const orders = await apiFetch(`/api/uc3/hubs/${state.uc3.selectedHubId}/queue?include_terminal=true`);
      state.uc3.queue = Array.isArray(orders) ? orders : [];
      renderUC3Queue();

      if (preserveSelection && state.uc3.selectedOrderId) {
        const stillExists = state.uc3.queue.some((o) => o.order_id === state.uc3.selectedOrderId);
        if (stillExists) {
          await loadUC3OrderDetails(state.uc3.selectedOrderId);
        } else {
          clearUC3Inspector();
        }
      } else if (!preserveSelection) {
        clearUC3Inspector();
      }
    } catch (err) {
      showToast(`Failed to load Kitchen Display queue: ${err.message}`, 'error');
    }
  }

  function getKdsLeftBorderClass(orderStatus) {
    if (orderStatus === 'PendingKitchen') return 'status-border-pending';
    if (orderStatus === 'Preparing') return 'status-border-preparing';
    if (orderStatus === 'Rejected' || orderStatus === 'DeliveryFailed') return 'status-border-rejected';
    return 'status-border-terminal';
  }

  function formatKdsTimerLabel(o, isInspector = false) {
    const mins = Number(o.waiting_minutes || 0);
    if (TERMINAL_ORDER_STATUSES.has(o.order_status) || o.order_status === 'Archived') {
      return mins > 0 ? `✓ ${mins.toFixed(0)}m` : `• ${o.order_status}`;
    }
    if (o.order_status === 'Preparing' || o.order_status === 'ReadyForPickup') {
      return `🍳 Prep: ${mins.toFixed(1)} min`;
    }
    if (o.sla_alert && o.order_status === 'PendingKitchen' && isInspector) {
      return `⏱ ${mins.toFixed(1)} min`;
    }
    return isInspector ? `⏱ Wait: ${mins.toFixed(1)} min` : `⏱ ${mins.toFixed(1)} min`;
  }

  function renderUC3Queue() {
    const list = $('uc3-queue-list');
    if (!list) return;

    const filtered = state.uc3.queue.filter((o) => {
      if (state.uc3.queueFilter === 'ALL') return true;
      if (state.uc3.queueFilter === 'TERMINAL') return TERMINAL_ORDER_STATUSES.has(o.order_status) || o.order_status === 'Archived';
      return o.order_status === state.uc3.queueFilter;
    });

    $('uc3-queue-count').textContent = String(filtered.length);

    if (filtered.length === 0) {
      list.innerHTML = `<div class="py-10 text-center text-xs text-slate-400">No orders in this queue view for Hub #${state.uc3.selectedHubId}.</div>`;
      return;
    }

    list.innerHTML = filtered.map((o) => {
      const isSelected = state.uc3.selectedOrderId === o.order_id;
      const showSla = o.sla_alert && o.order_status === 'PendingKitchen';
      const isTerminal = TERMINAL_ORDER_STATUSES.has(o.order_status) || o.order_status === 'Archived';
      const borderCls = getKdsLeftBorderClass(o.order_status);
      const chipCls = showSla
        ? 'kds-sla-alert'
        : (isTerminal ? 'bg-slate-800/80 text-slate-400 border border-slate-700/70' : 'kds-sla-normal');
      return `
        <div class="queue-card ${borderCls} ${isSelected ? 'selected' : ''} ${showSla ? 'sla-alert-card' : ''}" data-order-id="${o.order_id}">
          <div class="flex items-start justify-between gap-2">
            <div class="flex items-center gap-2.5 flex-wrap">
              <span class="font-mono font-bold tabular-nums text-[22px] leading-none text-white">#${o.order_id}</span>
              <span class="status-badge ${statusBadgeClass(o.order_status)}">${escapeHtml(o.order_status)}</span>
              <span class="px-2 py-0.5 rounded text-[10px] font-bold bg-slate-800 text-slate-300 border border-slate-700">${escapeHtml(o.customer_type)}</span>
            </div>
            <span class="font-mono font-bold tabular-nums text-xs text-[#38BDF8]">${formatVND(o.final_total)}</span>
          </div>

          <div class="flex flex-wrap items-center justify-between gap-2 mt-2 text-xs text-slate-400">
            <span class="tabular-nums">${o.item_count} item(s) • ${escapeHtml(o.payment_method)} (${escapeHtml(o.payment_status)})</span>
            <span class="kds-sla-chip tabular-nums ${chipCls}">${escapeHtml(formatKdsTimerLabel(o, false))}</span>
          </div>

          ${showSla ? `
            <div class="mt-2 flex flex-wrap items-center gap-2">
              <span class="sla-badge">⚠ &gt; 5m Delayed</span>
            </div>
          ` : ''}

          ${o.rejection_reason ? `
            <div class="mt-2 text-[11px] text-rose-300 truncate">Reason: ${escapeHtml(o.rejection_reason)}</div>
          ` : ''}
        </div>
      `;
    }).join('');

    list.querySelectorAll('.queue-card').forEach((card) => {
      card.addEventListener('click', () => {
        const oid = Number(card.dataset.orderId);
        loadUC3OrderDetails(oid);
      });
    });
  }

  function clearUC3Inspector() {
    state.uc3.selectedOrderId = null;
    state.uc3.selectedOrderDetail = null;
    $('uc3-inspector-empty').classList.remove('hidden');
    $('uc3-inspector-body').classList.add('hidden');
  }

  async function loadUC3OrderDetails(orderId) {
    state.uc3.selectedOrderId = orderId;
    renderUC3Queue();
    try {
      const det = await apiFetch(`/api/uc3/orders/${orderId}/details`);
      state.uc3.selectedOrderDetail = det;
      renderUC3Inspector(det);
    } catch (err) {
      showToast(`Failed to inspect Order #${orderId}: ${err.message}`, 'error');
    }
  }

  function formatKdsPrepLine(line) {
    const str = String(line || '');
    const match = str.match(/^(.*?)\s+\[Note:\s*(.+?)\]\s*$/i);
    if (!match) {
      return `<span class="text-slate-100 font-medium">${escapeHtml(str)}</span>`;
    }
    return `
      <span class="text-slate-100 font-semibold">${escapeHtml(match[1])}</span>
      <span class="kds-note-chip">NOTE: ${escapeHtml(match[2])}</span>
    `;
  }

  function renderUC3Inspector(det) {
    $('uc3-inspector-empty').classList.add('hidden');
    $('uc3-inspector-body').classList.remove('hidden');

    $('uc3-det-id').textContent = `#${det.order_id}`;
    const stBadge = $('uc3-det-status');
    stBadge.textContent = det.order_status;
    stBadge.className = `status-badge ${statusBadgeClass(det.order_status)}`;
    $('uc3-det-cust-type').textContent = det.customer_type;

    const showSla = det.sla_alert && det.order_status === 'PendingKitchen';
    const isTerminal = TERMINAL_ORDER_STATUSES.has(det.order_status) || det.order_status === 'Archived';
    const waitEl = $('uc3-det-wait');
    waitEl.textContent = formatKdsTimerLabel(det, true);
    waitEl.className = `kds-sla-chip font-mono tabular-nums ${showSla ? 'kds-sla-alert' : (isTerminal ? 'bg-slate-800 text-slate-300 border border-slate-700' : 'kds-sla-normal')}`;

    $('uc3-det-sla-banner').classList.toggle('hidden', !showSla);

    $('uc3-det-name').textContent = det.masked_customer_name || '—';
    if (det.masked_passport) {
      $('uc3-det-contact-label').textContent = 'Masked Passport';
      $('uc3-det-contact').textContent = det.masked_passport;
    } else {
      $('uc3-det-contact-label').textContent = 'Masked Phone';
      $('uc3-det-contact').textContent = det.masked_phone || '—';
    }
    $('uc3-det-location').textContent = det.masked_location || '—';

    $('uc3-det-pay-method').textContent = det.payment_method;
    $('uc3-det-pay-status').textContent = det.payment_status;

    const refundNote = $('uc3-reject-refund-note');
    if (refundNote) {
      refundNote.textContent = det.payment_method === 'ONLINE' && det.payment_status === 'Confirmed'
        ? 'Online payment will be automatically flagged for customer refund.'
        : 'Cash on delivery order — no online refund needed.';
    }

    const lines = Array.isArray(det.preparation_lines) ? det.preparation_lines : [];
    $('uc3-det-lines').innerHTML = lines.map((line) => `
      <li class="px-3 py-2 rounded-xl bg-[#0B1120] border border-slate-800 text-xs flex flex-wrap items-center gap-2">
        <span class="w-2 h-2 rounded-full bg-[#38BDF8] shrink-0"></span>
        ${formatKdsPrepLine(line)}
      </li>
    `).join('');

    const rejBox = $('uc3-det-reject-info');
    if (det.rejection_reason) {
      rejBox.classList.remove('hidden');
      $('uc3-det-reject-text').textContent = det.rejection_reason;
    } else {
      rejBox.classList.add('hidden');
    }

    $('uc3-actions-pending').classList.toggle('hidden', det.order_status !== 'PendingKitchen');
    $('uc3-actions-preparing').classList.toggle('hidden', det.order_status !== 'Preparing');
    const canArchive = TERMINAL_ORDER_STATUSES.has(det.order_status);
    $('uc3-actions-terminal').classList.toggle('hidden', !canArchive);
  }

  async function confirmUC3Order() {
    const oid = state.uc3.selectedOrderId;
    if (!oid) return;
    try {
      const res = await apiFetch(`/api/uc3/orders/${oid}/confirm`, { method: 'POST' });
      showToast(res.message || `Order #${oid} confirmed! Hub load: ${res.updated_hub_load}`, 'success');
      state.uc4.currentReport = null;
      await loadUC3Queue(true);
    } catch (err) {
      showToast(`Confirm failed: ${err.message}`, 'error');
    }
  }

  async function rejectUC3Order() {
    const oid = state.uc3.selectedOrderId;
    if (!oid) return;
    const preset = $('uc3-reject-preset').value;
    const custom = $('uc3-reject-custom').value.trim();
    const reason = preset === 'CUSTOM' ? custom : (custom || preset);
    if (!reason) {
      showToast('Please provide a rejection reason.', 'warning');
      return;
    }
    try {
      const res = await apiFetch(`/api/uc3/orders/${oid}/reject`, {
        method: 'POST',
        body: JSON.stringify({ rejection_reason: reason }),
      });
      $('uc3-reject-custom').value = '';
      showToast(res.message || `Order #${oid} rejected (${res.payment_status}).`, 'warning');
      state.uc4.currentReport = null;
      await loadUC3Queue(true);
    } catch (err) {
      showToast(`Reject failed: ${err.message}`, 'error');
    }
  }

  async function simulateUC3Sla() {
    const oid = state.uc3.selectedOrderId;
    if (!oid) return;
    try {
      await apiFetch(`/api/uc3/orders/${oid}/simulate-sla`, { method: 'POST' });
      showToast(`Simulated +5 min wait on Order #${oid} — Delayed badge active.`, 'warning');
      await loadUC3Queue(true);
    } catch (err) {
      showToast(`Delay simulation failed: ${err.message}`, 'error');
    }
  }

  async function simulateUC3Fulfilment(outcome) {
    const oid = state.uc3.selectedOrderId;
    if (!oid) return;
    try {
      const res = await apiFetch(`/api/uc3/orders/${oid}/simulate-fulfilment?outcome=${encodeURIComponent(outcome)}`, {
        method: 'POST',
      });
      showToast(
        res.message || `Order #${oid} → ${res.order_status} (Hub load: ${res.updated_hub_load}).`,
        outcome === 'DELIVERED' ? 'success' : 'warning'
      );
      await loadUC3Queue(true);
      state.uc4.currentReport = null;
    } catch (err) {
      showToast(`Fulfilment update failed: ${err.message}`, 'error');
    }
  }

  async function archiveUC3Order() {
    const oid = state.uc3.selectedOrderId;
    if (!oid) return;
    try {
      const res = await apiFetch(`/api/uc3/orders/${oid}/archive`, { method: 'POST' });
      showToast(res.message || `Order #${oid} archived.`, 'info');
      state.uc4.currentReport = null;
      await loadUC3Queue(true);
    } catch (err) {
      showToast(`Archive failed: ${err.message}`, 'error');
    }
  }

  // ==========================================================================
  // PORTAL TAB 3: ANALYTICS (UC4)
  // ==========================================================================
  async function loadUC4Filters() {
    try {
      const data = await apiFetch('/api/uc4/filters');
      const typeSel = $('uc4-report-type');
      const prevType = typeSel.value || 'COMPREHENSIVE';
      const labels = {
        COMPREHENSIVE: 'Comprehensive Executive Report',
        SALES_SUMMARY: 'Sales Summary Report',
        HUB_WORKLOAD: 'Hub Workload & Utilization',
        DELIVERY_PERFORMANCE: 'Delivery Performance',
      };
      const types = Array.isArray(data.report_types) && data.report_types.length
        ? data.report_types
        : Object.keys(labels);
      typeSel.innerHTML = types
        .map((rt) => `<option value="${escapeHtml(rt)}">${escapeHtml(labels[rt] || rt)}</option>`)
        .join('');
      if (types.includes(prevType)) typeSel.value = prevType;

      const hubSel = $('uc4-hub-filter');
      const prevHub = hubSel.value;
      const hubs = Array.isArray(data.hubs) ? data.hubs : [];
      hubSel.innerHTML = `<option value="">All Hubs (Full Network)</option>` + hubs.map((h) => {
        const archTag = h.is_archived ? ' [Archived]' : ` (${h.operating_status})`;
        return `<option value="${h.hub_id}">Hub #${h.hub_id} — ${escapeHtml(h.hub_name)}${escapeHtml(archTag)}</option>`;
      }).join('');
      if (prevHub) hubSel.value = prevHub;

      state.uc4.filtersLoaded = true;
    } catch (err) {
      showToast(`Failed to load analytics filters: ${err.message}`, 'error');
    }
  }

  async function generateUC4Report() {
    const startDate = $('uc4-start-date').value;
    const endDate = $('uc4-end-date').value;
    if (!startDate || !endDate) {
      showToast('Please select both Start Date and End Date.', 'warning');
      return;
    }
    const hubVal = $('uc4-hub-filter').value;
    const payload = {
      report_type: $('uc4-report-type').value || 'COMPREHENSIVE',
      start_date: startDate,
      end_date: endDate,
      hub_filter_id: hubVal ? Number(hubVal) : null,
    };

    const btn = $('btn-uc4-generate');
    btn.disabled = true;
    try {
      const report = await apiFetch('/api/uc4/reports', {
        method: 'POST',
        body: JSON.stringify(payload),
      });
      state.uc4.currentReport = report;
      renderUC4Report(report);
      await loadUC4AuditLogs();
      showToast(`Report ${report.report_id} generated (${Number(report.query_latency_ms || 0).toFixed(1)} ms)`, 'success');
    } catch (err) {
      showToast(`Report generation failed: ${err.message}`, 'error');
    } finally {
      btn.disabled = false;
    }
  }

  function renderUC4Report(rpt) {
    $('btn-uc4-export-csv').disabled = false;
    $('btn-uc4-export-pdf').disabled = false;

    $('uc4-nfr-strip').classList.remove('hidden');
    $('uc4-nfr-latency').textContent = `${Number(rpt.query_latency_ms || 0).toFixed(1)} ms`;
    $('uc4-nfr-delta').textContent = formatVNDExact(rpt.reconciliation_delta);
    $('uc4-report-id-pill').textContent = rpt.report_id;

    const statePill = $('uc4-report-state-pill');
    statePill.textContent = rpt.report_state;
    statePill.className = rpt.report_state === 'EmptyDataset'
      ? 'px-2.5 py-1 rounded-lg font-bold bg-amber-500 text-white'
      : 'px-2.5 py-1 rounded-lg font-bold bg-[#10B981] text-white';

    const isEmpty = rpt.report_state === 'EmptyDataset';
    $('uc4-empty-banner').classList.toggle('hidden', !isEmpty);
    if (isEmpty && rpt.notice) {
      $('uc4-empty-notice').textContent = rpt.notice;
    }

    $('uc4-kpi-sales').textContent = formatVND(rpt.net_sales_amount);
    $('uc4-kpi-sales-sub').textContent = `${rpt.total_delivered_orders} delivered • Gross: ${formatVND(rpt.gross_sales_amount)}`;

    $('uc4-kpi-accept').textContent = `${Number(rpt.acceptance_rate_pct || 0).toFixed(1)}%`;
    $('uc4-kpi-accept-sub').textContent = `${rpt.total_confirmed_orders} confirmed • ${rpt.total_rejected_orders} rejected`;

    $('uc4-kpi-util').textContent = `${Number(rpt.peak_utilization_pct || 0).toFixed(1)}%`;
    $('uc4-kpi-util-sub').textContent = `Peak active kitchen capacity across ${rpt.hub_breakdown.length} hub(s)`;

    $('uc4-kpi-delivery').textContent = `${Number(rpt.delivery_success_rate_pct || 0).toFixed(1)}%`;
    $('uc4-kpi-delivery-sub').textContent = `Avg fulfilment: ${Number(rpt.avg_fulfilment_minutes || 0).toFixed(1)} mins • ${rpt.total_failed_deliveries} failed`;

    renderUC4Charts(rpt);

    const tbody = $('uc4-breakdown-tbody');
    const rows = Array.isArray(rpt.hub_breakdown) ? rpt.hub_breakdown : [];
    if (rows.length === 0) {
      tbody.innerHTML = `<tr><td colspan="7" class="py-6 text-center text-[#64748B]">No hub breakdown data for this period.</td></tr>`;
    } else {
      tbody.innerHTML = rows.map((h) => {
        const util = Math.min(100, Math.max(0, Number(h.utilization_pct || 0)));
        const gCls = util >= 80 ? 'gauge-busy' : (util <= 30 ? 'gauge-quiet' : 'gauge-active');
        return `
          <tr class="hover:bg-slate-50">
            <td class="py-3 px-4 font-semibold text-[#0F172A] tabular-nums">#${h.hub_id} ${escapeHtml(h.hub_name)}</td>
            <td class="py-3 px-4 text-[#64748B]">${escapeHtml(h.district)}</td>
            <td class="py-3 px-4"><span class="status-badge ${statusBadgeClass(h.operating_status)}">${escapeHtml(h.operating_status)}</span></td>
            <td class="py-3 px-4 text-right font-mono tabular-nums font-bold text-[#0F766E]">${h.delivered_orders}</td>
            <td class="py-3 px-4 text-right font-mono tabular-nums text-[#E11D48]">${h.rejected_orders}</td>
            <td class="py-3 px-4 text-right font-mono tabular-nums font-bold text-[#0F172A]">${formatVND(h.net_sales_amount)}</td>
            <td class="py-3 px-4 min-w-[130px]">
              <div class="flex items-center gap-2">
                <div class="gauge-track flex-1"><div class="gauge-fill ${gCls}" style="width:${util}%"></div></div>
                <span class="font-mono tabular-nums text-[11px] font-semibold w-10 text-right">${util.toFixed(0)}%</span>
              </div>
            </td>
          </tr>
        `;
      }).join('');
    }
  }

  function renderUC4Charts(rpt) {
    if (typeof Chart === 'undefined') return;

    if (state.uc4.salesChart) {
      state.uc4.salesChart.destroy();
      state.uc4.salesChart = null;
    }
    if (state.uc4.statusChart) {
      state.uc4.statusChart.destroy();
      state.uc4.statusChart = null;
    }

    const salesCtx = $('uc4-chart-sales').getContext('2d');
    const breakdown = Array.isArray(rpt.hub_breakdown) ? rpt.hub_breakdown : [];
    const hubLabels = breakdown.map((h) => h.hub_name.replace('SaigonBite ', ''));
    const hubSales = breakdown.map((h) => Number(h.net_sales_amount || 0));
    const barColors = ['#0F172A', '#00B14F', '#0F766E', '#2563EB', '#8B5CF6', '#D97706'];

    state.uc4.salesChart = new Chart(salesCtx, {
      type: 'bar',
      data: {
        labels: hubLabels.length ? hubLabels : ['No Data'],
        datasets: [
          {
            label: 'Net Sales (VND)',
            data: hubSales.length ? hubSales : [0],
            backgroundColor: hubLabels.map((_, idx) => barColors[idx % barColors.length]),
            borderRadius: 8,
            maxBarThickness: 54,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            callbacks: {
              label: (ctx) => ` ${formatVND(ctx.parsed.y)}`,
            },
          },
        },
        scales: {
          y: {
            beginAtZero: true,
            grid: { color: '#F1F5F9' },
            ticks: {
              callback: (v) => `${Number(v).toLocaleString('en-US')}`,
              font: { family: 'JetBrains Mono', size: 11 },
            },
          },
          x: {
            grid: { display: false },
            ticks: { font: { family: 'Inter', size: 11 } },
          },
        },
      },
    });

    const statusCtx = $('uc4-chart-status').getContext('2d');
    const counts = rpt.status_counts || {};
    const statusEntries = Object.entries(counts).filter(([, count]) => count > 0);
    const statusColorMap = {
      Delivered: '#10B981',
      Preparing: '#2563EB',
      PendingKitchen: '#F59E0B',
      PendingPayment: '#FB923C',
      Rejected: '#E11D48',
      DeliveryFailed: '#991B1B',
      Cancelled: '#64748B',
      Archived: '#94A3B8',
      Quoted: '#CBD5E1',
    };

    const labels = statusEntries.length ? statusEntries.map(([s]) => s) : ['Empty'];
    const values = statusEntries.length ? statusEntries.map(([, c]) => c) : [1];
    const colors = statusEntries.length
      ? statusEntries.map(([s]) => statusColorMap[s] || '#0F172A')
      : ['#E2E8F0'];

    state.uc4.statusChart = new Chart(statusCtx, {
      type: 'doughnut',
      data: {
        labels,
        datasets: [
          {
            data: values,
            backgroundColor: colors,
            borderWidth: 2,
            borderColor: '#FFFFFF',
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '62%',
        plugins: {
          legend: {
            position: 'right',
            labels: {
              boxWidth: 11,
              padding: 12,
              font: { family: 'Inter', size: 11, weight: '600' },
            },
          },
        },
      },
    });
  }

  async function exportUC4Report(format) {
    if (!state.uc4.currentReport || !state.uc4.currentReport.report_id) {
      showToast('Generate a report before exporting.', 'warning');
      return;
    }
    const reportId = state.uc4.currentReport.report_id;
    const url = `/api/uc4/reports/${encodeURIComponent(reportId)}/export?format=${encodeURIComponent(format)}`;
    try {
      const res = await fetch(url);
      if (!res.ok) {
        let errMsg = `HTTP ${res.status} ${res.statusText}`;
        try {
          const errPayload = await res.json();
          if (errPayload && errPayload.detail) {
            errMsg = typeof errPayload.detail === 'string'
              ? errPayload.detail
              : (errPayload.detail.message || errPayload.detail.error_code || errMsg);
          }
        } catch {
          // ignore non-JSON error body
        }
        showToast(`Failed to export ${format}: ${errMsg}`, 'error');
        return;
      }

      const blob = await res.blob();
      const blobUrl = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = blobUrl;
      link.download = `${reportId}.${format.toLowerCase()}`;
      document.body.appendChild(link);
      link.click();
      link.remove();
      setTimeout(() => URL.revokeObjectURL(blobUrl), 1000);

      const statePill = $('uc4-report-state-pill');
      if (statePill) statePill.textContent = 'Exported';
      showToast(`Exported ${reportId} as ${format}.`, 'success');
      await loadUC4AuditLogs();
    } catch (err) {
      showToast(`Failed to export ${format}: ${err.message}`, 'error');
    }
  }

  async function loadUC4AuditLogs() {
    try {
      const logs = await apiFetch('/api/uc4/audit-logs');
      state.uc4.auditLogs = Array.isArray(logs) ? logs : [];
      const tbody = $('uc4-audit-tbody');
      if (!tbody) return;
      if (state.uc4.auditLogs.length === 0) {
        tbody.innerHTML = `<tr><td colspan="8" class="py-6 text-center text-[#64748B]">No reports executed yet.</td></tr>`;
        return;
      }
      tbody.innerHTML = state.uc4.auditLogs.map((l) => `
        <tr class="hover:bg-slate-50">
          <td class="py-2.5 px-4 font-mono tabular-nums font-bold text-[#0F172A]">${escapeHtml(l.report_id)}</td>
          <td class="py-2.5 px-4 text-[#0F172A]">${escapeHtml(l.report_type)}</td>
          <td class="py-2.5 px-4 font-mono tabular-nums text-[#64748B]">${escapeHtml(l.start_date)} → ${escapeHtml(l.end_date)}</td>
          <td class="py-2.5 px-4 font-mono tabular-nums text-[#64748B]">${l.hub_filter_id ? `Hub #${l.hub_filter_id}` : 'ALL'}</td>
          <td class="py-2.5 px-4"><span class="status-badge ${l.report_state === 'EmptyDataset' ? 'badge-pending' : 'badge-delivered'}">${escapeHtml(l.report_state)}</span></td>
          <td class="py-2.5 px-4 text-right font-mono tabular-nums font-semibold">${l.total_delivered_orders}</td>
          <td class="py-2.5 px-4 text-right font-mono tabular-nums font-bold text-[#0F766E]">${formatVND(l.net_sales_amount)}</td>
          <td class="py-2.5 px-4 font-mono tabular-nums text-[#64748B] whitespace-nowrap">${formatDateTime(l.generated_at)}</td>
        </tr>
      `).join('');
    } catch (err) {
      showToast(`Failed to load audit history: ${err.message}`, 'error');
    }
  }

  // ==========================================================================
  // SYSTEM HEALTH & DEMO RESET (IN DEMO DRAWER)
  // ==========================================================================
  async function checkApiHealth() {
    const el = $('demo-api-health');
    if (!el) return;
    try {
      const data = await apiFetch('/api/health');
      el.textContent = `API: ${data.status || 'ok'} • ${data.team || 'Team A1'}`;
      el.className = 'font-mono text-[#10B981] font-semibold';
    } catch {
      el.textContent = 'API: unreachable';
      el.className = 'font-mono text-[#E11D48] font-semibold';
    }
  }

  function promptResetDemoDB() {
    openModal(
      {
        title: 'Reset Demo Database',
        description: 'Restore all 4 HCMC hubs, menu availability, vouchers, and 12 sample orders back to the clean seed state? Any unsaved changes will be reset.',
        confirmLabel: 'Reset Demo DB',
        confirmClass: 'btn-primary',
        requireInput: false,
      },
      async () => {
        try {
          const res = await apiFetch('/api/demo/reset', { method: 'POST' });
          state.uc1.cart = {};
          state.uc1.expandedNoteIds.clear();
          state.uc1.activeQuote = null;
          state.uc1.selectedHubId = 1;
          state.uc1.searchQuery = '';
          if ($('menu-search-input')) $('menu-search-input').value = '';
          if ($('btn-clear-search')) $('btn-clear-search').classList.add('hidden');
          state.uc3.selectedHubId = 1;
          state.uc3.selectedOrderId = null;
          state.uc4.currentReport = null;
          $('receipt-modal').classList.add('hidden');
          $('pending-payment-modal').classList.add('hidden');
          invalidateUC1Quote();
          resetUC2Form();
          setDeliveryCoords(
            HCMC_PRESETS.benthanh.lat,
            HCMC_PRESETS.benthanh.lng,
            HCMC_PRESETS.benthanh.address,
            HCMC_PRESETS.benthanh.district,
            false
          );

          await refreshHubsCache();
          renderLocationHubCards();
          await loadUC1Menu(1);
          await loadUC1PendingPayments();
          if (state.activeTab === 'portal-signin') {
            await showStaffSignInView(false);
          } else {
            await switchTab(state.activeTab);
          }
          closeDemoDrawer();
          showToast(res.message || 'Demo database reset to clean seed state!', 'success');
        } catch (err) {
          showToast(`Reset failed: ${err.message}`, 'error');
        }
      }
    );
  }

  // ==========================================================================
  // EVENT BINDINGS & INITIALIZATION
  // ==========================================================================
  function bindEvents() {
    // Storefront Navigation & Modals
    $('btn-brand-home').addEventListener('click', () => switchTab('uc1'));
    $('btn-open-location-modal').addEventListener('click', openLocationModal);
    $('btn-hero-change-location').addEventListener('click', openLocationModal);
    $('btn-bag-change-hub').addEventListener('click', openLocationModal);
    $('btn-bag-edit-address').addEventListener('click', openLocationModal);
    $('btn-close-location-modal').addEventListener('click', closeLocationModal);
    $('btn-cancel-location-modal').addEventListener('click', closeLocationModal);
    $('btn-confirm-location').addEventListener('click', closeLocationModal);
    $('location-modal').addEventListener('click', (ev) => {
      if (ev.target === $('location-modal')) closeLocationModal();
    });

    $('btn-scroll-cart').addEventListener('click', () => {
      const panel = $('bag-panel');
      if (panel) panel.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });

    // Portal Navigation & 1-Click Role-Based Sign-In
    $('btn-open-portal').addEventListener('click', () => openStaffPortal(true));
    $('btn-back-storefront').addEventListener('click', () => switchTab('uc1'));
    $('btn-signin-admin').addEventListener('click', () => signInStaffRole('admin'));
    $('btn-signin-kitchen').addEventListener('click', () => signInStaffRole('kitchen'));
    $('btn-signin-manager').addEventListener('click', () => signInStaffRole('manager'));
    $('btn-switch-role').addEventListener('click', switchStaffRole);
    $('btn-staff-signout').addEventListener('click', signOutStaff);
    document.querySelectorAll('.portal-tab').forEach((btn) => {
      btn.addEventListener('click', () => switchTab(btn.dataset.tab));
    });

    // Bilingual Language Switchers (Storefront + Portal)
    const setLang = (lang) => {
      state.lang = lang;
      applyTranslations();
    };
    $('lang-vi').addEventListener('click', () => setLang('vi'));
    $('lang-en').addEventListener('click', () => setLang('en'));
    $('portal-lang-vi').addEventListener('click', () => setLang('vi'));
    $('portal-lang-en').addEventListener('click', () => setLang('en'));

    // Menu Live Search
    const searchInput = $('menu-search-input');
    const clearSearchBtn = $('btn-clear-search');
    searchInput.addEventListener('input', () => {
      state.uc1.searchQuery = searchInput.value;
      clearSearchBtn.classList.toggle('hidden', !searchInput.value);
      renderUC1Menu();
    });
    clearSearchBtn.addEventListener('click', () => {
      searchInput.value = '';
      state.uc1.searchQuery = '';
      clearSearchBtn.classList.add('hidden');
      renderUC1Menu();
    });

    // Storefront Address Sync
    $('uc1-address').addEventListener('input', () => {
      invalidateUC1Quote();
      updateStorefrontChrome();
    });
    $('uc1-district').addEventListener('input', () => {
      invalidateUC1Quote();
      updateStorefrontChrome();
    });

    // Modal Landmarks (Ben Thanh, Landmark 81)
    document.querySelectorAll('[data-preset]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const p = HCMC_PRESETS[btn.dataset.preset];
        if (p) setDeliveryCoords(p.lat, p.lng, p.address, p.district, true);
      });
    });

    // Customer Profile & Payment Controls
    $('btn-cust-local').addEventListener('click', () => setCustomerType('LOCAL'));
    $('btn-cust-tourist').addEventListener('click', () => setCustomerType('TOURIST'));
    $('btn-pay-cod').addEventListener('click', () => setPaymentMethod('COD'));
    $('btn-pay-online').addEventListener('click', () => setPaymentMethod('ONLINE'));

    // Bag, Quotation, Promo, Submit Order
    $('btn-clear-cart').addEventListener('click', () => {
      state.uc1.cart = {};
      state.uc1.expandedNoteIds.clear();
      invalidateUC1Quote();
      renderUC1Menu();
      renderUC1Cart();
      updateStorefrontChrome();
    });
    $('btn-request-quote').addEventListener('click', requestUC1Quotation);
    $('btn-apply-voucher').addEventListener('click', applyUC1Voucher);
    $('uc1-voucher-input').addEventListener('keydown', (ev) => {
      if (ev.key === 'Enter') {
        ev.preventDefault();
        applyUC1Voucher();
      }
    });
    document.querySelectorAll('.voucher-pill').forEach((pill) => {
      pill.addEventListener('click', () => {
        $('uc1-voucher-input').value = pill.dataset.code;
        if (state.uc1.activeQuote) applyUC1Voucher();
      });
    });
    $('btn-submit-order').addEventListener('click', submitUC1Order);

    // Pending Payment Modal
    $('btn-toggle-pending-drawer').addEventListener('click', async () => {
      $('pending-payment-modal').classList.remove('hidden');
      await loadUC1PendingPayments();
    });
    $('btn-close-pending-drawer').addEventListener('click', () => $('pending-payment-modal').classList.add('hidden'));
    $('pending-payment-modal').addEventListener('click', (ev) => {
      if (ev.target === $('pending-payment-modal')) $('pending-payment-modal').classList.add('hidden');
    });
    $('btn-refresh-pending').addEventListener('click', loadUC1PendingPayments);

    // Receipt Modal
    $('btn-close-receipt-modal').addEventListener('click', () => $('receipt-modal').classList.add('hidden'));
    $('receipt-modal').addEventListener('click', (ev) => {
      if (ev.target === $('receipt-modal')) $('receipt-modal').classList.add('hidden');
    });
    $('btn-new-order').addEventListener('click', () => {
      $('receipt-modal').classList.add('hidden');
      state.uc1.cart = {};
      state.uc1.expandedNoteIds.clear();
      invalidateUC1Quote();
      $('uc1-voucher-input').value = '';
      renderUC1Menu();
      renderUC1Cart();
      updateStorefrontChrome();
    });
    $('btn-receipt-retry-pay').addEventListener('click', async () => {
      if (!state.uc1.latestReceipt) return;
      await retryPendingOrder(
        state.uc1.latestReceipt.order_id,
        $('receipt-retry-channel').value,
        getGatewaySimResult()
      );
    });
    $('btn-receipt-cancel-order').addEventListener('click', async () => {
      if (!state.uc1.latestReceipt) return;
      await retryPendingOrder(
        state.uc1.latestReceipt.order_id,
        $('receipt-retry-channel').value,
        'EXPIRED'
      );
    });

    // Hidden Demo & QA Drawer (Footer trigger + Ctrl+Shift+D / Cmd+Shift+D)
    $('btn-open-demo-drawer').addEventListener('click', openDemoDrawer);
    $('btn-close-demo-drawer').addEventListener('click', closeDemoDrawer);
    $('demo-drawer-backdrop').addEventListener('click', closeDemoDrawer);
    document.addEventListener('keydown', (ev) => {
      if ((ev.ctrlKey || ev.metaKey) && ev.shiftKey && ev.key.toLowerCase() === 'd') {
        ev.preventDefault();
        toggleDemoDrawer();
      } else if (ev.key === 'Escape') {
        closeDemoDrawer();
        $('location-modal').classList.add('hidden');
        $('pending-payment-modal').classList.add('hidden');
        $('receipt-modal').classList.add('hidden');
        closeModal();
      }
    });

    document.querySelectorAll('[data-demo-view]').forEach((btn) => {
      btn.addEventListener('click', async () => {
        closeDemoDrawer();
        const view = btn.dataset.demoView;
        if (view === 'uc1') {
          await switchTab('uc1');
        } else if (TAB_TO_ROLE[view]) {
          await signInStaffRole(TAB_TO_ROLE[view]);
        }
      });
    });

    $('btn-qa-cuchi').addEventListener('click', async () => {
      const p = HCMC_PRESETS.cuchi;
      await switchTab('uc1');
      setDeliveryCoords(p.lat, p.lng, p.address, p.district, true);
      closeDemoDrawer();
      if (Object.values(state.uc1.cart).length > 0) {
        await requestUC1Quotation();
      } else {
        showToast('Delivery pin moved to Cu Chi (> 25 km). Add an item & click Review Total to test Out-of-Radius.', 'info');
      }
    });

    $('btn-qa-busy-q7').addEventListener('click', async () => {
      await switchTab('uc1');
      await selectUC1Hub(3);
      closeDemoDrawer();
      if (Object.values(state.uc1.cart).length > 0) {
        await requestUC1Quotation();
      } else {
        showToast('Selected Busy Hub Q7 (16/20 active). Add an item & click Review Total to test Hub Overloaded.', 'info');
      }
    });

    $('btn-qa-expired-promo').addEventListener('click', async () => {
      await switchTab('uc1');
      $('uc1-voucher-input').value = 'OLD2025';
      closeDemoDrawer();
      if (state.uc1.activeQuote) {
        await applyUC1Voucher();
      } else if (Object.values(state.uc1.cart).length > 0) {
        await requestUC1Quotation();
        if (state.uc1.activeQuote) await applyUC1Voucher();
      } else {
        showToast('Add an item & click Review Total first, then apply OLD2025.', 'info');
      }
    });

    $('btn-qa-expire-pending').addEventListener('click', async () => {
      await loadUC1PendingPayments();
      if (state.uc1.pendingOrders.length === 0) {
        showToast('No PendingPayment orders currently in queue.', 'warning');
        return;
      }
      const target = state.uc1.pendingOrders[0];
      closeDemoDrawer();
      await retryPendingOrder(target.order_id, target.payment_channel, 'EXPIRED');
    });

    $('btn-reset-demo').addEventListener('click', promptResetDemoDB);

    // Reusable Modal Wiring
    $('modal-close').addEventListener('click', closeModal);
    $('modal-cancel').addEventListener('click', closeModal);
    $('modal-confirm').addEventListener('click', () => {
      if (modalConfirmHandler) modalConfirmHandler();
    });
    $('app-modal').addEventListener('click', (ev) => {
      if (ev.target === $('app-modal')) closeModal();
    });

    // Portal Tab 1: Hub Operations (UC2)
    $('uc2-status-filters').querySelectorAll('.filter-pill').forEach((btn) => {
      btn.addEventListener('click', async () => {
        state.uc2.statusFilter = btn.dataset.status;
        $('uc2-status-filters').querySelectorAll('.filter-pill').forEach((b) => {
          b.classList.toggle('active', b === btn);
        });
        await loadUC2Data();
      });
    });
    $('uc2-hub-form').addEventListener('submit', submitUC2HubForm);
    $('btn-uc2-reset-form').addEventListener('click', resetUC2Form);
    $('btn-uc2-cancel-edit').addEventListener('click', resetUC2Form);
    $('btn-uc2-refresh-audit').addEventListener('click', loadUC2Data);

    // Portal Tab 2: Kitchen Display (UC3)
    $('uc3-hub-select').addEventListener('change', async (ev) => {
      state.uc3.selectedHubId = Number(ev.target.value);
      await loadUC3Queue(false);
    });
    $('btn-uc3-refresh').addEventListener('click', () => loadUC3Queue(true));
    $('uc3-queue-filters').querySelectorAll('.q-filter-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.uc3.queueFilter = btn.dataset.qfilter;
        $('uc3-queue-filters').querySelectorAll('.q-filter-btn').forEach((b) => {
          b.classList.toggle('active', b === btn);
        });
        renderUC3Queue();
      });
    });
    $('btn-uc3-confirm').addEventListener('click', confirmUC3Order);
    $('btn-uc3-reject').addEventListener('click', rejectUC3Order);
    $('btn-uc3-sim-sla').addEventListener('click', simulateUC3Sla);
    $('btn-uc3-deliver').addEventListener('click', () => simulateUC3Fulfilment('DELIVERED'));
    $('btn-uc3-fail-delivery').addEventListener('click', () => simulateUC3Fulfilment('DELIVERY_FAILED'));
    $('btn-uc3-archive').addEventListener('click', archiveUC3Order);

    // Portal Tab 3: Analytics (UC4)
    $('btn-uc4-generate').addEventListener('click', generateUC4Report);
    $('btn-uc4-export-csv').addEventListener('click', () => exportUC4Report('CSV'));
    $('btn-uc4-export-pdf').addEventListener('click', () => exportUC4Report('PDF'));
    $('btn-uc4-refresh-audit').addEventListener('click', loadUC4AuditLogs);
    $('btn-uc4-preset-nov').addEventListener('click', () => {
      $('uc4-start-date').value = '2026-11-01';
      $('uc4-end-date').value = todayISO();
      $('uc4-hub-filter').value = '';
      generateUC4Report();
    });
    $('btn-uc4-preset-empty').addEventListener('click', () => {
      $('uc4-start-date').value = '2025-01-01';
      $('uc4-end-date').value = '2025-01-02';
      $('uc4-hub-filter').value = '';
      generateUC4Report();
    });

    // Hash change listener (#portal, #portal/admin, #portal/kitchen, #portal/analytics)
    window.addEventListener('hashchange', () => {
      navigateFromHash(false);
    });
  }

  async function bootstrap() {
    if ($('uc4-end-date')) {
      $('uc4-end-date').value = todayISO();
    }
    setInterval(() => {
      document.querySelectorAll('[data-retry-countdown]').forEach((el) => {
        if (!el.dataset.retryCountdown) return;
        const cd = formatCountdown(el.dataset.retryCountdown);
        if (!cd) return;
        el.textContent = cd.label;
        if (cd.expired) {
          el.className = 'px-2 py-0.5 rounded-full text-[10px] font-mono font-bold tabular-nums bg-rose-100 text-[#E11D48]';
        }
      });
    }, 1000);

    state.staffRole = readStoredStaffRole();
    bindEvents();
    updateAllowedChannelsUI();
    applyTranslations();
    checkApiHealth();

    await refreshHubsCache();
    renderLocationHubCards();
    updateStorefrontChrome();
    await loadUC1Menu(state.uc1.selectedHubId);
    await loadUC1PendingPayments();

    await navigateFromHash(false);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', bootstrap);
  } else {
    bootstrap();
  }
})();
