const MODELS = [
  { id: '3D-104892', title: 'Bộ Sofa Phòng Khách Modern Luxury', cat: 'Furniture', engine: 'Corona 10', format: '3dsMax 2022 + FBX + OBJ', size: '64.8 MB', polys: '142,800', dim: '240 × 95 × 78 cm', price: 49000, isPro: true, img: 'assets/cache/m01_modern_lux.jpg' },
  { id: '3D-104893', title: 'Phòng Khách Vinhomes Hà Nội', cat: '3D Scenes', engine: 'V-Ray 6', format: '3dsMax 2021 + FBX', size: '112.4 MB', polys: '320,500', dim: '540 × 420 × 280 cm', price: 0, isPro: false, img: 'assets/cache/m02_vinhomes.jpg' },
  { id: '3D-104894', title: 'Giường Ngủ Master Ramada', cat: 'Furniture', engine: 'Corona 10', format: '3dsMax 2020 + OBJ', size: '52.1 MB', polys: '98,400', dim: '220 × 200 × 115 cm', price: 39000, isPro: true, img: 'assets/cache/m03_ramada.jpg' },
  { id: '3D-104895', title: 'Bàn Ăn Đá Marble Bãi Cháy', cat: 'Furniture', engine: 'Corona 10', format: '3dsMax 2022 + FBX', size: '48.6 MB', polys: '84,200', dim: '200 × 100 × 75 cm', price: 59000, isPro: true, img: 'assets/cache/m04_baichay.jpg' },
  { id: '3D-104896', title: 'Tủ Bếp Green Diamond Hiện Đại', cat: 'Kitchen & Bath', engine: 'V-Ray 6', format: '3dsMax + SKP', size: '74.2 MB', polys: '165,000', dim: '360 × 65 × 240 cm', price: 0, isPro: false, img: 'assets/cache/m05_greendiamond.jpg' },
  { id: '3D-104897', title: 'Ghế Lounge Dragon Castle', cat: 'Furniture', engine: 'Corona 10', format: '3dsMax 2021 + FBX', size: '31.5 MB', polys: '62,100', dim: '85 × 88 × 76 cm', price: 49000, isPro: true, img: 'assets/cache/m06_dragon.jpg' },
  { id: '3D-104898', title: 'Sofa Indochine Đương Đại Mây Tre', cat: 'Furniture', engine: 'Corona 10', format: '3dsMax 2022 + OBJ', size: '58.9 MB', polys: '118,900', dim: '210 × 85 × 80 cm', price: 49000, isPro: true, img: 'assets/cache/m07_indochine.jpg' },
  { id: '3D-104899', title: 'Đèn Chùm Pha Lê Nhà Phố 08', cat: 'Lighting', engine: 'V-Ray 6', format: '3dsMax 2020 + FBX', size: '41.0 MB', polys: '95,300', dim: '120 × 120 × 90 cm', price: 69000, isPro: true, img: 'assets/cache/m08_nhapho.jpg' },
  { id: '3D-104900', title: 'Tủ Rượu & Kệ Trang Trí Hùng Thắng', cat: 'Decoration', engine: 'Corona 10', format: '3dsMax 2021 + SKP', size: '45.2 MB', polys: '76,400', dim: '180 × 45 × 220 cm', price: 0, isPro: false, img: 'assets/cache/m09_hungthang.jpg' },
  { id: '3D-104901', title: 'Penthouse Indochine Icon 40 Scene', cat: '3D Scenes', engine: 'Corona 10', format: '3dsMax 2023 + Full Maps', size: '245.0 MB', polys: '840,000', dim: 'Full Scene', price: 199000, isPro: true, img: 'assets/cache/m10_penthouse.jpg' },
  { id: '3D-104902', title: 'Shophouse Vinhome Hiện Đại', cat: '3D Scenes', engine: 'V-Ray 6', format: '3dsMax 2022 + FBX', size: '186.4 MB', polys: '510,000', dim: 'Full Scene', price: 79000, isPro: true, img: 'assets/cache/m11_shophouse1.jpg' },
  { id: '3D-104903', title: 'Showroom & Cafe Minimalist', cat: 'Decoration', engine: 'Corona 10', format: '3dsMax + OBJ', size: '68.7 MB', polys: '134,000', dim: '420 × 320 × 300 cm', price: 0, isPro: false, img: 'assets/cache/m12_shophouse2.jpg' },
];

const CATEGORIES = [
  { name: 'Furniture', count: '42,180' },
  { name: 'Lighting', count: '18,450' },
  { name: 'Decoration', count: '24,900' },
  { name: 'Kitchen & Bath', count: '16,320' },
  { name: 'Plants', count: '11,240' },
  { name: 'Architecture', count: '12,640' },
  { name: '3D Scenes', count: '3,210' },
  { name: 'Textures 4K', count: '8,430' },
];

const state = {
  route: 'home',
  selectedModel: MODELS[0],
  catFilter: 'ALL',
  typeFilter: 'ALL',
  engineFilter: 'ALL',
  searchQuery: '',
  cart: [MODELS[0], MODELS[7]],
  couponApplied: true,
  billingYearly: false,
  dailyQuotaUsed: 12,
  dailyQuotaMax: 50,
  downloads: [MODELS[0], MODELS[1], MODELS[2], MODELS[5], MODELS[6], MODELS[7], MODELS[8], MODELS[9]],
  csvFixed: false,
};

function fmtVND(n) {
  if (n === 0) return '0đ';
  return n.toLocaleString('vi-VN') + 'đ';
}

function showToast(msg) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.classList.add('show');
  setTimeout(() => el.classList.remove('show'), 2800);
}

function go(route, modelId = null) {
  state.route = route;
  if (modelId) {
    const found = MODELS.find(m => m.id === modelId);
    if (found) state.selectedModel = found;
  }
  window.scrollTo({ top: 0, behavior: 'smooth' });
  render();
}

function addToCart(modelId) {
  const m = MODELS.find(x => x.id === modelId);
  if (!m) return;
  if (!state.cart.some(x => x.id === m.id)) {
    state.cart.push(m);
    showToast(`Đã thêm "${m.title}" vào giỏ hàng`);
  } else {
    showToast(`"${m.title}" đã có trong giỏ hàng`);
  }
  renderHeader();
}

function buyNow(modelId) {
  addToCart(modelId);
  go('cart');
}

function downloadWithMembership(modelId) {
  const m = MODELS.find(x => x.id === modelId);
  if (!m) return;
  if (m.isPro && state.dailyQuotaUsed >= state.dailyQuotaMax) {
    showToast('Bạn đã dùng hết hạn mức PRO hôm nay! Hãy nâng cấp gói.');
    return;
  }
  if (m.isPro) state.dailyQuotaUsed += 1;
  if (!state.downloads.some(x => x.id === m.id)) state.downloads.unshift(m);
  showToast(`Đang tạo Signed URL 15 phút cho "${m.title}" (${state.dailyQuotaUsed}/${state.dailyQuotaMax} lượt hôm nay)`);
  if (state.route === 'detail' || state.route === 'account') render();
}

function renderHeader() {
  const navs = [
    { id: 'home', label: 'TRANG CHỦ' },
    { id: 'catalog', label: '3D MODELS' },
    { id: 'membership', label: 'GÓI THÀNH VIÊN' },
    { id: 'account', label: 'TÀI KHOẢN' },
    { id: 'admin', label: 'ADMIN CSV' },
  ];
  document.getElementById('headerNav').innerHTML = navs.map(n =>
    `<button class="nav-link ${state.route === n.id ? 'active' : ''}" onclick="go('${n.id}')">${n.label}</button>`
  ).join('');
  document.getElementById('cartBtn').textContent = `GIỎ HÀNG (${state.cart.length})`;
}

function modelCardHTML(m) {
  return `
    <div class="model-card" onclick="go('detail', '${m.id}')">
      <div class="model-thumb">
        <img src="${m.img}" alt="${m.title}" loading="lazy" />
        <span class="badge-tag ${m.isPro ? 'badge-pro' : 'badge-free'}">${m.isPro ? 'PRO' : 'FREE'}</span>
      </div>
      <div class="model-body">
        <h4 class="model-title">${m.title}</h4>
        <div class="model-meta">
          <span>${m.engine} · 3dsMax</span>
          <span class="model-price ${m.isPro ? '' : 'free'}">${fmtVND(m.price)}</span>
        </div>
      </div>
    </div>
  `;
}

function renderHome() {
  return `
    <div class="container">
      <section class="hero">
        <img src="assets/cache/hero_living.jpg" alt="Lalita Hero" />
        <div class="hero-scrim">
          <div class="hero-ghost">3D</div>
          <div class="hero-kicker">THƯ VIỆN KIẾN TRÚC &amp; NỘI THẤT</div>
          <h1 class="hero-title">150.000+ MODEL 3D</h1>
          <p class="hero-desc">Tối ưu cho 3ds Max, SketchUp, Corona &amp; V-Ray. Tìm kiếm tức thì dưới 0,2 giây bằng Meilisearch.</p>
          <div class="search-box">
            <input id="heroSearchInput" type="text" placeholder="Tìm nhanh: sofa bọc vải, đèn chùm, Indochine, Corona 10..." oninput="handleHeroSearch(this.value)" />
            <button onclick="state.searchQuery=document.getElementById('heroSearchInput').value; go('catalog')">TÌM KIẾM</button>
            <div id="heroDropdown" class="search-dropdown" style="display:none;"></div>
          </div>
          <button class="details-link" onclick="go('catalog')"><span class="line"></span><span class="dot"></span><span>KHÁM PHÁ BỘ SƯU TẬP</span></button>
        </div>
      </section>

      <section class="cat-strip">
        ${CATEGORIES.map(c => `
          <div class="cat-cell" onclick="state.catFilter='${c.name}'; go('catalog')">
            <div class="cat-name">${c.name}</div>
            <div class="cat-count">${c.count} models</div>
          </div>
        `).join('')}
      </section>

      <section class="section-pad">
        <div class="ghost-title">FEATURED</div>
        <h2 class="section-h">MODEL ĐỀ XUẤT</h2>
        <div class="stagger-grid">
          <div class="stagger-card" onclick="go('detail', '3D-104892')">
            <img src="assets/cache/m01_modern_lux.jpg" alt="Sofa Modern Luxury" />
            <div class="works-info">
              <div class="works-line"></div>
              <div style="font-size:16px;font-weight:600;margin-bottom:6px;">Sofa Modern Luxury</div>
              <div style="font-size:12px;color:#C69123;font-weight:700;margin-bottom:14px;">PRO · 49.000đ · CORONA 10</div>
              <span class="details-link"><span class="line"></span><span class="dot"></span><span>XEM CHI TIẾT</span></span>
            </div>
          </div>
          <div class="stagger-card elevated" onclick="go('detail', '3D-104901')">
            <img src="assets/cache/m10_penthouse.jpg" alt="Penthouse Icon 40" />
            <div class="works-info">
              <div class="works-line"></div>
              <div style="font-size:16px;font-weight:600;margin-bottom:6px;">Penthouse Icon 40 Scene</div>
              <div style="font-size:12px;color:#A6A182;font-weight:700;margin-bottom:14px;">PRO SCENE · 199.000đ · CORONA 10</div>
              <span class="details-link"><span class="line"></span><span class="dot"></span><span>XEM CHI TIẾT</span></span>
            </div>
          </div>
        </div>
      </section>

      <section class="section-pad" style="padding-top:16px;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;">
          <h2 class="section-h" style="margin:0;">MỚI CẬP NHẬT TRONG KHO</h2>
          <button class="details-link" onclick="go('catalog')"><span class="line"></span><span class="dot"></span><span>XEM TOÀN BỘ 150.000 MODEL</span></button>
        </div>
        <div class="model-grid cols-4">
          ${MODELS.slice(0, 8).map(modelCardHTML).join('')}
        </div>
      </section>

      <section style="background:#000000;color:#FFFFFF;padding:36px 40px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;margin-bottom:48px;">
        <div>
          <div style="font-size:20px;font-weight:700;margin-bottom:6px;">Nâng cấp Gói Thành Viên — Tải tới 50–100 model PRO mỗi ngày</div>
          <div style="font-size:13px;color:#A6A182;">Chỉ từ 350.000đ/tháng · Reset hạn mức 00:00 mỗi ngày · Kích hoạt tự động SePay QR</div>
        </div>
        <button class="btn-olive" onclick="go('membership')">XEM BẢNG GIÁ VIP →</button>
      </section>
    </div>
  `;
}

function handleHeroSearch(val) {
  const dd = document.getElementById('heroDropdown');
  const q = val.trim().toLowerCase();
  if (!q) { dd.style.display = 'none'; return; }
  const hits = MODELS.filter(m => m.title.toLowerCase().includes(q) || m.engine.toLowerCase().includes(q) || m.cat.toLowerCase().includes(q)).slice(0, 4);
  if (!hits.length) {
    dd.innerHTML = `<div style="padding:14px;font-size:12.5px;color:#666;">Không thấy model khớp "${val}"</div>`;
  } else {
    dd.innerHTML = `<div style="padding:8px 14px;font-size:10.5px;color:#A6A182;font-weight:700;border-bottom:1px solid #E5E5E0;">MEILISEARCH · ${hits.length} GỢI Ý TRONG 118ms</div>` +
      hits.map(h => `
        <div class="search-item" onclick="go('detail','${h.id}')">
          <img src="${h.img}" alt="${h.title}" />
          <div style="flex:1;">
            <div style="font-size:13px;font-weight:600;color:#1B1B1B;">${h.title}</div>
            <div style="font-size:11px;color:#888;">${h.cat} · ${h.engine}</div>
          </div>
          <div style="font-size:11px;font-weight:700;color:${h.isPro ? '#C69123' : '#A6A182'};">${h.isPro ? fmtVND(h.price) : 'FREE'}</div>
        </div>
      `).join('');
  }
  dd.style.display = 'block';
}

function renderCatalog() {
  const q = state.searchQuery.trim().toLowerCase();
  const filtered = MODELS.filter(m => {
    if (state.catFilter !== 'ALL' && m.cat !== state.catFilter) return false;
    if (state.typeFilter === 'PRO' && !m.isPro) return false;
    if (state.typeFilter === 'FREE' && m.isPro) return false;
    if (state.engineFilter !== 'ALL' && m.engine !== state.engineFilter) return false;
    if (q && !m.title.toLowerCase().includes(q) && !m.cat.toLowerCase().includes(q)) return false;
    return true;
  });

  return `
    <div class="page-banner">
      <img src="assets/cache/m10_penthouse.jpg" alt="Catalog Banner" />
      <div class="page-banner-inner">
        <h1>THƯ VIỆN 3D MODELS</h1>
        <div class="breadcrumb">Trang chủ &gt; <span>3D Models (150.000+)</span></div>
      </div>
    </div>
    <div class="container">
      <div class="catalog-layout">
        <aside class="sidebar-box">
          <h3 class="sidebar-title">DANH MỤC</h3>
          <div class="olive-bar"></div>
          <div class="facet-item ${state.catFilter === 'ALL' ? 'active' : ''}" onclick="state.catFilter='ALL';render()"><span>Tất cả danh mục</span><span>150,000</span></div>
          ${['Furniture', 'Lighting', 'Decoration', 'Kitchen & Bath', '3D Scenes'].map(c => `
            <div class="facet-item ${state.catFilter === c ? 'active' : ''}" onclick="state.catFilter='${c}';render()"><span>${c}</span><span>→</span></div>
          `).join('')}

          <h3 class="sidebar-title" style="margin-top:28px;">RENDER ENGINE</h3>
          <div class="olive-bar"></div>
          <div class="facet-item ${state.engineFilter === 'ALL' ? 'active' : ''}" onclick="state.engineFilter='ALL';render()"><span>Tất cả Engine</span></div>
          <div class="facet-item ${state.engineFilter === 'Corona 10' ? 'active' : ''}" onclick="state.engineFilter='Corona 10';render()"><span>Corona 10</span></div>
          <div class="facet-item ${state.engineFilter === 'V-Ray 6' ? 'active' : ''}" onclick="state.engineFilter='V-Ray 6';render()"><span>V-Ray 6</span></div>
        </aside>

        <div>
          <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:20px;flex-wrap:wrap;">
            <div style="display:flex;gap:8px;align-items:center;">
              <button class="${state.typeFilter==='ALL'?'btn-dark':'btn-outline'}" style="padding:8px 14px;" onclick="state.typeFilter='ALL';render()">TẤT CẢ</button>
              <button class="${state.typeFilter==='PRO'?'btn-gold':'btn-outline'}" style="padding:8px 14px;" onclick="state.typeFilter='PRO';render()">PRO</button>
              <button class="${state.typeFilter==='FREE'?'btn-olive':'btn-outline'}" style="padding:8px 14px;" onclick="state.typeFilter='FREE';render()">FREE</button>
              <span style="font-size:12px;color:#666;margin-left:8px;">Meilisearch · ${filtered.length} mẫu hiển thị / 150.000 model (118ms)</span>
            </div>
            <input type="text" value="${state.searchQuery}" placeholder="Lọc nhanh tên model..." oninput="state.searchQuery=this.value;render()" style="border:1px solid #D4D4CE;padding:8px 14px;font-size:12.5px;min-width:240px;" />
          </div>

          <div class="model-grid">
            ${filtered.map(modelCardHTML).join('')}
          </div>

          <div style="margin-top:28px;border:1px solid #A6A182;background:#FFFFFF;padding:14px;text-align:center;font-size:12px;font-weight:700;color:#A6A182;letter-spacing:1px;cursor:pointer;" onclick="showToast('Đang tải thêm 30 model từ kho 150.000 model...')">
            CUỘN XUỐNG ĐỂ TẢI THÊM TỰ ĐỘNG (150.000+ MODEL) ↓
          </div>
        </div>
      </div>
    </div>
  `;
}

function renderDetail() {
  const m = state.selectedModel;
  const sim = MODELS.filter(x => x.id !== m.id).slice(0, 4);
  return `
    <div class="page-banner">
      <img src="assets/cache/hero_living.jpg" alt="Detail Banner" />
      <div class="page-banner-inner">
        <h1>${m.title}</h1>
        <div class="breadcrumb">Trang chủ &gt; 3D Models &gt; <span>${m.cat}</span></div>
      </div>
    </div>
    <div class="container">
      <div class="detail-split">
        <div>
          <img id="detailMainImg" class="detail-main-img" src="${m.img}" alt="${m.title}" />
          <div class="thumb-row">
            ${[m.img, 'assets/cache/m02_vinhomes.jpg', 'assets/cache/m03_ramada.jpg', 'assets/cache/m04_baichay.jpg'].map((im, i) => `
              <img src="${im}" class="${i===0?'active':''}" onclick="document.getElementById('detailMainImg').src='${im}';document.querySelectorAll('.thumb-row img').forEach(x=>x.classList.remove('active'));this.classList.add('active')" />
            `).join('')}
          </div>

          <div class="spec-banner-top">
            <h3>Thông số kỹ thuật Model 3D</h3>
            <div style="font-size:11.5px;color:#CCCCCC;">Chuẩn tỷ lệ thực · Đầy đủ vật liệu PBR &amp; Texture 4K</div>
          </div>
          <div class="spec-banner-body">
            <div class="spec-col"><div style="font-weight:700;font-size:13px;">Định dạng</div><div style="font-size:12px;margin-top:4px;">${m.format}</div></div>
            <div class="spec-col"><div style="font-weight:700;font-size:13px;">Render Engine</div><div style="font-size:12px;margin-top:4px;">${m.engine}</div></div>
            <div class="spec-col"><div style="font-weight:700;font-size:13px;">Dung lượng &amp; Poly</div><div style="font-size:12px;margin-top:4px;">${m.size} · ${m.polys}</div></div>
          </div>

          <div style="background:#FFFFFF;border:1px solid #E5E5E0;padding:28px;margin-top:24px;">
            <h3 class="sidebar-title">CHI TIẾT DỰ ÁN &amp; MÔ TẢ MODEL</h3>
            <div class="olive-bar"></div>
            <p style="font-size:13.5px;color:#555;margin:0 0 10px;">• Trích xuất từ công trình thực tế, dựng chuẩn kích thước thật (${m.dim}), đơn vị mm, sạch lưới không lỗi mesh.</p>
            <p style="font-size:13.5px;color:#555;margin:0 0 10px;">• Bao gồm đầy đủ texture 4K, UVW Map và vật liệu chuẩn ${m.engine}.</p>
            <p style="font-size:13.5px;color:#C69123;font-weight:700;margin:14px 0 0;">Đánh giá: 4.9 ★ (24 kiến trúc sư đã sử dụng)</p>
          </div>
        </div>

        <aside class="sidebar-box">
          <div style="font-size:11px;font-weight:700;letter-spacing:1.5px;color:var(--olive);margin-bottom:8px;">ID #${m.id} · ${m.isPro ? 'PRO MODEL' : 'FREE MODEL'}</div>
          <div style="font-size:30px;font-weight:700;margin-bottom:20px;">${m.isPro ? fmtVND(m.price) : 'Miễn phí (0đ)'}</div>

          ${m.isPro ? `
            <button class="btn-dark" style="width:100%;padding:14px;margin-bottom:10px;" onclick="buyNow('${m.id}')">MUA NGAY · MỞ KHÓA TẢI</button>
            <button class="btn-outline" style="width:100%;padding:13px;margin-bottom:10px;" onclick="addToCart('${m.id}')">THÊM VÀO GIỎ HÀNG</button>
          ` : ''}
          <button class="btn-olive" style="width:100%;padding:14px;" onclick="downloadWithMembership('${m.id}')">
            ${m.isPro ? `TẢI VỚI GÓI THÀNH VIÊN (${state.dailyQuotaMax - state.dailyQuotaUsed}/${state.dailyQuotaMax} LƯỢT)` : 'TẢI MIỄN PHÍ NGAY'}
          </button>

          <h3 class="sidebar-title" style="margin-top:32px;">MODEL TƯƠNG TỰ</h3>
          <div class="olive-bar"></div>
          ${sim.map(s => `
            <div class="facet-item" onclick="go('detail','${s.id}')">
              <span>${s.title}</span>
              <span style="color:${s.isPro ? '#C69123' : '#A6A182'};font-weight:700;">${fmtVND(s.price)}</span>
            </div>
          `).join('')}
        </aside>
      </div>

      <section style="padding:20px 0 60px;">
        <h3 class="sidebar-title" style="font-size:20px;">CÁC SẢN PHẨM TƯƠNG TỰ</h3>
        <div class="olive-bar"></div>
        <div class="model-grid cols-4">${sim.map(modelCardHTML).join('')}</div>
      </section>
    </div>
  `;
}

function renderAccount() {
  return `
    <div class="container" style="padding-top:36px;padding-bottom:60px;">
      <h1 style="font-size:28px;font-weight:700;margin:0 0 24px;">TÀI KHOẢN &amp; LỊCH SỬ TẢI XUỐNG</h1>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);margin-bottom:32px;border:1px solid #D4D4CE;">
        <div style="background:#FFF;padding:24px;border-right:1px solid #D4D4CE;">
          <div style="font-size:11px;font-weight:600;color:#888;">HẠN MỨC PRO HÔM NAY</div>
          <div style="font-size:28px;font-weight:700;margin-top:8px;">${state.dailyQuotaUsed} / ${state.dailyQuotaMax} <span style="font-size:12px;color:#A6A182;">RESET 00:00</span></div>
        </div>
        <div style="background:#FFF;padding:24px;border-right:1px solid #D4D4CE;">
          <div style="font-size:11px;font-weight:600;color:#888;">MODEL ĐÃ SỞ HỮU</div>
          <div style="font-size:28px;font-weight:700;margin-top:8px;">${state.downloads.length + 120}</div>
        </div>
        <div style="background:#000;color:#FFF;padding:24px;display:flex;justify-content:space-between;align-items:center;">
          <div>
            <div style="font-size:11px;font-weight:600;color:#A6A182;">GÓI THÀNH VIÊN</div>
            <div style="font-size:22px;font-weight:700;margin-top:6px;">UNLIMITED</div>
          </div>
          <button class="btn-olive" onclick="go('membership')">GIA HẠN</button>
        </div>
      </div>

      <div class="model-grid cols-4">
        ${state.downloads.map(d => `
          <div class="model-card" onclick="showToast('Đang tải lại ${d.title} qua Signed URL (15 phút)...')">
            <div class="model-thumb"><img src="${d.img}" alt="${d.title}" /></div>
            <div class="model-body">
              <h4 class="model-title">${d.title}</h4>
              <span class="details-link"><span class="line"></span><span class="dot"></span><span>TẢI LẠI .ZIP (SIGNED 15M)</span></span>
            </div>
          </div>
        `).join('')}
      </div>
    </div>
  `;
}

function renderCart() {
  const subtotal = state.cart.reduce((a, b) => a + b.price, 0);
  const discount = state.couponApplied ? Math.round(subtotal * 0.2) : 0;
  const total = subtotal - discount;

  return `
    <div class="container" style="padding-top:36px;padding-bottom:60px;">
      <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #D4D4CE;padding-bottom:16px;margin-bottom:28px;flex-wrap:wrap;gap:12px;">
        <h1 style="font-size:26px;font-weight:700;margin:0;">GIỎ HÀNG &amp; THANH TOÁN</h1>
        <div style="font-size:12px;color:#888;">01. Giỏ hàng › <strong style="color:#1B1B1B;">02. Thanh toán SePay / PayPal</strong> › 03. Tải file ngay</div>
      </div>

      <div style="display:grid;grid-template-columns:1.2fr 1fr;gap:32px;">
        <div>
          ${state.cart.length === 0 ? `<div style="background:#FFF;border:1px solid #E5E5E0;padding:40px;text-align:center;">Giỏ hàng đang trống. <button class="btn-olive" style="margin-left:12px;" onclick="go('catalog')">Chọn Model</button></div>` :
            state.cart.map((item, idx) => `
              <div style="background:#FFF;border:1px solid #E5E5E0;padding:16px;display:flex;gap:16px;align-items:center;margin-bottom:12px;">
                <img src="${item.img}" style="width:84px;height:84px;object-fit:cover;" />
                <div style="flex:1;">
                  <div style="font-size:15px;font-weight:600;">${item.title}</div>
                  <div style="font-size:11.5px;color:#888;margin-top:4px;">ID #${item.id} · ${item.engine} · ${item.size}</div>
                  <div style="font-size:11px;color:#A6A182;margin-top:4px;">✓ Mở khóa tải vĩnh viễn ngay</div>
                </div>
                <div style="text-align:right;">
                  <div style="font-weight:700;">${fmtVND(item.price)}</div>
                  <button onclick="state.cart.splice(${idx},1);render()" style="background:none;border:none;color:#888;font-size:11px;cursor:pointer;margin-top:8px;">Xóa</button>
                </div>
              </div>
            `).join('')
          }

          <div style="background:#FFF;border:1px solid #D4D4CE;padding:24px;margin-top:20px;">
            <div style="display:flex;justify-content:space-between;margin-bottom:10px;font-size:13.5px;"><span>Tạm tính</span><span>${fmtVND(subtotal)}</span></div>
            <div style="display:flex;justify-content:space-between;margin-bottom:14px;font-size:13.5px;color:#A6A182;"><span>Mã giảm giá (SALE20 · -20%)</span><span>-${fmtVND(discount)}</span></div>
            <div style="border-top:1px solid #E5E5E0;padding-top:14px;display:flex;justify-content:space-between;align-items:center;">
              <strong style="font-size:17px;">Tổng thanh toán</strong>
              <strong style="font-size:24px;color:#C69123;">${fmtVND(total)}</strong>
            </div>
          </div>
        </div>

        <div style="background:#FFF;border:1px solid #D4D4CE;">
          <div style="background:#000;color:#A6A182;padding:16px 24px;font-size:12px;font-weight:700;letter-spacing:1.5px;">CHUYỂN KHOẢN VIETQR · SEPAY TỰ ĐỘNG</div>
          <div style="padding:24px;">
            <div style="display:flex;gap:24px;align-items:center;flex-wrap:wrap;">
              <img src="https://api.qrserver.com/v1/create-qr-code/?size=170x170&data=SALE3D-89421-${total}" alt="VietQR" style="width:170px;height:170px;border:1px solid #E5E5E0;padding:8px;background:#FFF;" />
              <div style="font-size:13px;line-height:1.9;">
                <div><span style="color:#888;">Ngân hàng:</span> <strong>MB Bank</strong></div>
                <div><span style="color:#888;">Số TK:</span> <strong>0775537889</strong></div>
                <div><span style="color:#888;">Số tiền:</span> <strong style="color:#C69123;">${fmtVND(total)}</strong></div>
                <div><span style="color:#888;">Nội dung:</span> <strong>SALE3D 89421</strong></div>
              </div>
            </div>
            <button class="btn-dark" style="width:100%;margin-top:20px;padding:13px;" onclick="state.cart.forEach(x=>{if(!state.downloads.some(d=>d.id===x.id))state.downloads.unshift(x)});state.cart=[];showToast('SePay đã xác nhận chuyển khoản! Đã mở khóa tải file.');go('account')">
              XÁC NHẬN ĐÃ CHUYỂN KHOẢN (DEMO MỞ KHÓA)
            </button>
            <div style="margin-top:16px;padding:16px;background:#F8F8F8;border:1px solid #E5E5E0;display:flex;justify-content:space-between;align-items:center;">
              <div><div style="font-weight:700;font-size:13.5px;">PayPal Quốc Tế</div><div style="font-size:11.5px;color:#666;">Thanh toán USD tự động</div></div>
              <button onclick="showToast('Đang chuyển hướng cổng PayPal Sandbox...')" style="background:#0070BA;color:#FFF;border:none;padding:9px 18px;font-weight:700;font-size:12px;cursor:pointer;">PayPal</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  `;
}

function renderMembership() {
  const mult = state.billingYearly ? 10 : 1;
  const unit = state.billingYearly ? '/ năm' : '/ tháng';
  const plans = [
    { name: 'Premium', sub: 'Cá nhân làm diễn họa nội thất', price: 350000 * mult, quota: '18 LƯỢT PRO / NGÀY', img: 'assets/cache/m03_ramada.jpg', features: ['Không giới hạn model FREE', 'Đầy đủ 3dsMax, FBX, OBJ & Texture 4K', 'Reset hạn mức mỗi ngày lúc 00:00 VN'], featured: false },
    { name: 'Unlimited', sub: 'Tối ưu cho studio & freelancer', price: 450000 * mult, quota: '50 LƯỢT PRO / NGÀY', img: 'assets/cache/hero_living.jpg', features: ['Bao gồm toàn bộ 3D Scenes & HDRI', 'Link tải tốc độ cao Cloudflare / VPS', 'Email nhắc gia hạn trước 3 ngày'], featured: true },
    { name: 'Enterprise', sub: 'Công ty thiết kế & thi công', price: 4500000, quota: '100 LƯỢT PRO / NGÀY', img: 'assets/cache/m10_penthouse.jpg', features: ['Tiết kiệm 2 tháng so với gói tháng', 'Toàn bộ kho 150.000+ model & scene', 'Xuất hóa đơn & hỗ trợ riêng Zalo'], featured: false, forceYear: true },
  ];

  return `
    <div class="page-banner">
      <img src="assets/cache/m07_indochine.jpg" alt="Membership" />
      <div class="page-banner-inner">
        <h1>GÓI THÀNH VIÊN PRO</h1>
        <div class="breadcrumb">Trang chủ &gt; <span>Gói Thành Viên</span></div>
      </div>
    </div>
    <div class="container" style="padding:36px 64px 64px;">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:28px;flex-wrap:wrap;gap:12px;">
        <h2 style="margin:0;font-size:18px;letter-spacing:1px;">CHỌN GÓI PHÙ HỢP VỚI STUDIO</h2>
        <div style="display:flex;border:1px solid #D4D4CE;background:#FFF;">
          <button onclick="state.billingYearly=false;render()" style="padding:9px 18px;border:none;cursor:pointer;font-weight:600;font-size:12px;background:${!state.billingYearly?'#1B1B1B':'#FFF'};color:${!state.billingYearly?'#FFF':'#555'};">Theo tháng</button>
          <button onclick="state.billingYearly=true;render()" style="padding:9px 18px;border:none;cursor:pointer;font-weight:600;font-size:12px;background:${state.billingYearly?'#1B1B1B':'#FFF'};color:${state.billingYearly?'#FFF':'#555'};">Theo năm (-15%)</button>
        </div>
      </div>

      <div class="model-grid">
        ${plans.map(p => `
          <div style="background:#FFF;border:${p.featured?'2px solid #1B1B1B':'1px solid #D4D4CE'};display:flex;flex-direction:column;">
            <div style="position:relative;height:140px;overflow:hidden;">
              <img src="${p.img}" style="width:100%;height:100%;object-fit:cover;" />
              <div style="position:absolute;inset:0;background:rgba(0,0,0,0.52);padding:24px;display:flex;flex-direction:column;justify-content:flex-end;">
                ${p.featured?'<span style="position:absolute;top:14px;right:14px;background:#A6A182;color:#FFF;padding:4px 10px;font-size:10px;font-weight:700;">PHỔ BIẾN NHẤT</span>':''}
                <div style="color:#FFF;font-size:22px;font-weight:700;">${p.name}</div>
                <div style="color:#E5E5E5;font-size:12px;">${p.sub}</div>
              </div>
            </div>
            <div style="padding:28px;flex:1;display:flex;flex-direction:column;">
              <div style="font-size:30px;font-weight:700;">${fmtVND(p.price)} <span style="font-size:13px;font-weight:400;color:#888;">${p.forceYear?'/ năm':unit}</span></div>
              <div style="display:inline-block;background:${p.featured?'#1B1B1B':'#F2F2EF'};color:${p.featured?'#A6A182':'#1B1B1B'};padding:5px 12px;font-size:11px;font-weight:700;margin:14px 0 20px;align-self:flex-start;">${p.quota}</div>
              ${p.features.map(f => `<div style="padding:10px 0;border-top:1px solid #E5E5E0;font-size:13px;color:#555;">✓ ${f}</div>`).join('')}
              <button class="${p.featured?'btn-olive':'btn-dark'}" style="width:100%;margin-top:auto;padding:13px;" onclick="showToast('Đã chọn gói ${p.name}! Chuyển sang thanh toán SePay.');go('cart')">ĐĂNG KÝ ${p.name.toUpperCase()}</button>
            </div>
          </div>
        `).join('')}
      </div>
    </div>
  `;
}

function renderAdmin() {
  const bars = [42, 68, 54, 88, 72, 95, 64, 108, 82, 118, 92, 140];
  return `
    <div class="admin-shell">
      <aside class="admin-rail">
        <div>
          <div style="padding:0 24px 20px;border-bottom:1px solid #2E2E2E;">
            <div style="font-size:16px;font-weight:700;letter-spacing:1.5px;">SALE3D</div>
            <div style="font-size:9px;color:#A6A182;letter-spacing:1px;">ADMIN CONSOLE</div>
          </div>
          <div style="margin-top:16px;">
            <div class="admin-nav-item active">Tổng quan &amp; Doanh thu</div>
            <div class="admin-nav-item" onclick="go('catalog')">Kho 150.000 Model</div>
            <div class="admin-nav-item">Nhập hàng loạt CSV</div>
            <div class="admin-nav-item">Đơn hàng SePay / PayPal</div>
            <div class="admin-nav-item" onclick="go('membership')">Quản lý Gói thành viên</div>
          </div>
        </div>
        <div style="padding:20px 24px;border-top:1px solid #2E2E2E;">
          <div style="font-size:12px;font-weight:600;">Quản trị viên</div>
          <div style="font-size:10.5px;color:#A6A182;margin-top:4px;font-weight:600;">DESIGN BY MAYYTECH</div>
        </div>
      </aside>

      <div style="padding:28px 36px;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;">
          <h1 style="font-size:20px;font-weight:700;margin:0;">Tổng quan Doanh thu &amp; Nhập kho 150.000 Model</h1>
          <button class="btn-dark" onclick="showToast('Mở trình tải lên CSV & thư mục ảnh Direct Upload...')">+ Nhập CSV mới</button>
        </div>

        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:24px;">
          <div style="background:#FFF;border:1px solid #E5E5E0;border-top:3px solid #A6A182;padding:18px;">
            <div style="font-size:11px;color:#888;font-weight:600;">DOANH THU THÁNG 12</div>
            <div style="font-size:22px;font-weight:700;margin:8px 0;">84.500.000đ</div>
            <div style="font-size:11px;color:#A6A182;font-weight:600;">+18.4% so với tháng 11</div>
          </div>
          <div style="background:#FFF;border:1px solid #E5E5E0;border-top:3px solid #1B1B1B;padding:18px;">
            <div style="font-size:11px;color:#888;font-weight:600;">ĐƠN HÀNG HÔM NAY</div>
            <div style="font-size:22px;font-weight:700;margin:8px 0;">142 đơn</div>
            <div style="font-size:11px;color:#555;">SePay (118) · PayPal (24)</div>
          </div>
          <div style="background:#FFF;border:1px solid #E5E5E0;border-top:3px solid #C69123;padding:18px;">
            <div style="font-size:11px;color:#888;font-weight:600;">LƯỢT TẢI TRONG NGÀY</div>
            <div style="font-size:22px;font-weight:700;margin:8px 0;">4,890 lượt</div>
            <div style="font-size:11px;color:#555;">FREE (3,120) · PRO (1,770)</div>
          </div>
          <div style="background:#FFF;border:1px solid #E5E5E0;border-top:3px solid #1B1B1B;padding:18px;">
            <div style="font-size:11px;color:#888;font-weight:600;">TỔNG KHO LƯU TRỮ</div>
            <div style="font-size:22px;font-weight:700;margin:8px 0;">150,000</div>
            <div style="font-size:11px;color:#555;">9.9 TB · Hetzner Storage Box</div>
          </div>
        </div>

        <div style="display:grid;grid-template-columns:1.3fr 1fr;gap:20px;">
          <div style="background:#FFF;border:1px solid #E5E5E0;padding:24px;">
            <div style="display:flex;justify-content:space-between;margin-bottom:20px;">
              <strong style="font-size:14px;">Biểu đồ Doanh thu 12 tháng (Triệu VNĐ)</strong>
              <span style="font-size:12px;color:#A6A182;font-weight:600;">Cao nhất: T12 (84.5tr)</span>
            </div>
            <div style="display:flex;align-items:flex-end;gap:12px;height:160px;border-bottom:1px solid #D4D4CE;padding-bottom:8px;">
              ${bars.map((v, i) => `
                <div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;">
                  <div style="width:100%;height:${v}px;background:${i===11?'#A6A182':'#1B1B1B'};"></div>
                </div>
              `).join('')}
            </div>
            <div style="display:flex;gap:12px;margin-top:8px;">
              ${bars.map((_, i) => `<div style="flex:1;text-align:center;font-size:10px;color:#888;">T${i+1}</div>`).join('')}
            </div>
          </div>

          <div style="background:#FFF;border:1px solid #E5E5E0;padding:24px;">
            <strong style="font-size:14px;">Nhập hàng loạt CSV (Chạy nền)</strong>
            <div style="background:#F8F8F8;border:1px solid #E5E5E0;padding:16px;margin:16px 0;">
              <div style="display:flex;justify-content:space-between;font-size:13px;font-weight:600;">
                <span>batch_furniture_50k.csv</span>
                <span style="color:#A6A182;">${state.csvFixed ? '100%' : '84.3%'}</span>
              </div>
              <div style="height:8px;background:#E5E5E0;margin:10px 0;">
                <div style="height:100%;width:${state.csvFixed ? '100%' : '84.3%'};background:#A6A182;transition:width 0.3s;"></div>
              </div>
              <div style="font-size:11px;color:#888;">${state.csvFixed ? '50,000 / 50,000 dòng hoàn tất' : '42,150 / 50,000 dòng đã xử lý'}</div>
            </div>
            ${state.csvFixed ? `<div style="padding:14px;background:#F0FDFA;border:1px solid #A6A182;font-size:12.5px;color:#1B1B1B;">✓ Tất cả 3 dòng lỗi đã được xử lý và đồng bộ Meilisearch!</div>` : `
              <div style="background:#FDF8EE;border:1px solid #EED8A8;padding:12px;font-size:12px;margin-bottom:12px;">
                <strong style="color:#C69123;">3 dòng lỗi:</strong> #14,209 (thiếu .zip), #28,914 (sai Engine), #39,002 (ảnh 0KB)
              </div>
              <button class="btn-dark" style="width:100%;" onclick="state.csvFixed=true;showToast('Đã chạy lại 3 dòng lỗi thành công!');render()">CHẠY LẠI 3 DÒNG LỖI</button>
            `}
          </div>
        </div>
      </div>
    </div>
  `;
}

function render() {
  renderHeader();
  const app = document.getElementById('app');
  if (state.route === 'home') app.innerHTML = renderHome();
  else if (state.route === 'catalog') app.innerHTML = renderCatalog();
  else if (state.route === 'detail') app.innerHTML = renderDetail();
  else if (state.route === 'account') app.innerHTML = renderAccount();
  else if (state.route === 'cart') app.innerHTML = renderCart();
  else if (state.route === 'membership') app.innerHTML = renderMembership();
  else if (state.route === 'admin') app.innerHTML = renderAdmin();
}

render();
