/**
 * SaigonBite Culinary OS v2.0 — Frontend SPA Controller (UC1–UC4)
 * Team A1 • Author: Le Trung Hung (522H0032)
 * Strictly aligned with docs/CONTRACTS.md and src/dto/schemas.py
 */

(() => {
  'use strict';

  // ==========================================================================
  // BILINGUAL DICTIONARY (EN / VI) — UC1 & Topbar
  // ==========================================================================
  const I18N = {
    en: {
      brand_subtitle: 'Ho Chi Minh City Cloud-Kitchen Delivery Hub Platform',
      tab_uc1: 'Customer Order',
      tab_uc2: 'Admin Hubs',
      tab_uc3: 'Kitchen Queue',
      tab_uc4: 'Manager Reports',
      btn_swagger: 'Swagger API',
      btn_reset_demo: 'Reset Demo DB',
      uc1_title: 'Place an Order — Multi-Brand Hub Checkout',
      uc1_subtitle: 'Select hub & HCMC drop-off pin, browse virtual brands, request real-time quotation, apply voucher, and pay via COD or Online Gateway.',
      uc1_pending_drawer_btn: 'PendingPayment Retry',
      uc1_pending_drawer_title: 'PendingPayment Retry Queue (10-Minute Recovery Window • DR-01)',
      uc1_pending_drawer_desc: 'Declined ONLINE orders stay persisted in PendingPayment for retry or 10-minute expiration to Cancelled.',
      uc1_customer_heading: '1. Customer Profile',
      cust_local: 'Local Customer',
      cust_tourist: 'Foreign Tourist',
      lbl_customer_name: 'Customer Name',
      lbl_vn_phone: 'VN Phone Number',
      lbl_guest_name: 'Guest Full Name',
      lbl_passport: 'Passport Number',
      lbl_hotel_name: 'Hotel Name',
      lbl_room_number: 'Room Number',
      lbl_allowed_channels: 'Allowed Payment Channels:',
      uc1_hub_map_heading: '2. Cloud-Kitchen Hub & HCMC Delivery Map',
      lbl_select_hub: 'Select Fulfillment Hub',
      lbl_live_distance: 'Estimated Radial Distance',
      lbl_quick_landmarks: 'Quick HCMC Demo Landmarks (Click to Drop Pin)',
      preset_benthanh: 'Ben Thanh Market (Q1 ~0.6 km)',
      preset_landmark81: 'Landmark 81 (Binh Thanh ~3.9 km)',
      preset_cuchi: 'Cu Chi (> 25 km — Out of Radius)',
      map_hint: 'Click anywhere on Ho Chi Minh City or drag the coral delivery pin to test Haversine radius validation.',
      lbl_delivery_address: 'Delivery Address',
      lbl_delivery_district: 'District',
      uc1_menu_heading: '3. Virtual Brand & Menu Browser',
      uc1_menu_sub: 'Availability is synced per selected Hub (e.g., Cold-Press Juice #9 is Out of Stock at Hub 1).',
      uc1_checkout_heading: 'Checkout & SSD Quotation Flow',
      btn_clear_cart: 'Clear Cart',
      btn_step1_quote: '1. Request Quotation',
      uc1_alt_hubs_title: 'Alternative Quiet / Available Hubs (1-Click Switch):',
      lbl_subtotal: 'Subtotal',
      lbl_delivery_fee: 'Delivery Fee',
      lbl_quiet_discount: 'Quiet-Kitchen Incentive (5%)',
      lbl_voucher_discount: 'Voucher',
      lbl_final_total: 'Final Total',
      lbl_step2_voucher: '2. Apply Promotional Voucher (Optional)',
      btn_step2_voucher: '2. Apply Voucher',
      lbl_step3_payment: '3. Payment Method & Submit',
      lbl_pay_channel: 'Payment Channel',
      lbl_gateway_sim: 'Gateway Simulator',
      btn_step3_submit: '3. Submit Order',
      all_brands: 'All Brands',
      out_of_stock: 'Out of Stock',
      add_to_cart: 'Add',
      cart_empty: 'Cart is empty. Add items from the menu to request a quotation.',
      item_note_placeholder: 'Special kitchen note (e.g., less chili)...',
      within_radius: 'Within',
      outside_radius: 'Exceeds',
      step1_title: 'Quote & Distance',
      step1_sub: 'Haversine + Fee',
      step2_title: 'Voucher',
      step2_sub: 'Promo / Quiet',
      step3_title: 'Payment & Lock',
      step3_sub: 'COD / Gateway',
      eligible_badge: 'Eligible',
      oob_badge: 'Out of Radius',
      uc2_title: 'Manage Hubs & Kitchen Capacity',
      uc2_subtitle: 'Configure HCMC cloud-kitchen hubs, live segmented capacity meters (30% Quiet / 80% Busy), lifecycle controls, and audit trail.',
      uc3_title: 'Kitchen Order Queue & Atomic Confirmation',
      uc3_subtitle: 'High-contrast KDS display • Strict NFR-04 PII masking • Atomic confirm/load increment (NFR-03) • A-06 5-min SLA alert.',
      uc3_inspector_title: 'Order Preparation Inspector',
      uc3_inspector_sub: 'Select a ticket from the queue to inspect masked details and act.',
      uc3_prep_ticket: 'Kitchen Preparation Ticket',
      uc4_title: 'Executive Management Reports & Analytics',
      uc4_subtitle: 'Exact Decimal reconciliation (NFR-05), sub-3s aggregation (NFR-02), hub workload breakdown, and CSV/PDF export.',
      btn_export_csv: '⬇ Export CSV',
      btn_export_pdf: '⬇ Export PDF',
      lbl_report_type: 'Report Type',
      lbl_start_date: 'Start Date',
      lbl_end_date: 'End Date',
      lbl_hub_filter: 'Hub Filter (Includes Archived)',
      btn_generate_report: 'Generate Report',
    },
    vi: {
      brand_subtitle: 'Nền tảng Bếp Trung Tâm & Giao Đồ Ăn TP.HCM',
      tab_uc1: 'Đặt Hàng (Khách)',
      tab_uc2: 'Quản Lý Hub (Admin)',
      tab_uc3: 'Hàng Đợi Bếp',
      tab_uc4: 'Báo Cáo Quản Lý',
      btn_swagger: 'Tài Liệu API',
      btn_reset_demo: 'Khôi Phục Dữ Liệu',
      uc1_title: 'Đặt Món — Thanh Toán Đa Thương Hiệu Theo Hub',
      uc1_subtitle: 'Chọn Hub & ghim vị trí giao tại TP.HCM, chọn món từ các thương hiệu ảo, lấy báo giá, áp mã giảm giá và thanh toán COD / Trực tuyến.',
      uc1_pending_drawer_btn: 'Thử Lại Thanh Toán',
      uc1_pending_drawer_title: 'Đơn Chờ Thanh Toán Lại (Cửa Sổ 10 Phút • DR-01)',
      uc1_pending_drawer_desc: 'Đơn ONLINE bị từ chối được lưu ở trạng thái PendingPayment để thử lại hoặc tự hủy sau 10 phút.',
      uc1_customer_heading: '1. Hồ Sơ Khách Hàng',
      cust_local: 'Khách Nội Địa',
      cust_tourist: 'Khách Du Lịch Quốc Tế',
      lbl_customer_name: 'Họ Tên Khách Hàng',
      lbl_vn_phone: 'Số Điện Thoại VN',
      lbl_guest_name: 'Họ Tên Du Khách',
      lbl_passport: 'Số Hộ Chiếu (Passport)',
      lbl_hotel_name: 'Tên Khách Sạn',
      lbl_room_number: 'Số Phòng',
      lbl_allowed_channels: 'Kênh Thanh Toán Hỗ Trợ:',
      uc1_hub_map_heading: '2. Chọn Bếp Trung Tâm & Bản Đồ Giao Hàng TP.HCM',
      lbl_select_hub: 'Chọn Hub Thực Hiện Đơn',
      lbl_live_distance: 'Khoảng Cách Đường Chim Bay',
      lbl_quick_landmarks: 'Địa Điểm Demo Nhanh Tại TP.HCM (Nhấn Để Ghim)',
      preset_benthanh: 'Chợ Bến Thành (Q1 ~0.6 km)',
      preset_landmark81: 'Landmark 81 (Bình Thạnh ~3.9 km)',
      preset_cuchi: 'Củ Chi (> 25 km — Ngoài Bán Kính)',
      map_hint: 'Nhấn bất kỳ vị trí nào trên TP.HCM hoặc kéo ghim màu đỏ cam để kiểm tra bán kính Haversine.',
      lbl_delivery_address: 'Địa Chỉ Giao Hàng',
      lbl_delivery_district: 'Quận / Huyện',
      uc1_menu_heading: '3. Thực Đơn Thương Hiệu Ảo',
      uc1_menu_sub: 'Tình trạng còn món đồng bộ theo từng Hub (VD: Nước ép #9 hết hàng tại Hub 1).',
      uc1_checkout_heading: 'Giỏ Hàng & Quy Trình Báo Giá (SSD)',
      btn_clear_cart: 'Xóa Giỏ',
      btn_step1_quote: '1. Yêu Cầu Báo Giá',
      uc1_alt_hubs_title: 'Hub Thay Thế Khả Dụng / Ít Tải (Chuyển 1 Chạm):',
      lbl_subtotal: 'Tạm Tính',
      lbl_delivery_fee: 'Phí Giao Hàng',
      lbl_quiet_discount: 'Ưu Đãi Bếp Ít Tải (5%)',
      lbl_voucher_discount: 'Mã Giảm Giá',
      lbl_final_total: 'Tổng Thanh Toán',
      lbl_step2_voucher: '2. Áp Dụng Mã Khuyến Mãi (Tùy Chọn)',
      btn_step2_voucher: '2. Áp Mã',
      lbl_step3_payment: '3. Thanh Toán & Gửi Đơn',
      lbl_pay_channel: 'Kênh Thanh Toán',
      lbl_gateway_sim: 'Giả Lập Cổng Thanh Toán',
      btn_step3_submit: '3. Đặt Hàng Ngay',
      all_brands: 'Tất Cả Thương Hiệu',
      out_of_stock: 'Hết Món',
      add_to_cart: 'Thêm',
      cart_empty: 'Giỏ hàng đang trống. Vui lòng chọn món từ thực đơn để lấy báo giá.',
      item_note_placeholder: 'Ghi chú cho bếp (VD: ít cay, tách nước)...',
      within_radius: 'Trong',
      outside_radius: 'Vượt quá',
      step1_title: 'Báo Giá & Khoảng Cách',
      step1_sub: 'Haversine + Phí Giao',
      step2_title: 'Mã Giảm Giá',
      step2_sub: 'Voucher / Ít Tải',
      step3_title: 'Thanh Toán & Khóa',
      step3_sub: 'COD / Cổng Online',
      eligible_badge: 'Hợp Lệ',
      oob_badge: 'Ngoài Bán Kính',
      uc2_title: 'Quản Lý Hub & Công Suất Bếp',
      uc2_subtitle: 'Cấu hình bếp trung tâm TP.HCM, thanh tải 20 mức (30% Ít tải / 80% Bận), trạng thái hoạt động và nhật ký kiểm toán.',
      uc3_title: 'Hàng Đợi Bếp & Xác Nhận Giao Dịch Nguyên Tử',
      uc3_subtitle: 'Giao diện Bếp tối tương phản cao • Ẩn PII ở backend (NFR-04) • Cộng tải nguyên tử (NFR-03) • Cảnh báo SLA 5 phút (A-06).',
      uc3_inspector_title: 'Chi Tiết Đơn Chuẩn Bị (Đã Ẩn PII)',
      uc3_inspector_sub: 'Chọn một phiếu đơn bên trái để xem món và thao tác xác nhận/từ chối.',
      uc3_prep_ticket: 'Phiếu Chế Biến Tại Bếp',
      uc4_title: 'Báo Cáo Điều Hành & Phân Tích Dữ Liệu',
      uc4_subtitle: 'Đối soát Decimal tuyệt đối (NFR-05), tổng hợp 50k đơn < 3s (NFR-02), hiệu suất theo Hub và xuất CSV/PDF.',
      btn_export_csv: '⬇ Xuất CSV',
      btn_export_pdf: '⬇ Xuất PDF',
      lbl_report_type: 'Loại Báo Cáo',
      lbl_start_date: 'Từ Ngày',
      lbl_end_date: 'Đến Ngày',
      lbl_hub_filter: 'Lọc Theo Hub (Gồm Đã Lưu Trữ)',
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
    uc1: {
      persona: 'consumer',
      label: 'Consumer Culinary',
      pillClass: 'hidden 2xl:inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-[#E54826]/15 text-[#FF9B85] border border-[#E54826]/30 whitespace-nowrap',
    },
    uc2: {
      persona: 'ops',
      label: 'Executive Bento Ops',
      pillClass: 'hidden 2xl:inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-blue-500/15 text-blue-300 border border-blue-400/30 whitespace-nowrap',
    },
    uc3: {
      persona: 'kds',
      label: 'Obsidian Dark KDS',
      pillClass: 'hidden 2xl:inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-sky-500/15 text-[#38BDF8] border border-sky-400/35 whitespace-nowrap',
    },
    uc4: {
      persona: 'ops',
      label: 'Executive Bento BI',
      pillClass: 'hidden 2xl:inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-emerald-500/15 text-emerald-300 border border-emerald-400/30 whitespace-nowrap',
    },
  };

  // ==========================================================================
  // APPLICATION STATE
  // ==========================================================================
  const state = {
    activeTab: 'uc1',
    lang: 'en',
    hubs: [],
    // UC1
    uc1: {
      customerType: 'LOCAL',
      selectedHubId: 1,
      deliveryLat: 10.7745,
      deliveryLng: 106.7035,
      menu: [],
      selectedBrandId: 'ALL',
      cart: {}, // { [menu_item_id]: { item, quantity, notes } }
      activeQuote: null,
      hasReceipt: false,
      paymentMethod: 'COD',
      pendingOrders: [],
      map: null,
      hubMarkers: [],
      radiusCircle: null,
      distanceLine: null,
      deliveryMarker: null,
    },
    // UC2
    uc2: {
      statusFilter: 'ALL',
      hubs: [],
      auditLogs: [],
      editingHubId: null,
    },
    // UC3
    uc3: {
      selectedHubId: 1,
      queueFilter: 'ALL',
      queue: [],
      selectedOrderId: null,
      selectedOrderDetail: null,
    },
    // UC4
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
      return { color: '#DC2626', softBg: '#FEF2F2', border: '#FECACA', icon: '🍜' };
    }
    if (brandName.includes('banh mi') || brandName.includes('bánh mì') || item.brand_id === 2) {
      return { color: '#D97706', softBg: '#FFFBEB', border: '#FDE68A', icon: '🥖' };
    }
    if (brandName.includes('green') || brandName.includes('salad') || item.brand_id === 3) {
      return { color: '#16A34A', softBg: '#F0FDF4', border: '#BBF7D0', icon: '🥗' };
    }
    return { color: '#0F766E', softBg: '#F0FDFA', border: '#99F6E4', icon: '🍱' };
  }

  // ==========================================================================
  // TOAST & MODAL SYSTEM
  // ==========================================================================
  function showToast(message, type = 'info', durationMs = 4200) {
    const container = $('toast-container');
    if (!container) return;
    const icons = { success: '✓', error: '✕', warning: '⚠', info: 'ℹ' };
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `
      <span class="font-bold text-sm leading-tight mt-0.5">${icons[type] || 'ℹ'}</span>
      <div class="flex-1 leading-snug">${escapeHtml(message)}</div>
      <button type="button" class="opacity-70 hover:opacity-100 text-xs font-bold ml-1" aria-label="Dismiss">✕</button>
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
  // MULTI-PERSONA THEME SWITCHER, LANGUAGE & TAB NAVIGATION
  // ==========================================================================
  function setPersonaTheme(tabName) {
    const meta = PERSONA_META[tabName] || PERSONA_META.uc1;
    document.body.setAttribute('data-persona', meta.persona);
    const pill = $('persona-pill');
    const pillLabel = $('persona-pill-label');
    if (pill && pillLabel) {
      pill.className = meta.pillClass;
      pillLabel.textContent = meta.label;
    }
  }

  function applyTranslations() {
    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.getAttribute('data-i18n');
      if (key) el.textContent = t(key);
    });
    $('lang-vi').classList.toggle('active', state.lang === 'vi');
    $('lang-en').classList.toggle('active', state.lang === 'en');

    // Re-render dynamic bilingual areas in UC1
    renderUC1BrandFilters();
    renderUC1Menu();
    renderUC1Cart();
    updateUC1LiveDistance();
  }

  async function switchTab(tabName) {
    state.activeTab = tabName;
    setPersonaTheme(tabName);
    window.scrollTo({ top: 0, behavior: 'instant' });

    document.querySelectorAll('.nav-tab').forEach((btn) => {
      const active = btn.dataset.tab === tabName;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-selected', active ? 'true' : 'false');
    });
    document.querySelectorAll('.tab-panel').forEach((panel) => {
      panel.classList.toggle('hidden', panel.id !== `tab-${tabName}`);
    });

    if (tabName === 'uc1') {
      await refreshHubsCache();
      renderUC1HubSelector();
      if (state.uc1.map) {
        setTimeout(() => {
          state.uc1.map.invalidateSize();
          renderUC1MapLayers();
        }, 60);
      }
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

  async function refreshHubsCache() {
    try {
      const hubs = await apiFetch('/api/uc2/hubs?status_filter=ALL');
      state.hubs = Array.isArray(hubs) ? hubs : [];
    } catch (err) {
      showToast(`Failed to load hubs: ${err.message}`, 'error');
    }
  }

  // ==========================================================================
  // UC1 — ORDER PLACEMENT FORM (MAP, MENU, QUOTATION, VOUCHER, PAYMENT, RETRY)
  // ==========================================================================
  function updateUC1Stepper() {
    const s1 = $('uc1-step-1');
    const s2 = $('uc1-step-2');
    const s3 = $('uc1-step-3');
    if (!s1 || !s2 || !s3) return;

    [s1, s2, s3].forEach((el) => el.classList.remove('is-active', 'is-done'));

    if (state.uc1.hasReceipt) {
      s1.classList.add('is-done');
      s2.classList.add('is-done');
      s3.classList.add('is-done');
      return;
    }

    const q = state.uc1.activeQuote;
    if (!q || !q.eligible) {
      s1.classList.add('is-active');
      return;
    }

    // Quote is active & eligible
    s1.classList.add('is-done');
    const hasVoucher = Boolean(q.voucher_code && Number(q.voucher_discount || 0) > 0);
    if (hasVoucher) {
      s2.classList.add('is-done');
      s3.classList.add('is-active');
    } else {
      s2.classList.add('is-active');
      s3.classList.add('is-active');
    }
  }

  function initUC1Map() {
    if (state.uc1.map || typeof L === 'undefined') return;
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

    marker.bindTooltip('Customer Delivery Pin (Drag me)', { direction: 'top', offset: [0, -28] });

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

    // Clear existing hub pins, radius circle, and connecting polyline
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
          ${hub.is_quiet_kitchen ? '<span style="color:#0F766E;font-weight:700;">⚡ Quiet Kitchen 5% Off</span><br/>' : ''}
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

    // Draw selected hub's service radius circle + dashed connecting polyline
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
          color: outOfRange ? '#E11D48' : '#E54826',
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
    $('uc1-coords-readout').textContent = `${state.uc1.deliveryLat.toFixed(4)}, ${state.uc1.deliveryLng.toFixed(4)}`;
    if (address !== null && address !== undefined) $('uc1-address').value = address;
    if (district !== null && district !== undefined) $('uc1-district').value = district;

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
    renderUC1MapLayers();
  }

  function updateUC1LiveDistance() {
    const selectedHub = state.hubs.find((h) => h.hub_id === Number(state.uc1.selectedHubId));
    const valEl = $('uc1-live-distance-val');
    const stEl = $('uc1-live-distance-status');
    const quietBadge = $('uc1-hub-quiet-badge');
    const floatBadge = $('uc1-map-floating-badge');
    const floatText = $('uc1-map-badge-text');
    if (!selectedHub) return;

    const dist = haversineKm(
      selectedHub.latitude,
      selectedHub.longitude,
      state.uc1.deliveryLat,
      state.uc1.deliveryLng
    );
    valEl.textContent = `${dist.toFixed(2)} km`;

    const ok = dist <= selectedHub.max_radius_km;
    stEl.textContent = ok
      ? `${t('within_radius')} ${selectedHub.max_radius_km} km`
      : `${t('outside_radius')} ${selectedHub.max_radius_km} km`;
    stEl.className = ok
      ? 'text-xs font-sans font-semibold px-2 py-0.5 rounded-full bg-[#CCFBF1] text-[#0F766E]'
      : 'text-xs font-sans font-semibold px-2 py-0.5 rounded-full bg-rose-100 text-[#E11D48]';

    if (floatBadge && floatText) {
      floatBadge.className = `map-floating-badge tabular-nums ${ok ? 'is-eligible' : 'is-oob'}`;
      floatText.textContent = `${dist.toFixed(2)} km • ${ok ? t('eligible_badge') : t('oob_badge')}`;
    }

    quietBadge.classList.toggle('hidden', !selectedHub.is_quiet_kitchen);
  }

  function renderUC1HubSelector() {
    const sel = $('uc1-hub-select');
    if (!sel) return;
    const prev = state.uc1.selectedHubId;
    sel.innerHTML = '';
    state.hubs.forEach((hub) => {
      const opt = document.createElement('option');
      opt.value = hub.hub_id;
      const quietTag = hub.is_quiet_kitchen ? ' ⚡ Quiet -5%' : '';
      opt.textContent = `#${hub.hub_id} ${hub.hub_name} [${hub.operating_status} • ${hub.active_orders_count}/${hub.max_concurrent_orders}]${quietTag}`;
      sel.appendChild(opt);
    });
    if (state.hubs.some((h) => h.hub_id === Number(prev))) {
      sel.value = String(prev);
    } else if (state.hubs.length > 0) {
      state.uc1.selectedHubId = state.hubs[0].hub_id;
      sel.value = String(state.uc1.selectedHubId);
    }
    updateUC1LiveDistance();
    renderUC1MapLayers();
  }

  async function selectUC1Hub(hubId) {
    state.uc1.selectedHubId = Number(hubId);
    $('uc1-hub-select').value = String(state.uc1.selectedHubId);
    invalidateUC1Quote();
    updateUC1LiveDistance();
    renderUC1MapLayers();
    await loadUC1Menu(state.uc1.selectedHubId);
  }

  async function loadUC1Menu(hubId) {
    try {
      const menu = await apiFetch(`/api/catalog/hubs/${hubId}/menu`);
      state.uc1.menu = Array.isArray(menu) ? menu : [];
      // Prune unavailable items from cart if user switched hubs
      let removedCount = 0;
      Object.keys(state.uc1.cart).forEach((idStr) => {
        const item = state.uc1.menu.find((m) => m.menu_item_id === Number(idStr));
        if (!item || !item.is_available) {
          delete state.uc1.cart[idStr];
          removedCount += 1;
        } else {
          state.uc1.cart[idStr].item = item;
        }
      });
      if (removedCount > 0) {
        showToast(`${removedCount} unavailable item(s) removed after switching hub.`, 'warning');
      }
      renderUC1BrandFilters();
      renderUC1Menu();
      renderUC1Cart();
    } catch (err) {
      showToast(`Could not load hub menu: ${err.message}`, 'error');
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
    const items = state.uc1.menu.filter(
      (m) => state.uc1.selectedBrandId === 'ALL' || String(m.brand_id) === String(state.uc1.selectedBrandId)
    );

    if (items.length === 0) {
      grid.innerHTML = `<div class="col-span-2 py-8 text-center text-sm text-[#78716C]">No menu items found.</div>`;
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
        <div class="menu-card ${oos ? 'menu-card-oos' : ''} ${qty > 0 ? 'in-cart' : ''}">
          <div class="brand-accent-bar" style="background:${oos ? '#CBD5E1' : brandMeta.color};"></div>
          <div>
            <div class="flex items-start justify-between gap-2">
              <span class="inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full border"
                    style="background:${brandMeta.softBg};color:${brandMeta.color};border-color:${brandMeta.border};">
                <span>${brandMeta.icon}</span>
                <span>${escapeHtml(brand)}</span>
              </span>
              ${oos
                ? `<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-rose-100 text-[#E11D48]">${escapeHtml(t('out_of_stock'))}</span>`
                : `<span class="text-[10px] text-[#78716C] font-mono tabular-nums">#${m.menu_item_id}</span>`}
            </div>
            <h3 class="font-display font-bold text-[15px] text-[#1C1917] mt-2 leading-snug">${escapeHtml(name)}</h3>
            <p class="text-[11px] font-medium text-[#78716C] mt-0.5 truncate">${escapeHtml(altName)}</p>
            <p class="text-xs text-[#78716C] mt-1 line-clamp-2 leading-relaxed">${escapeHtml(desc)}</p>
          </div>

          <div class="space-y-2 pt-2.5 border-t border-[#ECE7DF]">
            <div class="flex items-center justify-between gap-2">
              <span class="font-mono font-bold tabular-nums text-sm text-[#E54826]">${formatVND(m.unit_price)}</span>
              ${oos
                ? `<button type="button" disabled class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-stone-200 text-stone-500 cursor-not-allowed" title="Unavailable at selected Hub">${escapeHtml(t('out_of_stock'))}</button>`
                : qty === 0
                  ? `<button type="button" data-add="${m.menu_item_id}" class="btn-primary text-xs py-1.5 px-3.5">+ ${escapeHtml(t('add_to_cart'))}</button>`
                  : `<div class="inline-flex items-center gap-1.5 bg-[#FAF7F2] rounded-lg p-0.5 border border-[#ECE7DF]">
                      <button type="button" data-dec="${m.menu_item_id}" class="w-7 h-7 rounded-md bg-white hover:bg-stone-100 border border-[#ECE7DF] font-bold text-[#1C1917] cursor-pointer">−</button>
                      <span class="w-6 text-center font-mono tabular-nums text-xs font-bold text-[#1C1917]">${qty}</span>
                      <button type="button" data-inc="${m.menu_item_id}" class="w-7 h-7 rounded-md bg-[#E54826] hover:bg-[#C93818] font-bold text-white cursor-pointer">+</button>
                    </div>`
              }
            </div>
            ${qty > 0 && !oos ? `
              <input type="text" data-note="${m.menu_item_id}" value="${escapeHtml(cartEntry.notes || '')}"
                     placeholder="${escapeHtml(t('item_note_placeholder'))}"
                     class="w-full px-2.5 py-1.5 text-xs rounded-lg border border-[#ECE7DF] bg-[#FAF7F2] focus:bg-white focus:border-[#0F766E] outline-none" />
            ` : ''}
          </div>
        </div>
      `;
    }).join('');

    grid.querySelectorAll('[data-add]').forEach((b) => b.addEventListener('click', () => updateCartQty(Number(b.dataset.add), 1)));
    grid.querySelectorAll('[data-inc]').forEach((b) => b.addEventListener('click', () => updateCartQty(Number(b.dataset.inc), 1)));
    grid.querySelectorAll('[data-dec]').forEach((b) => b.addEventListener('click', () => updateCartQty(Number(b.dataset.dec), -1)));
    grid.querySelectorAll('[data-note]').forEach((inp) => {
      inp.addEventListener('input', () => {
        const id = Number(inp.dataset.note);
        if (state.uc1.cart[id]) {
          state.uc1.cart[id].notes = inp.value;
          invalidateUC1Quote();
        }
      });
    });
  }

  function updateCartQty(menuItemId, delta) {
    const item = state.uc1.menu.find((m) => m.menu_item_id === menuItemId);
    if (!item || !item.is_available) return;
    const current = state.uc1.cart[menuItemId];
    const nextQty = (current ? current.quantity : 0) + delta;
    if (nextQty <= 0) {
      delete state.uc1.cart[menuItemId];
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
  }

  function renderUC1Cart() {
    const wrap = $('uc1-cart-items');
    if (!wrap) return;
    const entries = Object.values(state.uc1.cart);
    if (entries.length === 0) {
      wrap.innerHTML = `<div class="p-4 rounded-xl bg-[#FAF7F2] border border-dashed border-[#ECE7DF] text-xs text-[#78716C] text-center">${escapeHtml(t('cart_empty'))}</div>`;
      return;
    }

    wrap.innerHTML = entries.map(({ item, quantity, notes }) => {
      const name = state.lang === 'vi' ? item.item_name_vi : item.item_name_en;
      const lineTotal = Number(item.unit_price) * quantity;
      return `
        <div class="flex items-center justify-between gap-2 p-2.5 rounded-xl bg-[#FAF7F2] border border-[#ECE7DF] text-xs">
          <div class="min-w-0 flex-1">
            <div class="font-semibold text-[#1C1917] truncate"><span class="font-mono tabular-nums">${quantity}×</span> ${escapeHtml(name)}</div>
            ${notes ? `<div class="text-[11px] text-[#78716C] italic truncate">Note: ${escapeHtml(notes)}</div>` : ''}
          </div>
          <div class="flex items-center gap-2 shrink-0">
            <span class="font-mono font-bold tabular-nums text-[#1C1917]">${formatVND(lineTotal)}</span>
            <button type="button" data-remove="${item.menu_item_id}" class="text-[#78716C] hover:text-[#E11D48] font-bold" title="Remove">✕</button>
          </div>
        </div>
      `;
    }).join('');

    wrap.querySelectorAll('[data-remove]').forEach((btn) => {
      btn.addEventListener('click', () => {
        delete state.uc1.cart[Number(btn.dataset.remove)];
        invalidateUC1Quote();
        renderUC1Menu();
        renderUC1Cart();
      });
    });
  }

  function invalidateUC1Quote() {
    state.uc1.activeQuote = null;
    state.uc1.hasReceipt = false;
    $('uc1-quote-result').classList.add('hidden');
    $('uc1-quote-error').classList.add('hidden');
    if ($('uc1-voucher-error')) $('uc1-voucher-error').classList.add('hidden');
    updateUC1Stepper();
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
    $('uc1-allowed-channels-badges').innerHTML = allowedAll
      .map((ch) => `<span class="px-2 py-0.5 rounded bg-[#FAF7F2] border border-[#ECE7DF] font-mono text-[11px] font-semibold text-[#1C1917]">${ch}</span>`)
      .join('');

    const channelSel = $('uc1-pay-channel');
    const gwWrap = $('uc1-gateway-sim-wrap');
    const isCod = state.uc1.paymentMethod === 'COD';
    const channels = isCod ? ['CASH'] : (isLocal ? ['VNPAY', 'MOMO'] : ['VISA', 'MASTERCARD']);
    channelSel.innerHTML = channels.map((c) => `<option value="${c}">${c}</option>`).join('');
    gwWrap.classList.toggle('hidden', isCod);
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
      showToast('Please add at least one menu item before requesting a quotation.', 'warning');
      return;
    }

    const isLocal = state.uc1.customerType === 'LOCAL';
    const customerName = (isLocal ? $('uc1-local-name').value : $('uc1-tourist-name').value).trim();
    if (!customerName) {
      showToast('Customer name is required.', 'warning');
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
      state.uc1.hasReceipt = false;
      $('uc1-receipt-card').classList.add('hidden');
      renderUC1Quote(quote);
    } catch (err) {
      showToast(`Quotation failed: ${err.message}`, 'error');
    } finally {
      btn.disabled = false;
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
      updateUC1Stepper();

      $('uc1-quote-err-code').textContent = quote.error_code || 'INELIGIBLE';
      $('uc1-quote-err-reason').textContent = quote.error_reason || 'Selected hub cannot fulfil this order.';
      $('uc1-quote-err-ms').textContent = quote.response_time_ms != null
        ? `NFR-01: ${Number(quote.response_time_ms).toFixed(1)} ms`
        : '';

      const altWrap = $('uc1-alt-hubs-wrap');
      const altList = $('uc1-alt-hubs-list');
      const alts = Array.isArray(quote.alternative_quiet_hubs) ? quote.alternative_quiet_hubs : [];
      if (alts.length > 0) {
        altWrap.classList.remove('hidden');
        altList.innerHTML = alts.map((h) => `
          <button type="button" data-switch-hub="${h.hub_id}"
                  class="w-full text-left p-2.5 rounded-xl bg-white hover:bg-[#CCFBF1]/40 border border-[#ECE7DF] hover:border-[#0F766E] flex items-center justify-between gap-2 transition cursor-pointer">
            <div>
              <div class="text-xs font-bold text-[#1C1917]">#${h.hub_id} ${escapeHtml(h.hub_name)}</div>
              <div class="text-[11px] text-[#78716C] tabular-nums">
                ${escapeHtml(h.district)} • ${h.distance_km != null ? `${Number(h.distance_km).toFixed(2)} km` : ''} • Load ${h.active_orders_count}/${h.max_concurrent_orders}
              </div>
            </div>
            <div class="flex items-center gap-1.5 shrink-0">
              ${h.is_quiet_kitchen ? '<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-[#CCFBF1] text-[#0F766E]">Quiet -5%</span>' : ''}
              <span class="text-xs font-bold text-[#E54826]">Switch →</span>
            </div>
          </button>
        `).join('');

        altList.querySelectorAll('[data-switch-hub]').forEach((b) => {
          b.addEventListener('click', async () => {
            const targetHubId = Number(b.dataset.switchHub);
            await selectUC1Hub(targetHubId);
            showToast(`Switched to Hub #${targetHubId}. Click "1. Request Quotation" again.`, 'info');
          });
        });
      } else {
        altWrap.classList.add('hidden');
      }

      showToast(`Quotation rejected (${quote.error_code || 'INELIGIBLE'})`, 'warning');
      return;
    }

    // Eligible quotation
    state.uc1.activeQuote = quote;
    errBox.classList.add('hidden');
    okBox.classList.remove('hidden');

    $('uc1-q-order-id').textContent = `#${quote.order_id}`;
    $('uc1-q-hub-meta').textContent = `${quote.hub_name} • ${Number(quote.distance_km).toFixed(2)} km / ${quote.max_radius_km} km`;
    const ms = quote.response_time_ms != null ? Number(quote.response_time_ms).toFixed(1) : '—';
    $('uc1-q-latency').textContent = `NFR-01: ${ms} ms`;

    $('uc1-q-subtotal').textContent = formatVND(quote.subtotal_amount);
    $('uc1-q-dist').textContent = `(${Number(quote.distance_km).toFixed(2)} km)`;
    $('uc1-q-fee').textContent = formatVND(quote.delivery_fee);

    const quietAmt = Number(quote.quiet_discount || 0);
    $('uc1-q-quiet-row').classList.toggle('hidden', quietAmt <= 0);
    $('uc1-q-quiet').textContent = `-${formatVND(quietAmt)}`;

    const voucherAmt = Number(quote.voucher_discount || 0);
    $('uc1-q-voucher-row').classList.toggle('hidden', voucherAmt <= 0);
    $('uc1-q-voucher-code').textContent = quote.voucher_code || '';
    $('uc1-q-voucher').textContent = `-${formatVND(voucherAmt)}`;

    $('uc1-q-total').textContent = formatVND(quote.final_total);
    updateAllowedChannelsUI();
    updateUC1Stepper();

    if (!silent) {
      showToast(`Quotation #${quote.order_id} ready (${ms} ms)`, 'success');
    }
  }

  async function applyUC1Voucher() {
    if (!state.uc1.activeQuote || !state.uc1.activeQuote.order_id) {
      showToast('Please request a quotation first (Step 1).', 'warning');
      return;
    }
    const vErrBox = $('uc1-voucher-error');
    if (vErrBox) vErrBox.classList.add('hidden');

    const code = $('uc1-voucher-input').value.trim().toUpperCase();
    if (!code) {
      showToast('Enter a voucher code (e.g., SAIGON10).', 'warning');
      return;
    }

    try {
      const updatedQuote = await apiFetch(`/api/uc1/orders/${state.uc1.activeQuote.order_id}/voucher`, {
        method: 'POST',
        body: JSON.stringify({ voucher_code: code }),
      });
      if (!updatedQuote.eligible) {
        const msg = `${updatedQuote.error_code || 'VOUCHER_INVALID'}: ${updatedQuote.error_reason || 'Voucher cannot be applied.'}`;
        if (vErrBox) {
          vErrBox.textContent = msg;
          vErrBox.classList.remove('hidden');
        }
        showToast(msg, 'warning');
        return;
      }
      renderUC1Quote(updatedQuote, { silent: true });
      showToast(`Voucher ${code} applied successfully!`, 'success');
    } catch (err) {
      if (vErrBox) {
        vErrBox.textContent = err.message;
        vErrBox.classList.remove('hidden');
      }
      showToast(`Voucher rejected: ${err.message}`, 'error');
    }
  }

  async function submitUC1Order() {
    if (!state.uc1.activeQuote || !state.uc1.activeQuote.order_id) {
      showToast('Please request a quotation first (Step 1).', 'warning');
      return;
    }
    const orderId = state.uc1.activeQuote.order_id;
    const payload = {
      payment_method: state.uc1.paymentMethod,
      payment_channel: $('uc1-pay-channel').value,
      simulate_gateway_result: state.uc1.paymentMethod === 'ONLINE' ? $('uc1-gateway-sim').value : 'APPROVED',
    };

    const btn = $('btn-submit-order');
    btn.disabled = true;
    try {
      const conf = await apiFetch(`/api/uc1/orders/${orderId}/submit`, {
        method: 'POST',
        body: JSON.stringify(payload),
      });
      state.uc4.currentReport = null;
      renderUC1Receipt(conf);
      await loadUC1PendingPayments();
      if (conf.order_status === 'PendingPayment') {
        showToast(`Order #${conf.order_id}: Online payment declined → PendingPayment retry window active.`, 'warning');
      } else {
        showToast(`Order #${conf.order_id} submitted (${conf.order_status})!`, 'success');
      }
    } catch (err) {
      showToast(`Submit order failed: ${err.message}`, 'error');
    } finally {
      btn.disabled = false;
    }
  }

  function renderUC1Receipt(conf) {
    state.uc1.hasReceipt = true;
    updateUC1Stepper();

    const card = $('uc1-receipt-card');
    const hdr = $('uc1-receipt-header');
    card.classList.remove('hidden');

    const isPendingPay = conf.order_status === 'PendingPayment';
    const isCancelled = conf.order_status === 'Cancelled';
    if (isPendingPay) {
      hdr.className = 'px-5 py-3.5 bg-amber-600 text-white flex items-center justify-between';
      card.className = 'card border-2 border-amber-400 overflow-hidden shadow-md';
      $('uc1-receipt-title').textContent = 'Payment Declined — Retry Available';
    } else if (isCancelled) {
      hdr.className = 'px-5 py-3.5 bg-slate-700 text-white flex items-center justify-between';
      card.className = 'card border-2 border-slate-400 overflow-hidden shadow-md';
      $('uc1-receipt-title').textContent = 'Order Cancelled (Payment Timeout)';
    } else {
      hdr.className = 'px-5 py-3.5 bg-[#0F766E] text-white flex items-center justify-between';
      card.className = 'card border-2 border-[#0F766E] overflow-hidden shadow-md';
      $('uc1-receipt-title').textContent = 'Order Confirmed & Routed to Kitchen';
    }

    $('uc1-receipt-subtitle').textContent = conf.hub_name || `Hub #${conf.hub_id}`;
    $('uc1-receipt-status-badge').textContent = conf.order_status;
    $('uc1-rec-order-id').textContent = `#${conf.order_id}`;
    $('uc1-rec-total').textContent = formatVND(conf.final_total);
    $('uc1-rec-payment').textContent = `${conf.payment_method} • ${conf.payment_channel} (${conf.payment_status})`;
    $('uc1-rec-locked').textContent = conf.is_address_locked ? '🔒 Address Locked' : 'Unlocked';
    $('uc1-rec-message').textContent = conf.message || '';

    const extras = [];
    if (conf.gateway_ref) extras.push(`Gateway Ref: ${conf.gateway_ref}`);
    if (conf.collect_cash_on_delivery) extras.push('Driver collects cash on delivery');
    if (conf.retry_deadline) extras.push(`Retry Deadline: ${formatDateTime(conf.retry_deadline)}`);
    $('uc1-rec-extra').textContent = extras.join('  •  ');

    // Store hub for Jump to UC3 button
    $('btn-jump-uc3').dataset.hubId = String(conf.hub_id);
    $('btn-jump-uc3').dataset.orderId = String(conf.order_id);
  }

  async function loadUC1PendingPayments() {
    try {
      const list = await apiFetch('/api/uc1/orders/pending-payment');
      state.uc1.pendingOrders = Array.isArray(list) ? list : [];
      $('uc1-pending-count').textContent = String(state.uc1.pendingOrders.length);
      renderUC1PendingPayments();
    } catch (err) {
      console.warn('PendingPayment fetch warning:', err.message);
    }
  }

  function renderUC1PendingPayments() {
    const container = $('uc1-pending-list');
    if (!container) return;
    if (state.uc1.pendingOrders.length === 0) {
      container.innerHTML = `<div class="py-5 text-center text-xs text-[#78716C]">No orders currently waiting in PendingPayment.</div>`;
      return;
    }

    container.innerHTML = state.uc1.pendingOrders.map((o) => {
      const cd = formatCountdown(o.retry_deadline);
      const isTourist = ['VISA', 'MASTERCARD'].includes(String(o.payment_channel || '').toUpperCase());
      const channels = isTourist ? ['VISA', 'MASTERCARD'] : ['VNPAY', 'MOMO'];
      const chOptions = channels.map((ch) => `<option value="${ch}" ${ch === o.payment_channel ? 'selected' : ''}>${ch}</option>`).join('');
      return `
      <div class="py-3 flex flex-wrap items-center justify-between gap-3">
        <div class="space-y-0.5">
          <div class="flex items-center gap-2 flex-wrap">
            <span class="font-mono font-bold tabular-nums text-sm text-[#1C1917]">Order #${o.order_id}</span>
            <span class="status-badge badge-pending">${escapeHtml(o.order_status)}</span>
            ${cd ? `<span data-retry-countdown="${escapeHtml(o.retry_deadline)}" class="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold tabular-nums ${cd.expired ? 'bg-rose-100 text-[#E11D48]' : 'bg-amber-100 text-amber-900'}">${cd.label}</span>` : ''}
            <span class="text-xs font-mono font-semibold tabular-nums text-[#E54826]">${formatVND(o.final_total)}</span>
          </div>
          <div class="text-xs text-[#78716C]">
            ${escapeHtml(o.hub_name)} • ${escapeHtml(o.payment_channel)} •
            <span class="font-mono tabular-nums text-amber-800">Deadline: ${formatDateTime(o.retry_deadline)}</span>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <select data-retry-channel-for="${o.order_id}" class="field-input w-auto text-xs py-1 px-2 font-mono">${chOptions}</select>
          <button type="button" data-retry-id="${o.order_id}" data-retry-res="APPROVED" class="btn-teal text-xs py-1.5 px-3">Retry (Approve)</button>
          <button type="button" data-retry-id="${o.order_id}" data-retry-res="DECLINED" class="btn-amber text-xs py-1.5 px-3">Retry (Decline)</button>
          <button type="button" data-retry-id="${o.order_id}" data-retry-res="EXPIRED" class="btn-danger text-xs py-1.5 px-3">Simulate 10m Timeout (Cancel)</button>
        </div>
      </div>
    `;
    }).join('');

    container.querySelectorAll('[data-retry-id]').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const oid = Number(btn.dataset.retryId);
        const sim = btn.dataset.retryRes;
        const chSel = container.querySelector(`[data-retry-channel-for="${oid}"]`);
        const paymentChannel = chSel ? chSel.value : null;
        try {
          const conf = await apiFetch(`/api/uc1/orders/${oid}/retry-payment`, {
            method: 'POST',
            body: JSON.stringify({
              payment_channel: paymentChannel,
              simulate_gateway_result: sim,
            }),
          });
          state.uc4.currentReport = null;
          renderUC1Receipt(conf);
          await loadUC1PendingPayments();
          const toastType = conf.order_status === 'PendingKitchen' ? 'success' : (conf.order_status === 'Cancelled' ? 'info' : 'warning');
          showToast(conf.message || `Order #${oid} updated to ${conf.order_status}`, toastType);
        } catch (err) {
          showToast(`Retry failed: ${err.message}`, 'error');
        }
      });
    });
  }

  // ==========================================================================
  // UC2 — HUB MANAGEMENT FORM (BENTO + SEGMENTED KITCHEN LOAD METER)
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
      showToast(`Failed to load Hub Management data: ${err.message}`, 'error');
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
      let gaugeColor = '#2563EB';
      let gaugeLabel = 'Active Load';
      if (h.is_archived || h.operating_status === 'Archived') {
        gaugeColor = '#64748B';
        gaugeLabel = 'Archived';
      } else if (h.operating_status === 'Inactive') {
        gaugeColor = '#D97706';
        gaugeLabel = 'Inactive (Suspended)';
      } else if (h.operating_status === 'Busy' || pct >= 80) {
        gaugeColor = '#E11D48';
        gaugeLabel = 'Busy / Peak (≥80%)';
      } else if (pct <= 30 && h.operating_status === 'Active') {
        gaugeColor = '#10B981';
        gaugeLabel = `Quiet Zone (-${Math.round(h.quiet_incentive_rate * 100)}%)`;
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
                  ${(h.is_quiet_kitchen && h.operating_status === 'Active' && !h.is_archived) ? '<span class="status-badge badge-quiet">⚡ Quiet -5%</span>' : ''}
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

          <!-- Segmented Kitchen Load Meter with 30% (Quiet) & 80% (Busy) Tick Markers -->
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
              <div class="load-tick" style="left:80%;" title="80% Busy Threshold"></div>
            </div>
            <div class="load-tick-labels tabular-nums">
              <span class="load-tick-label-30">30% Quiet</span>
              <span class="load-tick-label-80">80% Busy</span>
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
    $('uc2-hub-form').reset();
    $('uc2-edit-hub-id').value = '';
    $('uc2-radius').value = '10.0';
    $('uc2-lat').value = '10.7950';
    $('uc2-lng').value = '106.7218';
    $('uc2-max-orders').value = '20';
    $('uc2-busy-thresh').value = '16';
    $('uc2-quiet-rate').value = '0.05';

    $('uc2-form-title').textContent = 'Create New Hub';
    $('uc2-form-subtitle').textContent = 'Register a new HCMC cloud-kitchen hub & capacity.';
    $('btn-uc2-submit').textContent = 'Create Hub';
    $('btn-uc2-reset-form').classList.add('hidden');
    $('btn-uc2-cancel-edit').classList.add('hidden');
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
        description: `Temporarily suspend "${hub ? hub.hub_name : hubId}" to Inactive. Note: Hubs with active preparing orders cannot be suspended.`,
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
      ? ` ⚠ Guard Alert (FR-09): Hub currently has ${activeCount} active preparing order(s) — submitting will trigger ACTIVE_ORDERS_EXIST (HTTP 400).`
      : '';
    openModal(
      {
        title: `Archive Hub #${hubId}`,
        description: `Soft-archive "${hub ? hub.hub_name : hubId}". Historical orders remain preserved for UC4 Management Reports.${guardHint}`,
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
      tbody.innerHTML = `<tr><td colspan="6" class="py-6 text-center text-[#64748B]">No admin audit logs recorded yet.</td></tr>`;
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
  // UC3 — OBSIDIAN DARK KDS (PII MASKING, ATOMIC CONFIRM, FULFILMENT)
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
      showToast(`Failed to load Kitchen Queue: ${err.message}`, 'error');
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
      return `⏱ ${mins.toFixed(1)} min • SLA > 5m`;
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
              <span class="font-mono font-bold tabular-nums text-[24px] leading-none text-white">#${o.order_id}</span>
              <span class="status-badge ${statusBadgeClass(o.order_status)}">${escapeHtml(o.order_status)}</span>
              <span class="px-2 py-0.5 rounded text-[10px] font-bold bg-slate-800 text-slate-300 border border-slate-700">${escapeHtml(o.customer_type)}</span>
            </div>
            <span class="font-mono font-bold tabular-nums text-xs text-[#38BDF8]">${formatVND(o.final_total)}</span>
          </div>

          <div class="flex flex-wrap items-center justify-between gap-2 mt-2.5 text-xs text-slate-400">
            <span class="tabular-nums">${o.item_count} item(s) • ${escapeHtml(o.payment_method)} (${escapeHtml(o.payment_status)})</span>
            <span class="kds-sla-chip tabular-nums ${chipCls}">${escapeHtml(formatKdsTimerLabel(o, false))}</span>
          </div>

          ${showSla ? `
            <div class="mt-2.5 flex flex-wrap items-center gap-2">
              <span class="sla-badge">⚠ SLA &gt; 5m • ALERT ONLY (NO AUTO-REJECT)</span>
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

    const lines = Array.isArray(det.preparation_lines) ? det.preparation_lines : [];
    $('uc3-det-lines').innerHTML = lines.map((line) => `
      <li class="px-3.5 py-2.5 rounded-xl bg-[#0B1120] border border-slate-800 text-xs flex flex-wrap items-center gap-2">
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

    // Context-aware action panels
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
    const reason = preset === 'CUSTOM' ? custom : preset;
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
      showToast(`Simulated +5 min wait on Order #${oid} — A-06 SLA Alert active (no auto-reject).`, 'warning');
      await loadUC3Queue(true);
    } catch (err) {
      showToast(`SLA simulation failed: ${err.message}`, 'error');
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
        res.message || `Order #${oid} → ${res.order_status} (Hub load decremented to ${res.updated_hub_load}).`,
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
  // UC4 — MANAGEMENT REPORTS DASHBOARD (BENTO KPIs, CHARTS, EXPORT, AUDIT LOG)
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
        DELIVERY_PERFORMANCE: 'Delivery Performance SLA',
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
      showToast(`Failed to load report filters: ${err.message}`, 'error');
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
    // Enable export buttons
    $('btn-uc4-export-csv').disabled = false;
    $('btn-uc4-export-pdf').disabled = false;

    // NFR Proof Bar
    $('uc4-nfr-strip').classList.remove('hidden');
    $('uc4-nfr-latency').textContent = `${Number(rpt.query_latency_ms || 0).toFixed(1)} ms`;
    $('uc4-nfr-delta').textContent = formatVNDExact(rpt.reconciliation_delta);
    $('uc4-report-id-pill').textContent = rpt.report_id;

    const statePill = $('uc4-report-state-pill');
    statePill.textContent = rpt.report_state;
    statePill.className = rpt.report_state === 'EmptyDataset'
      ? 'px-2.5 py-1 rounded-lg font-bold bg-amber-500 text-white'
      : 'px-2.5 py-1 rounded-lg font-bold bg-[#10B981] text-white';

    // Empty Dataset banner
    const isEmpty = rpt.report_state === 'EmptyDataset';
    $('uc4-empty-banner').classList.toggle('hidden', !isEmpty);
    if (isEmpty && rpt.notice) {
      $('uc4-empty-notice').textContent = rpt.notice;
    }

    // 4 Executive KPI Cards
    $('uc4-kpi-sales').textContent = formatVND(rpt.net_sales_amount);
    $('uc4-kpi-sales-sub').textContent = `${rpt.total_delivered_orders} delivered • Gross: ${formatVND(rpt.gross_sales_amount)}`;

    $('uc4-kpi-accept').textContent = `${Number(rpt.acceptance_rate_pct || 0).toFixed(1)}%`;
    $('uc4-kpi-accept-sub').textContent = `${rpt.total_confirmed_orders} confirmed • ${rpt.total_rejected_orders} rejected`;

    $('uc4-kpi-util').textContent = `${Number(rpt.peak_utilization_pct || 0).toFixed(1)}%`;
    $('uc4-kpi-util-sub').textContent = `Peak active kitchen capacity across ${rpt.hub_breakdown.length} hub(s)`;

    $('uc4-kpi-delivery').textContent = `${Number(rpt.delivery_success_rate_pct || 0).toFixed(1)}%`;
    $('uc4-kpi-delivery-sub').textContent = `Avg fulfilment: ${Number(rpt.avg_fulfilment_minutes || 0).toFixed(1)} mins • ${rpt.total_failed_deliveries} failed`;

    // Charts
    renderUC4Charts(rpt);

    // Hub Breakdown Table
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

    // 1. Bar Chart — Net Sales by Hub
    const salesCtx = $('uc4-chart-sales').getContext('2d');
    const breakdown = Array.isArray(rpt.hub_breakdown) ? rpt.hub_breakdown : [];
    const hubLabels = breakdown.map((h) => h.hub_name.replace('SaigonBite ', ''));
    const hubSales = breakdown.map((h) => Number(h.net_sales_amount || 0));
    const barColors = ['#0F172A', '#E54826', '#10B981', '#2563EB', '#8B5CF6', '#D97706'];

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

    // 2. Doughnut Chart — Order Status Breakdown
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

  function exportUC4Report(format) {
    if (!state.uc4.currentReport || !state.uc4.currentReport.report_id) {
      showToast('Generate a report before exporting.', 'warning');
      return;
    }
    const reportId = state.uc4.currentReport.report_id;
    const url = `/api/uc4/reports/${encodeURIComponent(reportId)}/export?format=${encodeURIComponent(format)}`;
    const link = document.createElement('a');
    link.href = url;
    link.download = `${reportId}.${format.toLowerCase()}`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    const statePill = $('uc4-report-state-pill');
    if (statePill) statePill.textContent = 'Exported';
    showToast(`Exporting ${reportId} as ${format}...`, 'info');
    setTimeout(() => loadUC4AuditLogs(), 450);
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
      showToast(`Failed to load report audit logs: ${err.message}`, 'error');
    }
  }

  // ==========================================================================
  // SYSTEM HEALTH & DEMO RESET
  // ==========================================================================
  async function checkApiHealth() {
    const el = $('footer-health');
    try {
      const data = await apiFetch('/api/health');
      el.textContent = `API: ${data.status || 'ok'} • ${data.team || 'Team A1'} • ${data.author || '522H0032'}`;
      el.className = 'font-mono tabular-nums text-[11px] text-[#10B981] font-semibold';
    } catch {
      el.textContent = 'API: unreachable (start FastAPI server)';
      el.className = 'font-mono tabular-nums text-[11px] text-[#E11D48] font-semibold';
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
          state.uc1.activeQuote = null;
          state.uc1.hasReceipt = false;
          state.uc1.selectedHubId = 1;
          state.uc3.selectedHubId = 1;
          state.uc3.selectedOrderId = null;
          state.uc4.currentReport = null;
          $('uc1-receipt-card').classList.add('hidden');
          invalidateUC1Quote();
          resetUC2Form();

          await refreshHubsCache();
          renderUC1HubSelector();
          await loadUC1Menu(1);
          await loadUC1PendingPayments();
          await switchTab(state.activeTab);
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
    // Topbar tabs
    document.querySelectorAll('.nav-tab').forEach((btn) => {
      btn.addEventListener('click', () => switchTab(btn.dataset.tab));
    });

    // Language switcher
    $('lang-vi').addEventListener('click', () => {
      state.lang = 'vi';
      applyTranslations();
    });
    $('lang-en').addEventListener('click', () => {
      state.lang = 'en';
      applyTranslations();
    });

    // Reset Demo DB
    $('btn-reset-demo').addEventListener('click', promptResetDemoDB);

    // Modal wiring
    $('modal-close').addEventListener('click', closeModal);
    $('modal-cancel').addEventListener('click', closeModal);
    $('modal-confirm').addEventListener('click', () => {
      if (modalConfirmHandler) modalConfirmHandler();
    });
    $('app-modal').addEventListener('click', (ev) => {
      if (ev.target === $('app-modal')) closeModal();
    });

    // UC1 events
    $('btn-cust-local').addEventListener('click', () => setCustomerType('LOCAL'));
    $('btn-cust-tourist').addEventListener('click', () => setCustomerType('TOURIST'));
    $('uc1-hub-select').addEventListener('change', (ev) => selectUC1Hub(Number(ev.target.value)));

    document.querySelectorAll('[data-preset]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const p = HCMC_PRESETS[btn.dataset.preset];
        if (p) setDeliveryCoords(p.lat, p.lng, p.address, p.district, true);
      });
    });

    $('btn-clear-cart').addEventListener('click', () => {
      state.uc1.cart = {};
      invalidateUC1Quote();
      renderUC1Menu();
      renderUC1Cart();
    });
    $('btn-request-quote').addEventListener('click', requestUC1Quotation);
    $('btn-apply-voucher').addEventListener('click', applyUC1Voucher);
    document.querySelectorAll('.voucher-pill').forEach((pill) => {
      pill.addEventListener('click', () => {
        $('uc1-voucher-input').value = pill.dataset.code;
        if (state.uc1.activeQuote) applyUC1Voucher();
      });
    });

    $('btn-pay-cod').addEventListener('click', () => setPaymentMethod('COD'));
    $('btn-pay-online').addEventListener('click', () => setPaymentMethod('ONLINE'));
    $('btn-submit-order').addEventListener('click', submitUC1Order);

    $('btn-jump-uc3').addEventListener('click', async (ev) => {
      const hubId = Number(ev.currentTarget.dataset.hubId || 1);
      const orderId = Number(ev.currentTarget.dataset.orderId || 0);
      state.uc3.selectedHubId = hubId;
      state.uc3.selectedOrderId = orderId || null;
      await switchTab('uc3');
    });

    $('btn-new-order').addEventListener('click', () => {
      state.uc1.cart = {};
      invalidateUC1Quote();
      $('uc1-receipt-card').classList.add('hidden');
      $('uc1-voucher-input').value = '';
      renderUC1Menu();
      renderUC1Cart();
    });

    // PendingPayment drawer
    $('btn-toggle-pending-drawer').addEventListener('click', async () => {
      const drawer = $('uc1-pending-drawer');
      const willOpen = drawer.classList.contains('hidden');
      drawer.classList.toggle('hidden');
      if (willOpen) await loadUC1PendingPayments();
    });
    $('btn-close-pending-drawer').addEventListener('click', () => $('uc1-pending-drawer').classList.add('hidden'));
    $('btn-refresh-pending').addEventListener('click', loadUC1PendingPayments);

    // UC2 events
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

    // UC3 events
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

    // UC4 events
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
  }

  async function bootstrap() {
    if ($('uc4-end-date')) {
      $('uc4-end-date').value = todayISO();
    }
    setInterval(() => {
      document.querySelectorAll('[data-retry-countdown]').forEach((el) => {
        const cd = formatCountdown(el.dataset.retryCountdown);
        if (!cd) return;
        el.textContent = cd.label;
        if (cd.expired) {
          el.className = 'px-2 py-0.5 rounded-full text-[10px] font-mono font-bold tabular-nums bg-rose-100 text-[#E11D48]';
        }
      });
    }, 1000);

    setPersonaTheme('uc1');
    bindEvents();
    updateAllowedChannelsUI();
    applyTranslations();
    updateUC1Stepper();
    checkApiHealth();

    await refreshHubsCache();
    renderUC1HubSelector();
    initUC1Map();
    await loadUC1Menu(state.uc1.selectedHubId);
    await loadUC1PendingPayments();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', bootstrap);
  } else {
    bootstrap();
  }
})();
