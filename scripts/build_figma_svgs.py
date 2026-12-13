import base64
import html
import os
import random
import xml.etree.ElementTree as ET

CACHE_DIR = "d:/OPENCODE/3dsale/assets/cache"
OUT_DIR = "d:/OPENCODE/3dsale/figma-svgs"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "Lexend"

C = {
    "bg": "#F8F8F8",
    "surface": "#FFFFFF",
    "surface_alt": "#F2F2EF",
    "dark": "#1B1B1B",
    "dark_2": "#212121",
    "black": "#000000",
    "olive": "#A6A182",
    "gold": "#C69123",
    "ink": "#1B1B1B",
    "ink_2": "#555555",
    "muted": "#888888",
    "border": "#E5E5E0",
    "border_strong": "#D4D4CE",
    "ghost": "#EFEFED",
}

def esc(s: str) -> str:
    return html.escape(str(s), quote=True)

def load_b64(filename: str) -> str:
    with open(os.path.join(CACHE_DIR, filename), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")

IMGS = {name: load_b64(name) for name in sorted(os.listdir(CACHE_DIR)) if name.endswith(".jpg")}
IMG_KEYS = list(IMGS.keys())

def svg_wrap(w: int, h: int, body: str, defs: str = "", grid_lines: bool = True) -> str:
    defs_block = f"<defs>\n{defs}\n</defs>" if defs else ""
    gl = ""
    if grid_lines:
        xs = [120, 320, 520, 720, 920, 1120, 1320]
        gl = '<g id="Architectural_Grid_Lines">\n' + "".join(
            f'<line x1="{gx}" y1="0" x2="{gx}" y2="{h}" stroke="{C["border"]}" stroke-width="1"/>\n'
            for gx in xs
        ) + "</g>"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" fill="none">\n'
        f"{defs_block}\n"
        f'<rect width="{w}" height="{h}" fill="{C["bg"]}"/>\n'
        f"{gl}\n"
        f"{body}\n"
        f"</svg>"
    )

def clipped_image(clip_id: str, x: int, y: int, w: int, h: int, img_key: str) -> tuple[str, str]:
    cdef = f'<clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
    tag = (
        f'<image href="{IMGS[img_key]}" x="{x}" y="{y}" width="{w}" height="{h}" '
        f'preserveAspectRatio="xMidYMid slice" clip-path="url(#{clip_id})"/>'
    )
    return cdef, tag

def details_link(x: int, y: int, label: str = "Xem chi tiết", color: str = "#A6A182") -> str:
    return (
        f'<g transform="translate({x},{y})">'
        f'<line x1="0" y1="0" x2="26" y2="0" stroke="{color}" stroke-width="1"/>'
        f'<circle cx="30" cy="0" r="3" stroke="{color}" stroke-width="1" fill="none"/>'
        f'<text x="42" y="4" fill="{color}" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1.2">{esc(label.upper())}</text>'
        f'</g>'
    )

def realistic_qr_svg(x: int, y: int, size: int = 168) -> str:
    """Generates a realistic 21x21 QR matrix with finder, timing, and deterministic data modules."""
    n = 21
    cell = size / n
    rng = random.Random(20261213)
    grid = [[0] * n for _ in range(n)]

    def draw_finder(r0, c0):
        for r in range(7):
            for c in range(7):
                if r in (0, 6) or c in (0, 6) or (2 <= r <= 4 and 2 <= c <= 4):
                    grid[r0 + r][c0 + c] = 1
                else:
                    grid[r0 + r][c0 + c] = -1  # forced white

    draw_finder(0, 0)
    draw_finder(0, n - 7)
    draw_finder(n - 7, 0)

    # Separator white border around finders
    for i in range(8):
        if i < n:
            for rr, cc in [(7, i), (i, 7), (7, n - 1 - i), (i, n - 8), (n - 8, i), (n - 1 - i, 7)]:
                if grid[rr][cc] == 0:
                    grid[rr][cc] = -1

    # Timing patterns
    for i in range(8, n - 8):
        val = 1 if i % 2 == 0 else -1
        grid[6][i] = val
        grid[i][6] = val

    # Data modules
    rects = []
    for r in range(n):
        for c in range(n):
            v = grid[r][c]
            if v == 0:
                v = 1 if rng.random() < 0.48 else -1
            if v == 1:
                rx = x + c * cell
                ry = y + r * cell
                rects.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{cell:.1f}" height="{cell:.1f}" fill="#09090B"/>')
    return f'<rect x="{x-8}" y="{y-8}" width="{size+16}" height="{size+16}" fill="#FFFFFF"/>' + "".join(rects)

def header_lalita(active: str = "3D MODELS") -> str:
    nav = [
        ("3D MODELS", 310),
        ("3D SCENES", 450),
        ("TEXTURES", 590),
        ("GÓI THÀNH VIÊN", 720),
        ("BLOG", 895),
    ]
    nav_svg = []
    for lbl, nx in nav:
        col = C["olive"] if lbl == active else C["ink"]
        nav_svg.append(f'<text x="{nx}" y="48" fill="{col}" font-family="{FONT}" font-size="12" font-weight="500" letter-spacing="1.2">{lbl}</text>')
        if lbl == active:
            nav_svg.append(f'<rect x="{nx}" y="58" width="40" height="1.5" fill="{C["olive"]}"/>')

    return f'''
  <g id="Header_Lalita">
    <rect width="1440" height="84" fill="{C["surface"]}"/>
    <line x1="0" y1="84" x2="1440" y2="84" stroke="{C["border"]}"/>
    <rect x="64" y="24" width="32" height="32" fill="{C["black"]}"/>
    <path d="M74 34L80 30L86 34V44L80 48L74 44V34Z" stroke="{C["olive"]}" stroke-width="1.5" fill="none"/>
    <text x="108" y="42" fill="{C["ink"]}" font-family="{FONT}" font-size="16" font-weight="700" letter-spacing="2">SALE3D</text>
    <text x="108" y="56" fill="{C["olive"]}" font-family="{FONT}" font-size="9" font-weight="600" letter-spacing="1.5">INTERIOR &amp; 3D ASSETS</text>
    {"".join(nav_svg)}
    <text x="1156" y="48" fill="{C["ink_2"]}" font-family="{FONT}" font-size="11.5" font-weight="500" letter-spacing="1">GIỎ HÀNG (2)</text>
    <line x1="1256" y1="32" x2="1256" y2="52" stroke="{C["border_strong"]}"/>
    <rect x="1274" y="25" width="102" height="34" fill="{C["black"]}"/>
    <text x="1325" y="46" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1">TÀI KHOẢN</text>
  </g>'''

def footer_lalita(y: int) -> str:
    return f'''
  <g id="Footer_Lalita">
    <rect y="{y}" width="1440" height="220" fill="{C["dark_2"]}"/>
    <rect x="64" y="{y+26}" width="1312" height="168" fill="{C["black"]}"/>
    <line x1="480" y1="{y+26}" x2="480" y2="{y+194}" stroke="#1E1E1E"/>
    <line x1="920" y1="{y+26}" x2="920" y2="{y+194}" stroke="#1E1E1E"/>

    <text x="104" y="{y+70}" fill="#FFFFFF" font-family="{FONT}" font-size="18" font-weight="700" letter-spacing="2">SALE3D</text>
    <text x="104" y="{y+96}" fill="{C["olive"]}" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1.2">150.000+ MODEL 3D CHUẨN TỶ LỆ</text>
    <text x="104" y="{y+126}" fill="#888888" font-family="{FONT}" font-size="12">Thư viện dành riêng cho kiến trúc sư</text>
    <text x="104" y="{y+146}" fill="#888888" font-family="{FONT}" font-size="12">và designer 3ds Max, SketchUp.</text>

    <text x="520" y="{y+70}" fill="{C["olive"]}" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1.5">THANH TOÁN TỰ ĐỘNG</text>
    <text x="520" y="{y+98}" fill="#FFFFFF" font-family="{FONT}" font-size="14" font-weight="500">SePay VietQR (1–2 phút)</text>
    <text x="520" y="{y+126}" fill="#FFFFFF" font-family="{FONT}" font-size="14" font-weight="500">PayPal Quốc Tế (USD)</text>
    <text x="520" y="{y+158}" fill="#888888" font-family="{FONT}" font-size="11">Hỗ trợ: Zalo 0775 537 889</text>

    <text x="960" y="{y+70}" fill="{C["olive"]}" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1.5">DANH MỤC CHÍNH</text>
    <text x="960" y="{y+98}" fill="#FFFFFF" font-family="{FONT}" font-size="13">3D Models · 3D Scenes · Textures</text>
    <text x="960" y="{y+126}" fill="#FFFFFF" font-family="{FONT}" font-size="13">Gói Thành Viên · Blog &amp; SEO</text>
    <text x="960" y="{y+162}" fill="{C["olive"]}" font-family="{FONT}" font-size="10.5" font-weight="600" letter-spacing="1.2">© 2026 SALE3D · DESIGN BY MAYYTECH</text>

    <rect x="1320" y="{y+139}" width="56" height="55" fill="{C["olive"]}"/>
    <text x="1348" y="{y+171}" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="11" font-weight="700" letter-spacing="1">UP</text>
  </g>'''

# ==============================================================================
# 01: HOMEPAGE (Rich Lalita Rhythm + Categories + Featured + Gallery + Blog + VIP)
# ==============================================================================
def build_01():
    c_hero, i_hero = clipped_image("l_hero", 64, 108, 1312, 460, "hero_living.jpg")
    c_st1, i_st1 = clipped_image("l_st1", 120, 810, 540, 360, "m01_modern_lux.jpg")
    c_st2, i_st2 = clipped_image("l_st2", 780, 750, 540, 360, "m10_penthouse.jpg")
    c_g1, i_g1 = clipped_image("l_g1", 120, 1360, 580, 360, "m02_vinhomes.jpg")
    c_g2, i_g2 = clipped_image("l_g2", 740, 1360, 580, 360, "m07_indochine.jpg")
    c_b1, i_b1 = clipped_image("l_b1", 120, 1860, 380, 210, "m03_ramada.jpg")
    c_b2, i_b2 = clipped_image("l_b2", 530, 1860, 380, 210, "m04_baichay.jpg")
    c_b3, i_b3 = clipped_image("l_b3", 940, 1860, 380, 210, "m11_shophouse1.jpg")
    defs_list = [c_hero, c_st1, c_st2, c_g1, c_g2, c_b1, c_b2, c_b3]

    # 8-Category Architectural Strip
    cats = [
        ("Furniture", "42,180"), ("Lighting", "18,450"), ("Decoration", "24,900"), ("Kitchen & Bath", "16,320"),
        ("Plants", "11,240"), ("Architecture", "12,640"), ("3D Scenes", "3,210"), ("Textures 4K", "8,430"),
    ]
    cat_strip = []
    for idx, (cn, cc) in enumerate(cats):
        cx = 64 + idx * 164
        cat_strip.append(
            f'<rect x="{cx}" y="584" width="164" height="72" fill="{C["surface"]}" stroke="{C["border"]}"/>'
            f'<text x="{cx+16}" y="614" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="600">{esc(cn)}</text>'
            f'<text x="{cx+16}" y="636" fill="{C["olive"]}" font-family="{FONT}" font-size="11" font-weight="600">{cc} models</text>'
        )

    body = header_lalita("3D MODELS") + f'''
  <!-- 1. Hero -->
  <g id="Hero_Section">
    {i_hero}
    <rect x="64" y="108" width="1312" height="460" fill="#000000" fill-opacity="0.56"/>
    <text x="1280" y="480" text-anchor="end" fill="#FFFFFF" fill-opacity="0.14" font-family="{FONT}" font-size="340" font-weight="700">3D</text>
    <text x="120" y="216" fill="{C["olive"]}" font-family="{FONT}" font-size="12" font-weight="600" letter-spacing="3">THƯ VIỆN KIẾN TRÚC &amp; NỘI THẤT</text>
    <text x="120" y="280" fill="#FFFFFF" font-family="{FONT}" font-size="50" font-weight="700" letter-spacing="-0.02em">150.000+ MODEL 3D</text>
    <text x="120" y="324" fill="#E5E5E5" font-family="{FONT}" font-size="15.5">Tối ưu cho 3ds Max, SketchUp, Corona &amp; V-Ray. Tìm kiếm dưới 0,2 giây.</text>

    <rect x="120" y="364" width="660" height="52" fill="#FFFFFF"/>
    <text x="144" y="395" fill="#666666" font-family="{FONT}" font-size="13">Tìm model: sofa bọc vải, đèn chùm, Indochine, Corona 10...</text>
    <rect x="640" y="364" width="140" height="52" fill="{C["olive"]}"/>
    <text x="710" y="395" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12" font-weight="700" letter-spacing="1.5">TÌM KIẾM</text>
    {details_link(120, 470, "Khám phá bộ sưu tập", "#A6A182")}
  </g>

  <!-- 2. 8-Category Architectural Strip -->
  <g id="Category_Strip">
    {"".join(cat_strip)}
  </g>

  <!-- 3. Staggered Running Models -->
  <g id="Staggered_Showcase">
    <text x="720" y="776" text-anchor="middle" fill="{C["ghost"]}" font-family="{FONT}" font-size="140" font-weight="700" letter-spacing="16">FEATURED</text>
    <text x="120" y="774" fill="{C["ink"]}" font-family="{FONT}" font-size="26" font-weight="700" letter-spacing="2">MODEL ĐỀ XUẤT</text>

    {i_st1}
    <rect x="380" y="1030" width="300" height="160" fill="{C["black"]}"/>
    <rect x="408" y="1056" width="40" height="1.5" fill="{C["olive"]}"/>
    <text x="408" y="1086" fill="#FFFFFF" font-family="{FONT}" font-size="16" font-weight="600">Sofa Modern Luxury</text>
    <text x="408" y="1110" fill="{C["gold"]}" font-family="{FONT}" font-size="12" font-weight="700">PRO · 49.000đ · CORONA 10</text>
    {details_link(408, 1152, "Xem chi tiết", C["olive"])}

    {i_st2}
    <rect x="760" y="970" width="300" height="160" fill="{C["black"]}"/>
    <rect x="788" y="996" width="40" height="1.5" fill="{C["olive"]}"/>
    <text x="788" y="1026" fill="#FFFFFF" font-family="{FONT}" font-size="16" font-weight="600">Penthouse Icon 40 Scene</text>
    <text x="788" y="1050" fill="{C["olive"]}" font-family="{FONT}" font-size="12" font-weight="700">FREE SCENE · V-RAY 6</text>
    {details_link(788, 1092, "Tải miễn phí", C["olive"])}
  </g>

  <!-- 4. Centered Spine + Packery Gallery -->
  <g id="Gallery_Section">
    <line x1="720" y1="1200" x2="720" y2="1250" stroke="{C["muted"]}" stroke-width="1"/>
    <text x="720" y="1288" text-anchor="middle" fill="{C["ink"]}" font-family="{FONT}" font-size="30" font-weight="700" letter-spacing="3">THƯ VIỆN CÔNG TRÌNH &amp; MODEL</text>
    <text x="700" y="1328" text-anchor="end" fill="{C["ink_2"]}" font-family="{FONT}" font-size="14">Kho 150.000 model chuẩn kích thước thực tế</text>
    <text x="740" y="1328" fill="{C["ink_2"]}" font-family="{FONT}" font-size="14">Tải lẻ SePay QR hoặc dùng Gói Thành Viên mỗi ngày</text>

    {i_g1}
    <rect x="420" y="1600" width="280" height="120" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
    <rect x="444" y="1624" width="40" height="1.5" fill="{C["olive"]}"/>
    <text x="444" y="1652" fill="{C["ink"]}" font-family="{FONT}" font-size="15" font-weight="700">Bộ Phòng Khách Vinhomes</text>
    <text x="444" y="1676" fill="{C["olive"]}" font-family="{FONT}" font-size="11.5" font-weight="700">FREE · 3DSMAX + FBX</text>

    {i_g2}
    <rect x="1040" y="1600" width="280" height="120" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
    <rect x="1064" y="1624" width="40" height="1.5" fill="{C["olive"]}"/>
    <text x="1064" y="1652" fill="{C["ink"]}" font-family="{FONT}" font-size="15" font-weight="700">Indochine Đương Đại Set</text>
    <text x="1064" y="1676" fill="{C["gold"]}" font-family="{FONT}" font-size="11.5" font-weight="700">PRO · 59.000đ · CORONA</text>
  </g>

  <!-- 5. Blog & Render Tips + VIP Strip -->
  <g id="Blog_Section">
    <text x="120" y="1820" fill="{C["ink"]}" font-family="{FONT}" font-size="24" font-weight="700" letter-spacing="2">TIN TỨC &amp; HƯỚNG DẪN RENDER</text>
    <rect x="120" y="1834" width="40" height="1.5" fill="{C["olive"]}"/>

    <rect x="120" y="1860" width="380" height="330" fill="{C["surface"]}" stroke="{C["border"]}"/>{i_b1}
    <text x="144" y="2104" fill="{C["olive"]}" font-family="{FONT}" font-size="11" font-weight="600">12/12/2026 · CORONA 10</text>
    <text x="144" y="2130" fill="{C["ink"]}" font-family="{FONT}" font-size="15" font-weight="700">Ánh sáng tự nhiên phòng ngủ Ramada</text>
    {details_link(144, 2162, "Đọc bài &amp; Tải model", C["olive"])}

    <rect x="530" y="1860" width="380" height="330" fill="{C["surface"]}" stroke="{C["border"]}"/>{i_b2}
    <text x="554" y="2104" fill="{C["olive"]}" font-family="{FONT}" font-size="11" font-weight="600">10/12/2026 · V-RAY 6</text>
    <text x="554" y="2130" fill="{C["ink"]}" font-family="{FONT}" font-size="15" font-weight="700">Vật liệu đá Marble cho bàn ăn 4K</text>
    {details_link(554, 2162, "Đọc bài &amp; Tải model", C["olive"])}

    <rect x="940" y="1860" width="380" height="330" fill="{C["surface"]}" stroke="{C["border"]}"/>{i_b3}
    <text x="964" y="2104" fill="{C["olive"]}" font-family="{FONT}" font-size="11" font-weight="600">08/12/2026 · INDOCHINE</text>
    <text x="964" y="2130" fill="{C["ink"]}" font-family="{FONT}" font-size="15" font-weight="700">Setup Shophouse Hiện Đại 2026</text>
    {details_link(964, 2162, "Đọc bài &amp; Tải model", C["olive"])}

    <!-- VIP Conversion Strip -->
    <rect x="120" y="2224" width="1200" height="104" fill="{C["black"]}"/>
    <text x="156" y="2268" fill="#FFFFFF" font-family="{FONT}" font-size="20" font-weight="700">Nâng cấp Gói Thành Viên — Tải tới 50–100 model PRO mỗi ngày</text>
    <text x="156" y="2294" fill="{C["olive"]}" font-family="{FONT}" font-size="13">Chỉ từ 350.000đ/tháng · Reset 00:00 mỗi ngày · Kích hoạt tự động SePay QR</text>
    <rect x="1100" y="2252" width="184" height="48" fill="{C["olive"]}"/>
    <text x="1192" y="2281" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12.5" font-weight="700" letter-spacing="1">XEM BẢNG GIÁ VIP</text>
  </g>''' + footer_lalita(2360)
    return svg_wrap(1440, 2580, body, "\n".join(defs_list))

# ==============================================================================
# 02: CATALOG INFINITE SCROLL (12 cards + Row 5 partial fade indicating infinite scroll)
# ==============================================================================
def build_02():
    c_ban, i_ban = clipped_image("c_ban", 0, 84, 1440, 170, "m10_penthouse.jpg")
    defs_list = [c_ban]
    cards = []
    titles = [
        "Sofa Modern Luxury", "Phòng Khách Vinhomes", "Giường Ngủ Ramada",
        "Bàn Ăn Bãi Cháy", "Tủ Bếp Green Diamond", "Ghế Dragon Castle",
        "Sofa Indochine Mây", "Đèn Chùm Nhà Phố", "Tủ Rượu Hùng Thắng",
        "Penthouse Icon 40", "Shophouse Hiện Đại", "Quầy Bar Cafe 02",
        "Nội Thất Chung Cư 01", "Bàn Trà Terrazzo", "Bộ Ghế Ăn Walnut",
    ]
    for i, t in enumerate(titles):
        col = i % 3
        row = i // 3
        cx = 400 + col * 336
        cy = 344 + row * 286
        cd, ci = clipped_image(f"cat_{i}", cx, cy, 316, 200, IMG_KEYS[i % len(IMG_KEYS)])
        defs_list.append(cd)
        is_pro = i % 3 != 1
        op = ' opacity="0.32"' if row == 4 else ""
        cards.append(f'''
  <g id="Cat_Card_{i}"{op}>
    <rect x="{cx}" y="{cy}" width="316" height="270" fill="{C["surface"]}" stroke="{C["border"]}"/>
    {ci}
    <rect x="{cx}" y="{cy}" width="52" height="22" fill="{C["black"] if is_pro else C["olive"]}"/>
    <text x="{cx+26}" y="{cy+15}" text-anchor="middle" fill="{C["gold"] if is_pro else "#FFFFFF"}" font-family="{FONT}" font-size="10" font-weight="700">{"PRO" if is_pro else "FREE"}</text>
    <text x="{cx+16}" y="{cy+228}" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="600">{esc(t)}</text>
    <text x="{cx+16}" y="{cy+250}" fill="{C["muted"]}" font-family="{FONT}" font-size="11">Corona 10 · 3dsMax</text>
    <text x="{cx+300}" y="{cy+250}" text-anchor="end" fill="{C["gold"] if is_pro else C["olive"]}" font-family="{FONT}" font-size="12" font-weight="700">{"49.000đ" if is_pro else "0đ"}</text>
  </g>''')

    body = header_lalita("3D MODELS") + f'''
  <g id="Page_Header">
    {i_ban}
    <rect x="0" y="84" width="1440" height="170" fill="#000000" fill-opacity="0.65"/>
    <text x="64" y="182" fill="#FFFFFF" font-family="{FONT}" font-size="34" font-weight="500" letter-spacing="1">THƯ VIỆN 3D MODELS</text>
    <text x="1376" y="180" text-anchor="end" fill="#CCCCCC" font-family="{FONT}" font-size="12">Trang chủ  &gt;  <tspan fill="{C["olive"]}">3D Models (150.000+)</tspan></text>
  </g>

  <g id="Sidebar_Filters">
    <rect x="64" y="286" width="300" height="1500" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <text x="92" y="330" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700" letter-spacing="1.5">DANH MỤC</text>
    <rect x="92" y="342" width="40" height="1.5" fill="{C["olive"]}"/>
    <text x="92" y="380" fill="{C["olive"]}" font-family="{FONT}" font-size="13" font-weight="700">Furniture (42,180)</text>
    <line x1="92" y1="396" x2="336" y2="396" stroke="{C["border"]}"/>
    <text x="92" y="422" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">Lighting (18,450)</text>
    <line x1="92" y1="438" x2="336" y2="438" stroke="{C["border"]}"/>
    <text x="92" y="464" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">Decoration (24,900)</text>
    <line x1="92" y1="480" x2="336" y2="480" stroke="{C["border"]}"/>
    <text x="92" y="506" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">Kitchen &amp; Bath (16,320)</text>
    <line x1="92" y1="522" x2="336" y2="522" stroke="{C["border"]}"/>
    <text x="92" y="548" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">3D Scenes (3,210)</text>

    <text x="92" y="608" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700" letter-spacing="1.5">RENDER ENGINE</text>
    <rect x="92" y="620" width="40" height="1.5" fill="{C["olive"]}"/>
    <text x="92" y="656" fill="{C["ink"]}" font-family="{FONT}" font-size="13" font-weight="600">■ Corona 10 (84,200)</text>
    <text x="92" y="686" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">□ V-Ray 6 (62,150)</text>
    <text x="92" y="716" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">□ 3dsMax + SketchUp</text>

    <text x="92" y="776" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700" letter-spacing="1.5">PHONG CÁCH</text>
    <rect x="92" y="788" width="40" height="1.5" fill="{C["olive"]}"/>
    <text x="92" y="824" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">Modern · Luxury · Indochine</text>
  </g>

  <g id="Catalog_Topbar">
    <rect x="400" y="286" width="84" height="38" fill="{C["black"]}"/>
    <text x="442" y="310" text-anchor="middle" fill="{C["gold"]}" font-family="{FONT}" font-size="11" font-weight="700">PRO</text>
    <rect x="492" y="286" width="84" height="38" fill="{C["olive"]}"/>
    <text x="534" y="310" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="11" font-weight="700">FREE</text>
    <text x="604" y="310" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12">Meilisearch · 150,000 models (118ms)</text>
    <rect x="1180" y="286" width="208" height="38" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
    <text x="1284" y="310" text-anchor="middle" fill="{C["ink"]}" font-family="{FONT}" font-size="12">Sắp xếp: Mới nhất ▾</text>
    {"".join(cards)}

    <!-- Infinite Scroll Indicator Bar -->
    <rect x="400" y="1786" width="988" height="48" fill="{C["surface"]}" stroke="{C["olive"]}"/>
    <text x="894" y="1815" text-anchor="middle" fill="{C["olive"]}" font-family="{FONT}" font-size="12.5" font-weight="700" letter-spacing="1">CUỘN XUỐNG ĐỂ TẢI THÊM TỰ ĐỘNG (ĐANG HIỂN THỊ 15 / 150.000 MODEL) ↓</text>
  </g>''' + footer_lalita(1870)
    return svg_wrap(1440, 2090, body, "\n".join(defs_list))

# ==============================================================================
# 03: MODEL DETAIL (Specs + Project Story + 4-Col Similar Products Grid)
# ==============================================================================
def build_03_detail():
    c_ban, i_ban = clipped_image("d_ban", 0, 84, 1440, 170, "hero_living.jpg")
    c_hero, i_hero = clipped_image("d_hero", 64, 286, 840, 480, "m01_modern_lux.jpg")
    defs_list = [c_ban, c_hero]
    thumbs = []
    for i in range(4):
        tx = 64 + i * 213
        cd, ci = clipped_image(f"dt_{i}", tx, 828, 200, 130, IMG_KEYS[i % len(IMG_KEYS)])
        defs_list.append(cd)
        thumbs.append(ci)

    # Bottom 4-column Similar Products Visual Grid
    sim_cards = []
    sim_titles = ["Sofa Vinhomes Hà Nội", "Giường Ngủ Ramada", "Bàn Ăn Đá Marble", "Indochine Đương Đại"]
    for i, st in enumerate(sim_titles):
        sx = 64 + i * 334
        sy = 1488
        cd, ci = clipped_image(f"sim_{i}", sx, sy, 314, 210, IMG_KEYS[(i + 1) % len(IMG_KEYS)])
        defs_list.append(cd)
        is_pro = i != 0
        sim_cards.append(f'''
  <g id="Sim_Card_{i}">
    <rect x="{sx}" y="{sy}" width="314" height="300" fill="{C["surface"]}" stroke="{C["border"]}"/>
    {ci}
    <rect x="{sx}" y="{sy}" width="52" height="22" fill="{C["black"] if is_pro else C["olive"]}"/>
    <text x="{sx+26}" y="{sy+15}" text-anchor="middle" fill="{C["gold"] if is_pro else "#FFFFFF"}" font-family="{FONT}" font-size="10" font-weight="700">{"PRO" if is_pro else "FREE"}</text>
    <text x="{sx+16}" y="{sy+242}" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="600">{esc(st)}</text>
    <text x="{sx+16}" y="{sy+266}" fill="{C["muted"]}" font-family="{FONT}" font-size="11.5">Corona 10 · 3dsMax</text>
    <text x="{sx+298}" y="{sy+266}" text-anchor="end" fill="{C["gold"] if is_pro else C["olive"]}" font-family="{FONT}" font-size="12.5" font-weight="700">{"49.000đ" if is_pro else "0đ"}</text>
  </g>''')

    rel_titles = [
        "Sofa Vinhomes Hà Nội · FREE",
        "Phòng Ngủ Ramada · 39.000đ",
        "Bàn Ăn Bãi Cháy · 59.000đ",
        "Indochine Đương Đại · 49.000đ",
        "Penthouse Icon 40 · 199.000đ",
    ]
    rel_rows = []
    for i, rt in enumerate(rel_titles):
        ry = 772 + i * 44
        rel_rows.append(
            f'<text x="968" y="{ry}" fill="{C["ink"]}" font-family="{FONT}" font-size="13">{esc(rt)}</text>'
            f'<line x1="968" y1="{ry+14}" x2="1348" y2="{ry+14}" stroke="{C["border"]}"/>'
        )

    body = header_lalita("3D MODELS") + f'''
  <g id="Page_Header">
    {i_ban}
    <rect x="0" y="84" width="1440" height="170" fill="#000000" fill-opacity="0.62"/>
    <text x="64" y="182" fill="#FFFFFF" font-family="{FONT}" font-size="34" font-weight="500">Bộ Sofa Phòng Khách Modern Luxury</text>
    <text x="1376" y="180" text-anchor="end" fill="#CCCCCC" font-family="{FONT}" font-size="12">Trang chủ  &gt;  3D Models  &gt;  <tspan fill="{C["olive"]}">Modern Luxury</tspan></text>
  </g>

  <g id="Left_Detail_Column">
    {i_hero}
    <text x="64" y="802" fill="{C["ink"]}" font-family="{FONT}" font-size="15" font-weight="700" letter-spacing="1.5">BỘ ẢNH RENDER</text>
    <rect x="64" y="812" width="40" height="1.5" fill="{C["olive"]}"/>
    {"".join(thumbs)}

    <!-- Signature 2-Tier Black & Gold Spec Card -->
    <rect x="64" y="982" width="840" height="54" fill="{C["black"]}"/>
    <text x="484" y="1008" text-anchor="middle" fill="{C["gold"]}" font-family="{FONT}" font-size="15" font-weight="700">Thông số kỹ thuật Model 3D</text>
    <text x="484" y="1026" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="11.5">Chuẩn tỷ lệ thực · Đầy đủ vật liệu PBR &amp; Texture 4K</text>

    <rect x="64" y="1036" width="840" height="88" fill="{C["gold"]}"/>
    <text x="204" y="1072" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="13.5" font-weight="700">Định dạng:</text>
    <text x="204" y="1096" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12">3dsMax 2017 + FBX + OBJ</text>
    <line x1="344" y1="1054" x2="344" y2="1106" stroke="#FFFFFF" stroke-opacity="0.35"/>
    <text x="484" y="1072" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="13.5" font-weight="700">Render Engine:</text>
    <text x="484" y="1096" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12">Corona 10 + V-Ray 6</text>
    <line x1="624" y1="1054" x2="624" y2="1106" stroke="#FFFFFF" stroke-opacity="0.35"/>
    <text x="764" y="1072" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="13.5" font-weight="700">Dung lượng &amp; Poly:</text>
    <text x="764" y="1096" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12">64.8 MB · 142,800 Polys</text>

    <!-- Chi tiết dự án & Mô tả Model (Added per user request!) -->
    <rect x="64" y="1148" width="840" height="248" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <text x="92" y="1186" fill="{C["ink"]}" font-family="{FONT}" font-size="16" font-weight="700" letter-spacing="1">CHI TIẾT DỰ ÁN &amp; MÔ TẢ MODEL</text>
    <rect x="92" y="1198" width="40" height="1.5" fill="{C["olive"]}"/>
    <text x="92" y="1234" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13.5">• Bộ sofa phòng khách phong cách Modern Luxury trích xuất trực tiếp từ công trình thực tế.</text>
    <text x="92" y="1264" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13.5">• Dựng chuẩn kích thước thật (240 × 95 × 78 cm), đơn vị mm, sạch lưới không lỗi mesh.</text>
    <text x="92" y="1294" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13.5">• Bao gồm đầy đủ texture vải Boucle 4K, map gỗ Sồi tự nhiên, shader Corona 10 &amp; V-Ray 6.</text>
    <text x="92" y="1324" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13.5">• Tương thích tốt với 3ds Max 2017–2025, kèm file .FBX và .OBJ cho SketchUp / Blender.</text>
    <text x="92" y="1364" fill="{C["gold"]}" font-family="{FONT}" font-size="13" font-weight="700">Đánh giá: 4.9 ★ (24 kiến trúc sư đã mua &amp; sử dụng)</text>
  </g>

  <g id="Right_Sticky_Sidebar">
    <rect x="936" y="286" width="440" height="820" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <text x="968" y="330" fill="{C["olive"]}" font-family="{FONT}" font-size="11" font-weight="700" letter-spacing="1.5">ID #3D-104892 · PRO MODEL</text>
    <text x="968" y="374" fill="{C["ink"]}" font-family="{FONT}" font-size="30" font-weight="700">49.000đ</text>
    <text x="1126" y="372" fill="{C["muted"]}" font-family="{FONT}" font-size="13">($2.00 USD)</text>

    <rect x="968" y="402" width="376" height="48" fill="{C["black"]}"/>
    <text x="1156" y="431" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="13" font-weight="700" letter-spacing="1.5">MUA NGAY · MỞ KHÓA TẢI</text>

    <rect x="968" y="462" width="376" height="44" fill="{C["surface"]}" stroke="{C["ink"]}"/>
    <text x="1156" y="489" text-anchor="middle" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="700" letter-spacing="1">THÊM VÀO GIỎ HÀNG</text>

    <rect x="968" y="518" width="376" height="54" fill="{C["olive"]}"/>
    <text x="1156" y="542" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12.5" font-weight="700" letter-spacing="1">TẢI VỚI GÓI THÀNH VIÊN</text>
    <text x="1156" y="560" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="10.5">Còn 38/50 lượt PRO hôm nay</text>

    <text x="968" y="630" fill="{C["ink"]}" font-family="{FONT}" font-size="15" font-weight="700" letter-spacing="1.5">MODEL TƯƠNG TỰ</text>
    <rect x="968" y="642" width="40" height="1.5" fill="{C["olive"]}"/>
    <text x="968" y="682" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">Kích thước: 240 × 95 × 78 cm · Vải Boucle</text>
    <line x1="968" y1="700" x2="1348" y2="700" stroke="{C["border"]}"/>
    {"".join(rel_rows)}
  </g>

  <!-- Bottom Full-Width 4-Column Similar Products Visual Grid -->
  <g id="Similar_Products_Grid">
    <text x="64" y="1446" fill="{C["ink"]}" font-family="{FONT}" font-size="22" font-weight="700" letter-spacing="1.5">CÁC SẢN PHẨM TƯƠNG TỰ</text>
    <rect x="64" y="1460" width="40" height="1.5" fill="{C["olive"]}"/>
    {"".join(sim_cards)}
  </g>''' + footer_lalita(1830)
    return svg_wrap(1440, 2050, body, "\n".join(defs_list))

# ==============================================================================
# 04: USER WORKSPACE & SIGNED DOWNLOADS
# ==============================================================================
def build_04_workspace():
    defs_list, cards = [], []
    for i in range(8):
        col = i % 4
        row = i // 4
        cx = 64 + col * 334
        cy = 340 + row * 310
        cd, ci = clipped_image(f"ws_{i}", cx, cy, 314, 210, IMG_KEYS[(i + 2) % len(IMG_KEYS)])
        defs_list.append(cd)
        cards.append(f'''
  <g id="WS_Card_{i}">
    <rect x="{cx}" y="{cy}" width="314" height="288" fill="{C["surface"]}" stroke="{C["border"]}"/>
    {ci}
    <text x="{cx+16}" y="{cy+238}" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="600">Model Đã Tải #{1042+i}</text>
    {details_link(cx+16, cy+264, "Tải lại .ZIP (Signed 15m)", C["olive"])}
  </g>''')

    body = header_lalita("3D MODELS") + f'''
  <text x="64" y="140" fill="{C["ink"]}" font-family="{FONT}" font-size="28" font-weight="700" letter-spacing="1">TÀI KHOẢN &amp; LỊCH SỬ TẢI XUỐNG</text>
  <rect x="64" y="172" width="438" height="118" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
  <text x="92" y="208" fill="{C["muted"]}" font-family="{FONT}" font-size="12" font-weight="600" letter-spacing="1">HẠN MỨC PRO HÔM NAY</text>
  <text x="92" y="252" fill="{C["ink"]}" font-family="{FONT}" font-size="28" font-weight="700">12 / 50</text>
  <text x="230" y="250" fill="{C["olive"]}" font-family="{FONT}" font-size="11.5" font-weight="700">RESET 00:00 VN</text>

  <rect x="501" y="172" width="438" height="118" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
  <text x="529" y="208" fill="{C["muted"]}" font-family="{FONT}" font-size="12" font-weight="600" letter-spacing="1">MODEL ĐÃ MUA VĨNH VIỄN</text>
  <text x="529" y="252" fill="{C["ink"]}" font-family="{FONT}" font-size="28" font-weight="700">128</text>
  <text x="598" y="250" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">file .max / .fbx</text>

  <rect x="938" y="172" width="438" height="118" fill="{C["black"]}"/>
  <text x="966" y="208" fill="{C["olive"]}" font-family="{FONT}" font-size="12" font-weight="600" letter-spacing="1">GÓI THÀNH VIÊN</text>
  <text x="966" y="252" fill="#FFFFFF" font-family="{FONT}" font-size="24" font-weight="700">UNLIMITED</text>
  <rect x="1216" y="220" width="132" height="38" fill="{C["olive"]}"/>
  <text x="1282" y="244" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="11.5" font-weight="700">GIA HẠN</text>
  {"".join(cards)}''' + footer_lalita(990)
    return svg_wrap(1440, 1210, body, "\n".join(defs_list))

# ==============================================================================
# 05: CART & CHECKOUT (Redesigned + Realistic 21x21 VietQR Matrix)
# ==============================================================================
def build_05_checkout():
    c1, i1 = clipped_image("ck1", 88, 250, 92, 92, "m01_modern_lux.jpg")
    c2, i2 = clipped_image("ck2", 88, 378, 92, 92, "m08_nhapho.jpg")

    body = header_lalita("3D MODELS") + f'''
  <!-- 3-Step Architectural Progress -->
  <text x="64" y="138" fill="{C["ink"]}" font-family="{FONT}" font-size="26" font-weight="700" letter-spacing="1">GIỎ HÀNG &amp; THANH TOÁN</text>
  <text x="1376" y="138" text-anchor="end" fill="{C["muted"]}" font-family="{FONT}" font-size="12">01. Giỏ hàng  ›  <tspan fill="{C["ink"]}" font-weight="700">02. Thanh toán SePay / PayPal</tspan>  ›  03. Tải file ngay</text>
  <line x1="64" y1="158" x2="1376" y2="158" stroke="{C["border_strong"]}"/>

  <!-- Left: Cart Table + Coupon + Summary -->
  <text x="64" y="204" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700" letter-spacing="1.2">SẢN PHẨM TRONG GIỎ (2)</text>
  <rect x="64" y="216" width="40" height="1.5" fill="{C["olive"]}"/>

  <rect x="64" y="232" width="760" height="128" fill="{C["surface"]}" stroke="{C["border"]}"/>{i1}
  <text x="204" y="278" fill="{C["ink"]}" font-family="{FONT}" font-size="16" font-weight="600">Bộ Sofa Phòng Khách Modern Luxury</text>
  <text x="204" y="304" fill="{C["muted"]}" font-family="{FONT}" font-size="12">ID #3D-104892 · 3dsMax 2017 + FBX · Corona 10 · 64.8 MB</text>
  <text x="204" y="328" fill="{C["olive"]}" font-family="{FONT}" font-size="11.5" font-weight="600">✓ Mở khóa tải vĩnh viễn ngay sau khi thanh toán</text>
  <text x="796" y="298" text-anchor="end" fill="{C["ink"]}" font-family="{FONT}" font-size="16" font-weight="700">49.000đ</text>

  <rect x="64" y="360" width="760" height="128" fill="{C["surface"]}" stroke="{C["border"]}"/>{i2}
  <text x="204" y="406" fill="{C["ink"]}" font-family="{FONT}" font-size="16" font-weight="600">Đèn Chùm Pha Lê Nhà Phố 08</text>
  <text x="204" y="432" fill="{C["muted"]}" font-family="{FONT}" font-size="12">ID #3D-098211 · 3dsMax 2020 · V-Ray 6 + Corona · 88.2 MB</text>
  <text x="204" y="456" fill="{C["olive"]}" font-family="{FONT}" font-size="11.5" font-weight="600">✓ Mở khóa tải vĩnh viễn ngay sau khi thanh toán</text>
  <text x="796" y="426" text-anchor="end" fill="{C["ink"]}" font-family="{FONT}" font-size="16" font-weight="700">59.000đ</text>

  <!-- Coupon & Totals -->
  <rect x="64" y="512" width="760" height="72" fill="{C["surface"]}" stroke="{C["border"]}"/>
  <text x="92" y="553" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13" font-weight="600">Mã ưu đãi</text>
  <rect x="192" y="529" width="444" height="38" fill="{C["bg"]}" stroke="{C["border_strong"]}"/>
  <text x="212" y="553" fill="{C["olive"]}" font-family="{FONT}" font-size="13" font-weight="700">SALE20 (Đã giảm 20%)</text>
  <rect x="648" y="529" width="148" height="38" fill="{C["black"]}"/>
  <text x="722" y="553" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12" font-weight="700">ÁP DỤNG</text>

  <rect x="64" y="598" width="760" height="176" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
  <text x="92" y="640" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13.5">Tạm tính (2 model)</text>
  <text x="796" y="640" text-anchor="end" fill="{C["ink"]}" font-family="{FONT}" font-size="13.5">108.000đ</text>
  <text x="92" y="674" fill="{C["olive"]}" font-family="{FONT}" font-size="13.5" font-weight="600">Giảm giá (SALE20)</text>
  <text x="796" y="674" text-anchor="end" fill="{C["olive"]}" font-family="{FONT}" font-size="13.5" font-weight="700">-21.600đ</text>
  <line x1="92" y1="698" x2="796" y2="698" stroke="{C["border"]}"/>
  <text x="92" y="742" fill="{C["ink"]}" font-family="{FONT}" font-size="18" font-weight="700">Tổng thanh toán</text>
  <text x="796" y="746" text-anchor="end" fill="{C["gold"]}" font-family="{FONT}" font-size="26" font-weight="700">86.400đ</text>

  <!-- Right: VietQR SePay (Realistic 21x21 QR) + PayPal -->
  <rect x="856" y="232" width="520" height="542" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
  <rect x="856" y="232" width="520" height="52" fill="{C["black"]}"/>
  <text x="888" y="264" fill="{C["olive"]}" font-family="{FONT}" font-size="12" font-weight="700" letter-spacing="1.5">CHUYỂN KHOẢN VIETQR · SEPAY TỰ ĐỘNG</text>

  <rect x="888" y="308" width="212" height="212" fill="{C["surface_alt"]}" stroke="{C["border_strong"]}"/>
  {realistic_qr_svg(910, 324, 168)}

  <text x="1124" y="334" fill="{C["muted"]}" font-family="{FONT}" font-size="11" font-weight="600">NGÂN HÀNG</text>
  <text x="1124" y="356" fill="{C["ink"]}" font-family="{FONT}" font-size="15" font-weight="700">MB Bank (Quân Đội)</text>
  <text x="1124" y="390" fill="{C["muted"]}" font-family="{FONT}" font-size="11" font-weight="600">SỐ TÀI KHOẢN</text>
  <text x="1124" y="412" fill="{C["ink"]}" font-family="{FONT}" font-size="15" font-weight="700">0775537889</text>
  <text x="1124" y="446" fill="{C["muted"]}" font-family="{FONT}" font-size="11" font-weight="600">SỐ TIỀN</text>
  <text x="1124" y="470" fill="{C["gold"]}" font-family="{FONT}" font-size="18" font-weight="700">86.400đ</text>
  <text x="1124" y="502" fill="{C["muted"]}" font-family="{FONT}" font-size="11" font-weight="600">NỘI DUNG CK</text>
  <text x="1124" y="524" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700">SALE3D 89421</text>

  <rect x="888" y="548" width="456" height="44" fill="{C["black"]}"/>
  <text x="1116" y="575" text-anchor="middle" fill="{C["olive"]}" font-family="{FONT}" font-size="12" font-weight="700">● ĐANG CHỜ XÁC NHẬN TỰ ĐỘNG (1–2 PHÚT)</text>

  <line x1="888" y1="616" x2="1344" y2="616" stroke="{C["border"]}"/>
  <text x="888" y="644" fill="{C["muted"]}" font-family="{FONT}" font-size="11.5" font-weight="600" letter-spacing="1">HOẶC THANH TOÁN QUỐC TẾ</text>
  <rect x="888" y="662" width="456" height="82" fill="{C["bg"]}" stroke="{C["border_strong"]}"/>
  <text x="912" y="698" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700">PayPal / Thẻ Visa, Mastercard</text>
  <text x="912" y="722" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12">Thanh toán $3.40 USD · Mở khóa tải ngay</text>
  <rect x="1216" y="684" width="108" height="38" fill="#0070BA"/>
  <text x="1270" y="708" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12.5" font-weight="700">PayPal</text>''' + footer_lalita(830)
    return svg_wrap(1440, 1050, body, c1 + "\n" + c2)

# ==============================================================================
# 06: MEMBERSHIP PLANS (Refined Lalita Editorial + Architectural Banner + Clean Cards)
# ==============================================================================
def build_06_membership():
    c_ban, i_ban = clipped_image("m_ban", 0, 84, 1440, 170, "m07_indochine.jpg")
    c_p1, i_p1 = clipped_image("mp1", 64, 340, 424, 140, "m03_ramada.jpg")
    c_p2, i_p2 = clipped_image("mp2", 508, 340, 424, 140, "hero_living.jpg")
    c_p3, i_p3 = clipped_image("mp3", 952, 340, 424, 140, "m10_penthouse.jpg")
    defs_list = [c_ban, c_p1, c_p2, c_p3]

    body = header_lalita("GÓI THÀNH VIÊN") + f'''
  <!-- Architectural Page Header Banner (consistent with 02 & 03) -->
  <g id="Page_Header">
    {i_ban}
    <rect x="0" y="84" width="1440" height="170" fill="#000000" fill-opacity="0.64"/>
    <text x="64" y="176" fill="#FFFFFF" font-family="{FONT}" font-size="34" font-weight="600" letter-spacing="1">GÓI THÀNH VIÊN PRO</text>
    <text x="64" y="206" fill="#D4D4D4" font-family="{FONT}" font-size="13">Hạn mức tải model PRO đặt lại tự động lúc 00:00 (GMT+7) · Thanh toán SePay QR &amp; PayPal</text>
    <text x="1376" y="180" text-anchor="end" fill="#CCCCCC" font-family="{FONT}" font-size="12">Trang chủ  &gt;  <tspan fill="{C["olive"]}">Gói Thành Viên</tspan></text>
  </g>

  <!-- Billing Toggle Row -->
  <g id="Billing_Controls">
    <text x="64" y="308" fill="{C["ink"]}" font-family="{FONT}" font-size="18" font-weight="700" letter-spacing="1">CHỌN GÓI PHÙ HỢP VỚI NHU CẦU STUDIO</text>
    <rect x="1088" y="282" width="288" height="40" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
    <rect x="1092" y="286" width="138" height="32" fill="{C["dark"]}"/>
    <text x="1161" y="307" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="11.5" font-weight="600">Theo tháng</text>
    <text x="1302" y="307" text-anchor="middle" fill="{C["ink_2"]}" font-family="{FONT}" font-size="11.5" font-weight="600">Theo năm (-15%)</text>
  </g>

  <!-- 3 Architectural Plan Cards with Photo Header -->
  <!-- Card 1: Premium -->
  <g id="Plan_Premium">
    <rect x="64" y="340" width="424" height="520" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
    {i_p1}
    <rect x="64" y="340" width="424" height="140" fill="#000000" fill-opacity="0.45"/>
    <text x="96" y="404" fill="#FFFFFF" font-family="{FONT}" font-size="22" font-weight="700">Premium</text>
    <text x="96" y="430" fill="#E5E5E5" font-family="{FONT}" font-size="12.5">Cá nhân làm diễn họa nội thất</text>

    <text x="96" y="534" fill="{C["ink"]}" font-family="{FONT}" font-size="32" font-weight="700">350.000đ</text>
    <text x="262" y="534" fill="{C["muted"]}" font-family="{FONT}" font-size="13">/ tháng</text>
    <rect x="96" y="556" width="160" height="26" fill="{C["surface_alt"]}" stroke="{C["border"]}"/>
    <text x="176" y="573" text-anchor="middle" fill="{C["ink"]}" font-family="{FONT}" font-size="11" font-weight="700">18 LƯỢT PRO / NGÀY</text>

    <line x1="96" y1="602" x2="456" y2="602" stroke="{C["border"]}"/>
    <text x="96" y="634" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">✓ Không giới hạn tải model FREE</text>
    <line x1="96" y1="652" x2="456" y2="652" stroke="{C["border"]}"/>
    <text x="96" y="680" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">✓ Đầy đủ 3dsMax, FBX, OBJ &amp; Texture 4K</text>
    <line x1="96" y1="698" x2="456" y2="698" stroke="{C["border"]}"/>
    <text x="96" y="726" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">✓ Reset hạn mức mỗi ngày lúc 00:00 VN</text>

    <rect x="96" y="780" width="360" height="48" fill="{C["surface"]}" stroke="{C["ink"]}" stroke-width="1.5"/>
    <text x="276" y="809" text-anchor="middle" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="700" letter-spacing="1">CHỌN GÓI PREMIUM</text>
  </g>

  <!-- Card 2: Unlimited (Refined Dark Accent Header + Olive CTA) -->
  <g id="Plan_Unlimited">
    <rect x="508" y="340" width="424" height="520" fill="{C["surface"]}" stroke="{C["ink"]}" stroke-width="2"/>
    {i_p2}
    <rect x="508" y="340" width="424" height="140" fill="#000000" fill-opacity="0.58"/>
    <rect x="780" y="358" width="132" height="24" fill="{C["olive"]}"/>
    <text x="846" y="374" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="10" font-weight="700" letter-spacing="1">PHỔ BIẾN NHẤT</text>
    <text x="540" y="404" fill="#FFFFFF" font-family="{FONT}" font-size="22" font-weight="700">Unlimited</text>
    <text x="540" y="430" fill="#E5E5E5" font-family="{FONT}" font-size="12.5">Tối ưu cho studio &amp; freelancer chuyên nghiệp</text>

    <text x="540" y="534" fill="{C["ink"]}" font-family="{FONT}" font-size="32" font-weight="700">450.000đ</text>
    <text x="706" y="534" fill="{C["muted"]}" font-family="{FONT}" font-size="13">/ tháng</text>
    <rect x="540" y="556" width="160" height="26" fill="{C["dark"]}"/>
    <text x="620" y="573" text-anchor="middle" fill="{C["olive"]}" font-family="{FONT}" font-size="11" font-weight="700">50 LƯỢT PRO / NGÀY</text>

    <line x1="540" y1="602" x2="900" y2="602" stroke="{C["border"]}"/>
    <text x="540" y="634" fill="{C["ink"]}" font-family="{FONT}" font-size="13" font-weight="600">✓ Bao gồm toàn bộ 3D Scenes &amp; HDRI Studio</text>
    <line x1="540" y1="652" x2="900" y2="652" stroke="{C["border"]}"/>
    <text x="540" y="680" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">✓ Link tải tốc độ cao Cloudflare / VPS</text>
    <line x1="540" y1="698" x2="900" y2="698" stroke="{C["border"]}"/>
    <text x="540" y="726" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">✓ Email nhắc gia hạn trước 3 ngày</text>

    <rect x="540" y="780" width="360" height="48" fill="{C["olive"]}"/>
    <text x="720" y="809" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12.5" font-weight="700" letter-spacing="1">ĐĂNG KÝ UNLIMITED →</text>
  </g>

  <!-- Card 3: Enterprise -->
  <g id="Plan_Enterprise">
    <rect x="952" y="340" width="424" height="520" fill="{C["surface"]}" stroke="{C["border_strong"]}"/>
    {i_p3}
    <rect x="952" y="340" width="424" height="140" fill="#000000" fill-opacity="0.52"/>
    <text x="984" y="404" fill="#FFFFFF" font-family="{FONT}" font-size="22" font-weight="700">Enterprise (1 Năm)</text>
    <text x="984" y="430" fill="#E5E5E5" font-family="{FONT}" font-size="12.5">Công ty thiết kế &amp; thi công nội thất</text>

    <text x="984" y="534" fill="{C["gold"]}" font-family="{FONT}" font-size="32" font-weight="700">4.500.000đ</text>
    <text x="1194" y="534" fill="{C["muted"]}" font-family="{FONT}" font-size="13">/ năm</text>
    <rect x="984" y="556" width="172" height="26" fill="#FDF8EE" stroke="{C["gold"]}"/>
    <text x="1070" y="573" text-anchor="middle" fill="{C["gold"]}" font-family="{FONT}" font-size="11" font-weight="700">100 LƯỢT PRO / NGÀY</text>

    <line x1="984" y1="602" x2="1344" y2="602" stroke="{C["border"]}"/>
    <text x="984" y="634" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">✓ Tiết kiệm 2 tháng so với gói tháng</text>
    <line x1="984" y1="652" x2="1344" y2="652" stroke="{C["border"]}"/>
    <text x="984" y="680" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">✓ Toàn bộ kho 150.000+ model &amp; scene</text>
    <line x1="984" y1="698" x2="1344" y2="698" stroke="{C["border"]}"/>
    <text x="984" y="726" fill="{C["ink_2"]}" font-family="{FONT}" font-size="13">✓ Xuất hóa đơn &amp; hỗ trợ riêng qua Zalo</text>

    <rect x="984" y="780" width="360" height="48" fill="{C["dark"]}"/>
    <text x="1164" y="809" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12.5" font-weight="700" letter-spacing="1">CHỌN ENTERPRISE</text>
  </g>

  <!-- Clean FAQ & Guarantee Strip -->
  <g id="Membership_FAQ">
    <rect x="64" y="892" width="644" height="132" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <text x="92" y="928" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700">Cơ chế gia hạn &amp; Tự động khóa quyền</text>
    <rect x="92" y="940" width="36" height="1.5" fill="{C["olive"]}"/>
    <text x="92" y="972" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">Hệ thống gửi email nhắc trước 3 ngày khi sắp hết hạn. Khi hết hạn,</text>
    <text x="92" y="994" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">quyền tải PRO tạm khóa; các model đã mua lẻ vẫn tải lại bình thường.</text>

    <rect x="732" y="892" width="644" height="132" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <text x="760" y="928" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700">Quản trị gói linh hoạt không cần sửa code</text>
    <rect x="760" y="940" width="36" height="1.5" fill="{C["olive"]}"/>
    <text x="760" y="972" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">Admin có thể tạo gói mới, thay đổi giá bán, hạn mức tải theo ngày</text>
    <text x="760" y="994" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">và danh sách quyền lợi ngay trong trang quản trị.</text>
  </g>''' + footer_lalita(1060)
    return svg_wrap(1440, 1280, body, "\n".join(defs_list))

# ==============================================================================
# 07: ADMIN CONSOLE (Fixed Dark Left Rail + Clean White KPI & Analytics Cards)
# ==============================================================================
def build_07_admin():
    # Dark architectural left sidebar (240px)
    nav_items = [
        ("Tổng quan & Doanh thu", True),
        ("Kho 150.000 Model", False),
        ("Nhập hàng loạt CSV", False),
        ("Đơn hàng SePay / PayPal", False),
        ("Quản lý Gói thành viên", False),
        ("Blog & SEO Sitemap", False),
        ("Cài đặt hệ thống", False),
    ]
    nav_svg = []
    for i, (lbl, act) in enumerate(nav_items):
        ny = 128 + i * 44
        if act:
            nav_svg.append(f'<rect x="0" y="{ny}" width="240" height="40" fill="#2A2A2A"/>')
            nav_svg.append(f'<rect x="0" y="{ny}" width="3" height="40" fill="{C["olive"]}"/>')
        col = "#FFFFFF" if act else "#999999"
        fw = "600" if act else "400"
        nav_svg.append(f'<text x="28" y="{ny+25}" fill="{col}" font-family="{FONT}" font-size="12.5" font-weight="{fw}">{esc(lbl)}</text>')

    # Clean 12-month bars
    bars = []
    vals = [42, 68, 54, 88, 72, 95, 64, 108, 82, 118, 92, 140]
    months = ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10", "T11", "T12"]
    for i, (v, m) in enumerate(zip(vals, months)):
        bx = 344 + i * 46
        by = 496 - v
        col = C["olive"] if i == 11 else C["dark"]
        bars.append(
            f'<rect x="{bx}" y="{by}" width="24" height="{v}" fill="{col}"/>'
            f'<text x="{bx+12}" y="518" text-anchor="middle" fill="{C["muted"]}" font-family="{FONT}" font-size="10">{m}</text>'
        )

    body = f'''
  <!-- Left Dark Architectural Admin Rail -->
  <g id="Admin_Sidebar">
    <rect x="0" y="0" width="240" height="960" fill="{C["dark"]}"/>
    <rect x="28" y="28" width="28" height="28" fill="{C["olive"]}"/>
    <text x="68" y="46" fill="#FFFFFF" font-family="{FONT}" font-size="15" font-weight="700" letter-spacing="1.5">SALE3D</text>
    <text x="68" y="60" fill="{C["olive"]}" font-family="{FONT}" font-size="9" font-weight="600" letter-spacing="1">ADMIN CONSOLE</text>
    <line x1="28" y1="88" x2="212" y2="88" stroke="#2E2E2E"/>
    {"".join(nav_svg)}
    <line x1="28" y1="860" x2="212" y2="860" stroke="#2E2E2E"/>
    <text x="28" y="894" fill="#FFFFFF" font-family="{FONT}" font-size="12" font-weight="600">Quản trị viên</text>
    <text x="28" y="914" fill="{C["olive"]}" font-family="{FONT}" font-size="10.5" font-weight="600" letter-spacing="0.8">DESIGN BY MAYYTECH</text>
  </g>

  <!-- Main Workspace -->
  <g id="Admin_Workspace">
    <!-- Top Header Strip -->
    <rect x="240" y="0" width="1200" height="76" fill="{C["surface"]}"/>
    <line x1="240" y1="76" x2="1440" y2="76" stroke="{C["border"]}"/>
    <text x="280" y="45" fill="{C["ink"]}" font-family="{FONT}" font-size="19" font-weight="700">Tổng quan Doanh thu &amp; Nhập kho 150.000 Model</text>
    <rect x="1040" y="20" width="160" height="36" fill="{C["bg"]}" stroke="{C["border_strong"]}"/>
    <text x="1120" y="43" text-anchor="middle" fill="{C["ink"]}" font-family="{FONT}" font-size="12">Tháng 12 / 2026 ▾</text>
    <rect x="1216" y="20" width="184" height="36" fill="{C["black"]}"/>
    <text x="1308" y="43" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12" font-weight="600">+ Nhập CSV mới</text>

    <!-- 4 Clean White KPI Cards with top 2px accent rule -->
    <rect x="280" y="104" width="265" height="114" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <rect x="280" y="104" width="265" height="3" fill="{C["olive"]}"/>
    <text x="304" y="138" fill="{C["muted"]}" font-family="{FONT}" font-size="11.5" font-weight="600">DOANH THU THÁNG 12</text>
    <text x="304" y="176" fill="{C["ink"]}" font-family="{FONT}" font-size="24" font-weight="700">84.500.000đ</text>
    <text x="304" y="200" fill="{C["olive"]}" font-family="{FONT}" font-size="11.5" font-weight="600">+18.4% so với tháng 11</text>

    <rect x="565" y="104" width="265" height="114" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <rect x="565" y="104" width="265" height="3" fill="{C["dark"]}"/>
    <text x="589" y="138" fill="{C["muted"]}" font-family="{FONT}" font-size="11.5" font-weight="600">ĐƠN HÀNG HÔM NAY</text>
    <text x="589" y="176" fill="{C["ink"]}" font-family="{FONT}" font-size="24" font-weight="700">142 đơn</text>
    <text x="589" y="200" fill="{C["ink_2"]}" font-family="{FONT}" font-size="11.5">SePay (118) · PayPal (24)</text>

    <rect x="850" y="104" width="265" height="114" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <rect x="850" y="104" width="265" height="3" fill="{C["gold"]}"/>
    <text x="874" y="138" fill="{C["muted"]}" font-family="{FONT}" font-size="11.5" font-weight="600">LƯỢT TẢI TRONG NGÀY</text>
    <text x="874" y="176" fill="{C["ink"]}" font-family="{FONT}" font-size="24" font-weight="700">4,890 lượt</text>
    <text x="874" y="200" fill="{C["ink_2"]}" font-family="{FONT}" font-size="11.5">FREE (3,120) · PRO (1,770)</text>

    <rect x="1135" y="104" width="265" height="114" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <rect x="1135" y="104" width="265" height="3" fill="{C["dark"]}"/>
    <text x="1159" y="138" fill="{C["muted"]}" font-family="{FONT}" font-size="11.5" font-weight="600">TỔNG KHO LƯU TRỮ</text>
    <text x="1159" y="176" fill="{C["ink"]}" font-family="{FONT}" font-size="24" font-weight="700">150,000</text>
    <text x="1159" y="200" fill="{C["ink_2"]}" font-family="{FONT}" font-size="11.5">9.9 TB · Hetzner Storage Box</text>

    <!-- Middle Row: 7/5 Split -->
    <rect x="280" y="242" width="640" height="304" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <text x="308" y="278" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700">Biểu đồ Doanh thu 12 tháng (Triệu VNĐ)</text>
    <text x="892" y="278" text-anchor="end" fill="{C["olive"]}" font-family="{FONT}" font-size="12" font-weight="600">Cao nhất: T12 (84.5tr)</text>
    <line x1="308" y1="356" x2="892" y2="356" stroke="{C["border"]}" stroke-dasharray="3 3"/>
    <line x1="308" y1="426" x2="892" y2="426" stroke="{C["border"]}" stroke-dasharray="3 3"/>
    <line x1="308" y1="496" x2="892" y2="496" stroke="{C["border_strong"]}"/>
    <text x="308" y="352" fill="{C["muted"]}" font-family="{FONT}" font-size="10">90tr</text>
    <text x="308" y="422" fill="{C["muted"]}" font-family="{FONT}" font-size="10">45tr</text>
    {"".join(bars)}

    <!-- CSV Background Job Monitor -->
    <rect x="940" y="242" width="460" height="304" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <text x="968" y="278" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700">Nhập hàng loạt CSV (Chạy nền)</text>
    <rect x="968" y="298" width="404" height="88" fill="{C["bg"]}" stroke="{C["border"]}"/>
    <text x="988" y="326" fill="{C["ink"]}" font-family="{FONT}" font-size="13" font-weight="600">batch_furniture_50k.csv</text>
    <text x="1352" y="326" text-anchor="end" fill="{C["olive"]}" font-family="{FONT}" font-size="13" font-weight="700">84.3%</text>
    <rect x="988" y="344" width="364" height="8" fill="{C["border"]}"/>
    <rect x="988" y="344" width="307" height="8" fill="{C["olive"]}"/>
    <text x="988" y="372" fill="{C["muted"]}" font-family="{FONT}" font-size="11">42,150 / 50,000 dòng đã xử lý</text>

    <text x="968" y="420" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">✓ Direct Upload thẳng lên Hetzner Storage Box</text>
    <text x="968" y="448" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">✓ Tự động nén ảnh preview sang định dạng WebP</text>
    <text x="968" y="476" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">✓ Đồng bộ chỉ mục tìm kiếm Meilisearch</text>
    <rect x="968" y="496" width="164" height="34" fill="{C["dark"]}"/>
    <text x="1050" y="517" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="11.5" font-weight="600">Xem nhật ký job</text>

    <!-- Bottom Row: 7/5 Split -->
    <rect x="280" y="570" width="640" height="350" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <text x="308" y="606" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700">Đơn hàng tự động gần nhất</text>
    <line x1="280" y1="624" x2="920" y2="624" stroke="{C["border"]}"/>
    <text x="308" y="652" fill="{C["muted"]}" font-family="{FONT}" font-size="11" font-weight="600">MÃ ĐƠN</text>
    <text x="420" y="652" fill="{C["muted"]}" font-family="{FONT}" font-size="11" font-weight="600">KHÁCH HÀNG</text>
    <text x="690" y="652" fill="{C["muted"]}" font-family="{FONT}" font-size="11" font-weight="600">SỐ TIỀN</text>
    <text x="892" y="652" text-anchor="end" fill="{C["muted"]}" font-family="{FONT}" font-size="11" font-weight="600">KÊNH THANH TOÁN</text>
    <line x1="308" y1="666" x2="892" y2="666" stroke="{C["border"]}"/>

    <text x="308" y="700" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="600">#ORD-89421</text>
    <text x="420" y="700" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">minhhoang.arch@gmail.com</text>
    <text x="690" y="700" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="700">86.400đ</text>
    <rect x="780" y="683" width="112" height="24" fill="{C["surface_alt"]}" stroke="{C["olive"]}"/>
    <text x="836" y="699" text-anchor="middle" fill="{C["ink"]}" font-family="{FONT}" font-size="11" font-weight="600">SePay · 1m12s</text>
    <line x1="308" y1="720" x2="892" y2="720" stroke="{C["border"]}"/>

    <text x="308" y="754" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="600">#ORD-89420</text>
    <text x="420" y="754" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">studio.k@design.com</text>
    <text x="690" y="754" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="700">$18.00</text>
    <rect x="780" y="737" width="112" height="24" fill="{C["dark"]}"/>
    <text x="836" y="753" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="11" font-weight="600">PayPal · Unlimited</text>
    <line x1="308" y1="774" x2="892" y2="774" stroke="{C["border"]}"/>

    <text x="308" y="808" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="600">#ORD-89419</text>
    <text x="420" y="808" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">nam.interior@gmail.com</text>
    <text x="690" y="808" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="700">350.000đ</text>
    <rect x="780" y="791" width="112" height="24" fill="{C["surface_alt"]}" stroke="{C["olive"]}"/>
    <text x="836" y="807" text-anchor="middle" fill="{C["ink"]}" font-family="{FONT}" font-size="11" font-weight="600">SePay · Premium</text>
    <line x1="308" y1="828" x2="892" y2="828" stroke="{C["border"]}"/>

    <text x="308" y="862" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="600">#ORD-89418</text>
    <text x="420" y="862" fill="{C["ink_2"]}" font-family="{FONT}" font-size="12.5">kien.arch@studio.vn</text>
    <text x="690" y="862" fill="{C["ink"]}" font-family="{FONT}" font-size="12.5" font-weight="700">49.000đ</text>
    <rect x="780" y="845" width="112" height="24" fill="{C["surface_alt"]}" stroke="{C["olive"]}"/>
    <text x="836" y="861" text-anchor="middle" fill="{C["ink"]}" font-family="{FONT}" font-size="11" font-weight="600">SePay · 54s</text>

    <!-- Clean CSV Error Log Panel -->
    <rect x="940" y="570" width="460" height="350" fill="{C["surface"]}" stroke="{C["border"]}"/>
    <text x="968" y="606" fill="{C["ink"]}" font-family="{FONT}" font-size="14" font-weight="700">Báo lỗi từng dòng CSV (3 dòng)</text>
    <line x1="940" y1="624" x2="1400" y2="624" stroke="{C["border"]}"/>

    <rect x="968" y="644" width="404" height="58" fill="#FDF8EE" stroke="#EED8A8"/>
    <text x="984" y="668" fill="{C["gold"]}" font-family="{FONT}" font-size="12" font-weight="700">Dòng #14,209 · Thiếu file gốc .zip</text>
    <text x="984" y="688" fill="{C["ink_2"]}" font-family="{FONT}" font-size="11.5">/assets/sofa_092.zip không tồn tại trên kho</text>

    <rect x="968" y="714" width="404" height="58" fill="#FDF8EE" stroke="#EED8A8"/>
    <text x="984" y="738" fill="{C["gold"]}" font-family="{FONT}" font-size="12" font-weight="700">Dòng #28,914 · Sai tên Render Engine</text>
    <text x="984" y="758" fill="{C["ink_2"]}" font-family="{FONT}" font-size="11.5">Giá trị “Vray5” cần chuẩn hóa về “V-Ray”</text>

    <rect x="968" y="784" width="404" height="58" fill="#FDF8EE" stroke="#EED8A8"/>
    <text x="984" y="808" fill="{C["gold"]}" font-family="{FONT}" font-size="12" font-weight="700">Dòng #39,002 · Ảnh preview 0 KB</text>
    <text x="984" y="828" fill="{C["ink_2"]}" font-family="{FONT}" font-size="11.5">Không thể chuyển đổi WebP từ ảnh lỗi</text>

    <rect x="968" y="860" width="404" height="40" fill="{C["black"]}"/>
    <text x="1170" y="885" text-anchor="middle" fill="#FFFFFF" font-family="{FONT}" font-size="12" font-weight="700" letter-spacing="1">CHẠY LẠI 3 DÒNG LỖI</text>
  </g>'''
    return svg_wrap(1440, 960, body, grid_lines=False)

FILES = {
    "01-homepage-lalita-studio.svg": build_01,
    "02-catalog-filters.svg": build_02,
    "03-model-detail.svg": build_03_detail,
    "04-user-workspace-downloads.svg": build_04_workspace,
    "05-cart-checkout-sepay.svg": build_05_checkout,
    "06-membership-plans.svg": build_06_membership,
    "07-admin-earnings-csv.svg": build_07_admin,
}

for fname, fn in FILES.items():
    out_path = os.path.join(OUT_DIR, fname)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(fn())
    ET.parse(out_path)
    print(f"Generated & validated {fname} ({os.path.getsize(out_path)//1024} KB)")
