import sqlite3
from pathlib import Path
from datetime import date, timedelta
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Gyoza House - POS Việt Nhật",
    page_icon="🥟",
    layout="wide",
    initial_sidebar_state="expanded",
)

HERO_IMAGE_URL = "https://images.unsplash.com/photo-1541696432-82c6da8ce7bf?auto=format&fit=crop&w=1400&q=80"
DEFAULT_GYOZA_IMG = "https://images.unsplash.com/photo-1625220194771-7ebdea0b70b9?auto=format&fit=crop&w=600&q=80"

# ==========================================================
# CSS PHONG CÁCH VIỆT - NHẬT FUSION & HIỆU ỨNG CHUYỂN ĐỘNG
# ==========================================================
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Be Vietnam Pro', sans-serif !important;
        color: #2B2523;
    }}

    /* Ẩn nút Deploy, footer và khoảng thừa mặc định */
    .stDeployButton, footer, #MainMenu {{
        display: none !important;
    }}
    header[data-testid="stHeader"] {{
        background: transparent !important;
    }}

    /* Hiệu ứng trượt lên mượt mà khi chuyển trang */
    @keyframes fadeInUp {{
        from {{
            opacity: 0;
            transform: translateY(14px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}

    .block-container {{
        padding-top: 1.2rem;
        padding-bottom: 2.5rem;
        max-width: 1280px;
        animation: fadeInUp 0.38s cubic-bezier(0.22, 1, 0.36, 1);
    }}

    /* Logo thương hiệu kiểu con dấu Hanko Nhật Bản */
    .hanko-brand {{
        background: linear-gradient(145deg, #B83B2A 0%, #8E281B 100%);
        padding: 1.3rem 1rem;
        border-radius: 18px;
        text-align: center;
        color: #FAF6F0;
        margin-bottom: 1.3rem;
        box-shadow: 0 8px 20px rgba(184, 59, 42, 0.24);
        border: 2px solid #D4A359;
        position: relative;
    }}
    .hanko-seal {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 54px;
        height: 54px;
        border: 2.5px solid #FAF6F0;
        border-radius: 12px;
        font-size: 1.8rem;
        margin-bottom: 0.45rem;
        background: rgba(255, 255, 255, 0.1);
    }}
    .hanko-brand h3 {{
        font-family: 'Playfair Display', serif !important;
        margin: 0;
        color: #FFFFFF !important;
        font-size: 1.25rem;
        font-weight: 700;
        letter-spacing: 0.8px;
    }}
    .hanko-brand p {{
        margin: 0.2rem 0 0 0;
        font-size: 0.76rem;
        color: #F7E8D8;
        letter-spacing: 0.4px;
    }}

    /* Menu Sidebar dạng thẻ bo góc + thanh viền vàng đồng */
    div[data-testid="stSidebar"] div[role="radiogroup"] {{
        gap: 0.5rem;
    }}
    div[data-testid="stSidebar"] div[role="radiogroup"] > label {{
        background-color: #FFFFFF;
        border: 1px solid #EAE0D5;
        border-left: 4px solid transparent;
        border-radius: 12px;
        padding: 0.7rem 0.95rem !important;
        transition: all 0.22s ease;
        cursor: pointer;
    }}
    div[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {{
        border-color: #D4A359;
        background-color: #FFF9F5;
        transform: translateX(4px);
    }}
    div[data-testid="stSidebar"] div[role="radiogroup"] > label[data-checked="true"] {{
        background: linear-gradient(135deg, #B83B2A 0%, #9E2E20 100%) !important;
        border-color: #B83B2A !important;
        border-left: 5px solid #D4A359 !important;
        box-shadow: 0 5px 14px rgba(184, 59, 42, 0.25);
    }}
    div[data-testid="stSidebar"] div[role="radiogroup"] > label[data-checked="true"] p {{
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }}

    /* Ảnh bìa Hero Banner */
    .hero-banner {{
        position: relative;
        background-image: linear-gradient(95deg, rgba(30, 22, 19, 0.88) 0%, rgba(30, 22, 19, 0.52) 55%, rgba(30, 22, 19, 0.18) 100%), url('{HERO_IMAGE_URL}');
        background-size: cover;
        background-position: center;
        border-radius: 20px;
        padding: 2.1rem 2.4rem;
        margin-bottom: 1.8rem;
        color: #FFFFFF;
        box-shadow: 0 12px 28px rgba(43, 37, 35, 0.16);
        border-bottom: 4px solid #D4A359;
    }}
    .hero-tag {{
        display: inline-block;
        background-color: #D4A359;
        color: #2B2523;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 0.25rem 0.8rem;
        border-radius: 999px;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.65rem;
    }}
    .hero-banner h1 {{
        font-family: 'Playfair Display', serif !important;
        margin: 0;
        color: #FFFFFF !important;
        font-size: 2.1rem;
        font-weight: 800;
        line-height: 1.2;
    }}
    .hero-banner p {{
        margin: 0.45rem 0 0 0;
        color: #F4EDE6;
        font-size: 0.95rem;
        max-width: 580px;
    }}

    /* Thẻ món ăn POS + hiệu ứng nổi và zoom ảnh */
    .pos-card {{
        background: #FFFFFF;
        border: 1px solid #EAE0D5;
        border-radius: 16px;
        overflow: hidden;
        box-shadow: 0 4px 14px rgba(43, 37, 35, 0.05);
        margin-bottom: 0.55rem;
        transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    }}
    .pos-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 10px 24px rgba(43, 37, 35, 0.12);
        border-color: #D4A359;
    }}
    .pos-img-wrap {{
        width: 100%;
        height: 145px;
        overflow: hidden;
    }}
    .pos-card img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
        transition: transform 0.35s ease;
    }}
    .pos-card:hover img {{
        transform: scale(1.07);
    }}
    .pos-card-body {{
        padding: 0.85rem 1rem 0.75rem 1rem;
    }}
    .pos-sku {{
        font-size: 0.7rem;
        font-weight: 600;
        color: #8C7A6B;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    .pos-title {{
        font-family: 'Playfair Display', serif;
        font-size: 1.08rem;
        font-weight: 700;
        color: #2B2523;
        margin: 0.15rem 0 0.4rem 0;
    }}
    .pos-meta {{
        display: flex;
        justify-content: space-between;
        align-items: center;
    }}
    .pos-price {{
        font-size: 1.02rem;
        font-weight: 700;
        color: #B83B2A;
    }}
    .stock-pill-ok {{
        background: #E9F2EC;
        color: #3E5C48;
        font-size: 0.73rem;
        font-weight: 600;
        padding: 0.18rem 0.55rem;
        border-radius: 999px;
    }}
    .stock-pill-low {{
        background: #FDECEB;
        color: #B83B2A;
        font-size: 0.73rem;
        font-weight: 600;
        padding: 0.18rem 0.55rem;
        border-radius: 999px;
    }}
    .qty-badge {{
        text-align: center;
        font-weight: 700;
        font-size: 1.05rem;
        color: #2B2523;
        padding-top: 0.38rem;
    }}

    /* Khung tổng tiền hóa đơn */
    .bill-total-box {{
        background: #FFF7F4;
        border: 1.5px dashed #B83B2A;
        border-radius: 14px;
        padding: 0.95rem 1.1rem;
        margin: 0.9rem 0;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }}
    .bill-total-label {{ font-weight: 600; color: #5C4D44; font-size: 0.92rem; }}
    .bill-total-value {{ font-weight: 800; color: #B83B2A; font-size: 1.38rem; }}

    /* Thẻ KPI */
    div[data-testid="stMetric"] {{
        background-color: #FFFFFF;
        border: 1px solid #EAE0D5;
        border-top: 4px solid #B83B2A;
        padding: 1.1rem 1.25rem;
        border-radius: 14px;
        box-shadow: 0 4px 14px rgba(43, 37, 35, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}
    div[data-testid="stMetric"]:hover {{
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(43, 37, 35, 0.09);
        border-top-color: #D4A359;
    }}
    div[data-testid="stMetricLabel"] {{
        color: #7A6B60;
        font-weight: 600;
    }}

    /* Form & Bảng */
    div[data-testid="stForm"] {{
        background-color: #FFFFFF;
        border: 1px solid #EAE0D5;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 4px 16px rgba(43, 37, 35, 0.05);
    }}
    div[data-testid="stDataFrame"] {{
        background-color: #FFFFFF;
        border: 1px solid #EAE0D5;
        border-radius: 14px;
        padding: 0.5rem;
        box-shadow: 0 3px 12px rgba(43, 37, 35, 0.04);
    }}

    /* Nút bấm có hiệu ứng nhấn (scale 0.97) */
    div.stButton > button, div[data-testid="stFormSubmitButton"] > button {{
        background: linear-gradient(135deg, #B83B2A 0%, #9E2E20 100%);
        color: #FFFFFF;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.18s ease;
    }}
    div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {{
        background: linear-gradient(135deg, #9E2E20 0%, #822317 100%);
        color: #FFFFFF;
        box-shadow: 0 5px 14px rgba(184, 59, 42, 0.28);
        transform: translateY(-1px);
    }}
    div.stButton > button:active, div[data-testid="stFormSubmitButton"] > button:active {{
        transform: scale(0.96);
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

DB_PATH = Path(__file__).resolve().parent / "database" / "gyoza.db"


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def ensure_image_column() -> None:
    with get_conn() as conn:
        cols = [r[1] for r in conn.execute("PRAGMA table_info(products);").fetchall()]
        if "image_url" not in cols:
            conn.execute("ALTER TABLE products ADD COLUMN image_url TEXT;")
            conn.commit()


def load_products(active_only: bool = False) -> pd.DataFrame:
    query = """
        SELECT
            p.product_id,
            p.sku,
            p.product_name,
            p.variant_name,
            p.selling_price,
            p.average_cost,
            p.reorder_level,
            p.is_active,
            p.image_url,
            COALESCE(SUM(l.quantity_change), 0) AS current_stock
        FROM products p
        LEFT JOIN inventory_logs l ON p.product_id = l.product_id
    """
    if active_only:
        query += " WHERE p.is_active = 1"
    query += " GROUP BY p.product_id ORDER BY p.product_id;"
    with get_conn() as conn:
        return pd.read_sql_query(query, conn)


def fmt_vnd(amount: float | int) -> str:
    return f"{int(round(amount)):,} đ"


def render_hero(tag: str, title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="hero-banner">
            <div class="hero-tag">{tag}</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


if not DB_PATH.exists():
    st.error("Chưa tìm thấy file database/gyoza.db. Hãy chạy lệnh `python init_db.py` trước.")
    st.stop()

ensure_image_column()

# Khởi tạo giỏ hàng trong session_state
if "cart" not in st.session_state:
    st.session_state.cart = {}

# Sidebar thương hiệu Hanko
st.sidebar.markdown(
    """
    <div class="hanko-brand">
        <div class="hanko-seal">🥟</div>
        <h3>GYOZA HOUSE</h3>
        <p>Bánh Xếp Việt – Nhật</p>
    </div>
    """,
    unsafe_allow_html=True,
)

menu = st.sidebar.radio(
    "Điều hướng",
    [
        "🛒 Bán hàng (POS)",
        "📦 Nhập hàng & Tồn kho",
        "🥟 Sản phẩm & Chi phí",
        "📊 Báo cáo Lãi/Lỗ",
    ],
    label_visibility="collapsed",
)

# ==========================================================
# MỤC 1: BÁN HÀNG POS (NÚT + / - TRỰC TIẾP & GIỎ HÀNG MƯỢT)
# ==========================================================
if menu == "🛒 Bán hàng (POS)":
    render_hero(
        "Việt – Nhật Fusion POS",
        "Quầy Bán Hàng Bánh Xếp",
        "Chạm nút + / − trên từng thẻ món để lên đơn tức thì — tự động trừ kho và ghi nhận giá vốn.",
    )
    products_df = load_products(active_only=True)

    if products_df.empty:
        st.warning("Chưa có sản phẩm nào. Hãy sang mục **🥟 Sản phẩm & Chi phí** để thêm các vị bánh xếp trước.")
    else:
        col_menu, col_cart = st.columns([1.65, 1], gap="large")
        product_map = {}

        with col_menu:
            st.markdown("### 🥟 Thực đơn Gyoza (6 chiếc/gói)")
            cols = st.columns(3)
            for idx, (_, row) in enumerate(products_df.iterrows()):
                pid = int(row["product_id"])
                stock_val = int(row["current_stock"])
                product_map[pid] = row
                img_url = row["image_url"] if pd.notna(row["image_url"]) and str(row["image_url"]).strip() else DEFAULT_GYOZA_IMG
                pill_cls = "stock-pill-ok" if stock_val > row["reorder_level"] else "stock-pill-low"
                current_qty = st.session_state.cart.get(pid, 0)

                # Đảm bảo giỏ hàng không vượt tồn kho
                if current_qty > stock_val:
                    current_qty = stock_val
                    st.session_state.cart[pid] = stock_val

                with cols[idx % 3]:
                    st.markdown(
                        f"""
                        <div class="pos-card">
                            <div class="pos-img-wrap">
                                <img src="{img_url}" alt="{row['variant_name']}">
                            </div>
                            <div class="pos-card-body">
                                <div class="pos-sku">{row['sku']}</div>
                                <div class="pos-title">{row['variant_name']}</div>
                                <div class="pos-meta">
                                    <span class="pos-price">{fmt_vnd(row['selling_price'])}</span>
                                    <span class="{pill_cls}">Tồn: {stock_val}</span>
                                </div>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    b1, b2, b3 = st.columns([1, 1.1, 1])
                    if b1.button("−", key=f"dec_{pid}", use_container_width=True, disabled=(current_qty <= 0)):
                        st.session_state.cart[pid] = max(0, current_qty - 1)
                        if st.session_state.cart[pid] == 0:
                            st.session_state.cart.pop(pid, None)
                        st.rerun()

                    b2.markdown(f"<div class='qty-badge'>{current_qty}</div>", unsafe_allow_html=True)

                    if b3.button("+", key=f"inc_{pid}", use_container_width=True, disabled=(current_qty >= stock_val)):
                        st.session_state.cart[pid] = current_qty + 1
                        st.rerun()

        with col_cart:
            with st.container(border=True):
                h1, h2 = st.columns([2, 1])
                h1.markdown("### 🧾 Hóa đơn")
                if st.session_state.cart:
                    if h2.button("🗑️ Xóa hết", use_container_width=True):
                        st.session_state.cart = {}
                        st.rerun()

                selected_items = []
                subtotal = 0
                if not st.session_state.cart:
                    st.info("Bấm nút **+** trên thẻ món ăn bên trái để thêm vào đơn.")
                else:
                    for pid, qty in list(st.session_state.cart.items()):
                        if pid in product_map and qty > 0:
                            r = product_map[pid]
                            line_total = qty * int(r["selling_price"])
                            subtotal += line_total
                            selected_items.append(
                                {
                                    "pid": pid,
                                    "name": r["variant_name"],
                                    "qty": int(qty),
                                    "price": int(r["selling_price"]),
                                    "cost": int(r["average_cost"]),
                                }
                            )
                            ic1, ic2 = st.columns([4, 1])
                            ic1.markdown(f"**{r['variant_name']}** × `{qty}` — **{fmt_vnd(line_total)}**")
                            if ic2.button("✕", key=f"rm_{pid}", use_container_width=True):
                                st.session_state.cart.pop(pid, None)
                                st.rerun()

                st.divider()
                channel = st.selectbox("Kênh bán hàng", ["Facebook", "Direct"])
                customer_name = st.text_input("Tên khách hàng (bỏ trống nếu khách vãng lai)")
                c_p, c_a = st.columns(2)
                customer_phone = c_p.text_input("Số điện thoại")
                customer_address = c_a.text_input("Địa chỉ giao hàng")

                c_d, c_s = st.columns(2)
                discount_amount = c_d.number_input("Giảm giá (VND)", min_value=0, step=1000, value=0)
                delivery_fee = c_s.number_input("Phí ship thu khách", min_value=0, step=1000, value=0)
                note = st.text_input("Ghi chú (ít tương ớt, giao sau 5h...)")

                grand_total = max(0, subtotal - int(discount_amount) + int(delivery_fee))
                st.markdown(
                    f"""
                    <div class="bill-total-box">
                        <span class="bill-total-label">TỔNG THU KHÁCH</span>
                        <span class="bill-total-value">{fmt_vnd(grand_total)}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if st.button("✅ Xác nhận đơn & Xuất kho", use_container_width=True):
                    if not selected_items:
                        st.error("Vui lòng chọn ít nhất 1 gói bánh xếp.")
                    else:
                        try:
                            with get_conn() as conn:
                                cur = conn.cursor()
                                cur.execute(
                                    """
                                    INSERT INTO orders (customer_name, customer_phone, customer_address, channel, discount_amount, delivery_fee, note)
                                    VALUES (?, ?, ?, ?, ?, ?, ?);
                                    """,
                                    (
                                        customer_name.strip() or None,
                                        customer_phone.strip() or None,
                                        customer_address.strip() or None,
                                        channel,
                                        int(discount_amount),
                                        int(delivery_fee),
                                        note.strip() or None,
                                    ),
                                )
                                order_id = cur.lastrowid

                                for item in selected_items:
                                    cur.execute(
                                        """
                                        INSERT INTO order_items (order_id, product_id, quantity, unit_price, unit_cost)
                                        VALUES (?, ?, ?, ?, ?);
                                        """,
                                        (order_id, item["pid"], item["qty"], item["price"], item["cost"]),
                                    )
                                    cur.execute(
                                        """
                                        INSERT INTO inventory_logs (product_id, log_type, quantity_change, order_id, note)
                                        VALUES (?, 'Sale', ?, ?, ?);
                                        """,
                                        (item["pid"], -item["qty"], order_id, f"Xuất bán đơn #{order_id}"),
                                    )
                                conn.commit()

                            st.session_state.cart = {}
                            st.toast(f"Đã tạo đơn #{order_id} ({fmt_vnd(grand_total)}) và trừ kho thành công!", icon="🥟")
                            st.rerun()
                        except sqlite3.IntegrityError as e:
                            st.error(f"Lỗi tạo đơn: {e}")

    st.markdown("### 📋 Danh sách đơn hàng gần đây")
    with get_conn() as conn:
        recent_orders = pd.read_sql_query(
            """
            SELECT
                o.order_id AS "Mã đơn",
                o.order_date AS "Ngày giờ",
                COALESCE(o.customer_name, 'Khách vãng lai') AS "Khách hàng",
                COALESCE(o.customer_phone, '') AS "SĐT",
                COALESCE(o.customer_address, '') AS "Địa chỉ",
                o.channel AS "Kênh",
                COALESCE(SUM(oi.quantity * oi.unit_price), 0) - o.discount_amount + o.delivery_fee AS "Tổng thu (VND)",
                o.status AS "Trạng thái"
            FROM orders o
            LEFT JOIN order_items oi ON o.order_id = oi.order_id
            GROUP BY o.order_id
            ORDER BY o.order_id DESC
            LIMIT 20;
            """,
            conn,
        )
    st.dataframe(recent_orders, use_container_width=True, hide_index=True)

# ==========================================================
# MỤC 2: NHẬP HÀNG & TỒN KHO
# ==========================================================
elif menu == "📦 Nhập hàng & Tồn kho":
    render_hero("Inventory Control", "Nhập Hàng & Quản Lý Tồn Kho", "Kiểm soát số gói Gyoza trong tủ đông và tự động cập nhật giá vốn bình quân.")
    products_df = load_products(active_only=False)

    if products_df.empty:
        st.warning("Chưa có sản phẩm nào. Hãy thêm sản phẩm ở mục **🥟 Sản phẩm & Chi phí** trước.")
    else:
        total_packs = int(products_df["current_stock"].sum())
        low_stock_cnt = int((products_df["current_stock"] <= products_df["reorder_level"]).sum())
        inv_value = int((products_df["current_stock"] * products_df["average_cost"]).sum())

        m1, m2, m3 = st.columns(3)
        m1.metric("Tổng tồn kho", f"{total_packs} gói")
        m2.metric("Giá trị tồn kho", fmt_vnd(inv_value))
        m3.metric("Vị bánh sắp hết", f"{low_stock_cnt} loại")

        st.markdown("### Tồn kho hiện tại")
        stock_view = products_df[
            ["sku", "product_name", "variant_name", "current_stock", "reorder_level", "average_cost", "selling_price"]
        ].copy()
        stock_view["Trạng thái"] = stock_view.apply(
            lambda r: "🔴 Sắp hết" if r["current_stock"] <= r["reorder_level"] else "🟢 Ổn định",
            axis=1,
        )
        stock_view.columns = [
            "SKU", "Tên SP", "Vị nhân", "Tồn (gói)", "Ngưỡng báo", "Giá vốn BQ", "Giá bán", "Trạng thái"
        ]
        st.dataframe(stock_view, use_container_width=True, hide_index=True)

        col1, col2 = st.columns(2)
        product_options = {
            f"{r['sku']} - {r['variant_name']} (Tồn: {int(r['current_stock'])})": int(r["product_id"])
            for _, r in products_df.iterrows()
        }

        with col1:
            st.markdown("### ➕ Nhập hàng mới")
            with st.form("purchase_form", clear_on_submit=True):
                selected_label = st.selectbox("Chọn vị bánh xếp", list(product_options.keys()))
                qty_in = st.number_input("Số gói nhập", min_value=1, step=1, value=10)
                unit_cost = st.number_input("Giá nhập / 1 gói (VND)", min_value=0, step=1000, value=0)
                purchase_note = st.text_input("Ghi chú (nhà cung cấp, lô hàng...)")
                if st.form_submit_button("Xác nhận nhập kho", use_container_width=True):
                    pid = product_options[selected_label]
                    row = products_df[products_df["product_id"] == pid].iloc[0]
                    old_stock = int(row["current_stock"])
                    old_avg_cost = int(row["average_cost"])

                    new_avg_cost = round(
                        (old_stock * old_avg_cost + qty_in * unit_cost) / (old_stock + qty_in)
                    )

                    with get_conn() as conn:
                        cur = conn.cursor()
                        cur.execute(
                            """
                            INSERT INTO inventory_logs (product_id, log_type, quantity_change, unit_cost, note)
                            VALUES (?, 'Purchase', ?, ?, ?);
                            """,
                            (pid, int(qty_in), int(unit_cost), purchase_note.strip() or "Nhập hàng"),
                        )
                        cur.execute(
                            "UPDATE products SET average_cost = ? WHERE product_id = ?;",
                            (int(new_avg_cost), pid),
                        )
                        conn.commit()
                    st.toast(f"Đã nhập {qty_in} gói! Giá vốn BQ mới: {fmt_vnd(new_avg_cost)}/gói", icon="📦")
                    st.rerun()

        with col2:
            st.markdown("### ⚠️ Hàng hỏng / Điều chỉnh")
            with st.form("adjust_form", clear_on_submit=True):
                adj_label = st.selectbox("Chọn vị bánh xếp ", list(product_options.keys()))
                adj_type = st.selectbox("Loại giao dịch", ["Waste (Hàng hỏng / Ăn thử)", "Adjustment (Điều chỉnh)"])
                adj_qty = st.number_input("Số gói thay đổi (âm để trừ, dương để cộng)", step=1, value=-1)
                adj_note = st.text_input("Lý do (bắt buộc)")
                if st.form_submit_button("Lưu biến động kho", use_container_width=True):
                    if adj_qty == 0 or not adj_note.strip():
                        st.error("Số lượng phải khác 0 và cần nhập lý do.")
                    else:
                        log_type = "Waste" if adj_type.startswith("Waste") else "Adjustment"
                        qty_val = -abs(int(adj_qty)) if log_type == "Waste" else int(adj_qty)
                        try:
                            with get_conn() as conn:
                                conn.execute(
                                    """
                                    INSERT INTO inventory_logs (product_id, log_type, quantity_change, note)
                                    VALUES (?, ?, ?, ?);
                                    """,
                                    (product_options[adj_label], log_type, qty_val, adj_note.strip()),
                                )
                                conn.commit()
                            st.toast("Đã ghi nhận biến động kho!", icon="✅")
                            st.rerun()
                        except sqlite3.IntegrityError as e:
                            st.error(f"Không thể xuất kho: {e}")

# ==========================================================
# MỤC 3: SẢN PHẨM & CHI PHÍ
# ==========================================================
elif menu == "🥟 Sản phẩm & Chi phí":
    render_hero("Menu & Expenses", "Danh Mục Sản Phẩm & Chi Phí", "Thêm vị Gyoza kèm hình ảnh bắt mắt và theo dõi các khoản chi phí vận hành.")
    tab1, tab2 = st.tabs(["🥟 Danh mục Bánh Xếp", "💸 Chi phí hoạt động"])

    with tab1:
        with st.form("add_product_form", clear_on_submit=True):
            st.markdown("#### Thêm vị bánh xếp mới")
            c1, c2, c3 = st.columns(3)
            sku = c1.text_input("Mã SKU (ví dụ: GYO-THIT)")
            product_name = c2.text_input("Tên sản phẩm", value="Gyoza (6 chiếc/gói)")
            variant_name = c3.text_input("Loại nhân / Hương vị (ví dụ: Nhân thịt)")
            c4, c5, c6 = st.columns([1, 1, 2])
            selling_price = c4.number_input("Giá bán (VND/gói)", min_value=0, step=1000, value=0)
            reorder_level = c5.number_input("Ngưỡng báo hết (gói)", min_value=0, step=1, value=5)
            image_url = c6.text_input("Link ảnh món ăn (bỏ trống để dùng ảnh Gyoza mặc định)")

            if st.form_submit_button("Thêm sản phẩm", use_container_width=True):
                if not sku.strip() or not variant_name.strip():
                    st.error("Vui lòng nhập đầy đủ Mã SKU và Loại nhân.")
                else:
                    try:
                        with get_conn() as conn:
                            conn.execute(
                                """
                                INSERT INTO products (sku, product_name, variant_name, selling_price, reorder_level, image_url)
                                VALUES (?, ?, ?, ?, ?, ?);
                                """,
                                (
                                    sku.strip().upper(),
                                    product_name.strip(),
                                    variant_name.strip(),
                                    int(selling_price),
                                    int(reorder_level),
                                    image_url.strip() or None,
                                ),
                            )
                            conn.commit()
                        st.toast(f"Đã thêm sản phẩm {sku.strip().upper()}!", icon="🥟")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("Mã SKU này đã tồn tại.")

        st.markdown("### Danh sách sản phẩm hiện có")
        prod_df = load_products(active_only=False)
        if prod_df.empty:
            st.info("Chưa có vị bánh xếp nào. Hãy thêm vị đầu tiên ở khung phía trên nhé!")
        else:
            prod_view = prod_df[
                ["sku", "product_name", "variant_name", "selling_price", "average_cost", "current_stock", "reorder_level", "is_active"]
            ].copy()
            prod_view["selling_price"] = prod_view["selling_price"].apply(fmt_vnd)
            prod_view["average_cost"] = prod_view["average_cost"].apply(fmt_vnd)
            prod_view["is_active"] = prod_view["is_active"].apply(lambda x: "🟢 Đang bán" if x == 1 else "⚪ Ngừng bán")
            prod_view.columns = [
                "Mã SKU", "Tên sản phẩm", "Loại nhân", "Giá bán", "Giá vốn BQ", "Tồn kho", "Ngưỡng báo", "Trạng thái"
            ]
            st.dataframe(prod_view, use_container_width=True, hide_index=True)

    with tab2:
        with st.form("add_expense_form", clear_on_submit=True):
            st.markdown("#### Ghi nhận chi phí (không gồm tiền nhập bánh)")
            c1, c2 = st.columns(2)
            category = c1.selectbox("Loại chi phí", ["Delivery (Trả shipper)", "Bao bì / Hộp túi", "Quảng cáo", "Khác"])
            amount = c2.number_input("Số tiền (VND)", min_value=1000, step=1000, value=10000)
            desc = st.text_input("Mô tả chi tiết")
            if st.form_submit_button("Lưu chi phí", use_container_width=True):
                with get_conn() as conn:
                    conn.execute(
                        "INSERT INTO expenses (category, amount, description) VALUES (?, ?, ?);",
                        (category, int(amount), desc.strip() or None),
                    )
                    conn.commit()
                st.toast("Đã lưu khoản chi phí!", icon="💸")
                st.rerun()

        st.markdown("### Lịch sử chi phí gần đây")
        with get_conn() as conn:
            exp_df = pd.read_sql_query(
                "SELECT expense_date AS 'Ngày giờ', category AS 'Loại', amount AS 'Số tiền', description AS 'Mô tả' FROM expenses ORDER BY expense_id DESC LIMIT 20;",
                conn,
            )
        st.dataframe(exp_df, use_container_width=True, hide_index=True)

# ==========================================================
# MỤC 4: BÁO CÁO LÃI / LỖ
# ==========================================================
elif menu == "📊 Báo cáo Lãi/Lỗ":
    render_hero("Business Analytics", "Báo Cáo Doanh Thu & Lãi Lỗ", "Theo dõi sức khỏe tài chính, hiệu quả kênh bán và vị Gyoza bán chạy nhất.")

    c1, c2 = st.columns(2)
    start_date = c1.date_input("Từ ngày", value=date.today() - timedelta(days=30))
    end_date = c2.date_input("Đến ngày", value=date.today())

    start_str = f"{start_date} 00:00:00"
    end_str = f"{end_date} 23:59:59"

    with get_conn() as conn:
        orders_df = pd.read_sql_query(
            """
            SELECT
                o.order_id,
                date(o.order_date) AS order_day,
                o.channel,
                o.discount_amount,
                o.delivery_fee,
                SUM(oi.quantity * oi.unit_price) AS gross_sales,
                SUM(oi.quantity * oi.unit_cost) AS cogs
            FROM orders o
            JOIN order_items oi ON o.order_id = oi.order_id
            WHERE o.status = 'Completed' AND o.order_date BETWEEN ? AND ?
            GROUP BY o.order_id;
            """,
            conn,
            params=(start_str, end_str),
        )

        exp_total_df = pd.read_sql_query(
            "SELECT COALESCE(SUM(amount), 0) AS total_exp FROM expenses WHERE expense_date BETWEEN ? AND ?;",
            conn,
            params=(start_str, end_str),
        )

        top_products = pd.read_sql_query(
            """
            SELECT
                p.variant_name AS "Vị bánh",
                SUM(oi.quantity) AS "Số gói bán",
                SUM(oi.quantity * oi.unit_price) AS "Doanh thu",
                SUM(oi.quantity * (oi.unit_price - oi.unit_cost)) AS "Lợi nhuận gộp"
            FROM order_items oi
            JOIN orders o ON oi.order_id = o.order_id
            JOIN products p ON oi.product_id = p.product_id
            WHERE o.status = 'Completed' AND o.order_date BETWEEN ? AND ?
            GROUP BY p.product_id
            ORDER BY "Số gói bán" DESC;
            """,
            conn,
            params=(start_str, end_str),
        )

    net_sales = (orders_df["gross_sales"].sum() - orders_df["discount_amount"].sum()) if not orders_df.empty else 0
    delivery_income = orders_df["delivery_fee"].sum() if not orders_df.empty else 0
    cogs = orders_df["cogs"].sum() if not orders_df.empty else 0
    gross_profit = net_sales - cogs
    total_expenses = int(exp_total_df["total_exp"].iloc[0])
    net_profit = gross_profit + delivery_income - total_expenses
    total_orders = len(orders_df)

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Doanh thu thuần", fmt_vnd(net_sales))
    k2.metric("Giá vốn (COGS)", fmt_vnd(cogs))
    k3.metric("Chi phí hoạt động", fmt_vnd(total_expenses))
    k4.metric("Lãi ròng (Net Profit)", fmt_vnd(net_profit))

    st.caption(f"Tổng số đơn hoàn thành: **{total_orders}** | Phí ship thu khách: **{fmt_vnd(delivery_income)}**")

    if not orders_df.empty:
        col_left, col_right = st.columns(2)
        with col_left:
            daily = orders_df.groupby("order_day", as_index=False)["gross_sales"].sum()
            fig_day = px.bar(
                daily,
                x="order_day",
                y="gross_sales",
                title="Doanh thu theo ngày",
                color_discrete_sequence=["#B83B2A"],
            )
            fig_day.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_day, use_container_width=True)
        with col_right:
            by_channel = orders_df.groupby("channel", as_index=False)["gross_sales"].sum()
            fig_ch = px.pie(
                by_channel,
                names="channel",
                values="gross_sales",
                title="Tỷ trọng theo kênh bán",
                color_discrete_sequence=["#B83B2A", "#D4A359", "#3E5C48"],
                hole=0.45,
            )
            fig_ch.update_layout(paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_ch, use_container_width=True)

        st.markdown("### 🏆 Hiệu quả theo từng vị bánh xếp")
        st.dataframe(top_products, use_container_width=True, hide_index=True) # ==========================================================
        # KHUNG RÚT RA NHẬN XÉT TỰ ĐỘNG (BUSINESS INSIGHTS)
        # ==========================================================
        st.divider()
        st.markdown("### 💡 Nhận xét & Khuyến nghị (Business Insights)")

        insights = []
        aov = net_sales / total_orders if total_orders > 0 else 0
        gross_margin = (gross_profit / net_sales * 100) if net_sales > 0 else 0
        exp_ratio = (total_expenses / net_sales * 100) if net_sales > 0 else 0

        # 1. Phân tích biên lợi nhuận & chi phí
        insights.append(
            f"**Giá trị đơn trung bình (AOV):** Đạt **{fmt_vnd(aov)}/đơn** với biên lợi nhuận gộp **{gross_margin:.1f}%**."
        )
        if exp_ratio > 25:
            insights.append(
                f"**Cảnh báo chi phí:** Chi phí hoạt động đang chiếm **{exp_ratio:.1f}%** doanh thu thuần (cao hơn ngưỡng 25%). Cần rà soát lại phí ship bù lỗ hoặc chi phí bao bì."
            )
        else:
            insights.append(
                f"**Kiểm soát chi phí tốt:** Chi phí hoạt động chỉ chiếm **{exp_ratio:.1f}%** doanh thu thuần."
            )

        # 2. Sản phẩm bán chạy nhất & lãi nhất
        if not top_products.empty:
            best_seller = top_products.iloc[0]
            best_profit = top_products.sort_values("Lợi nhuận gộp", ascending=False).iloc[0]
            insights.append(
                f"**Sản phẩm chủ lực:** Vị **{best_seller['Vị bánh']}** bán chạy nhất (**{int(best_seller['Số gói bán'])} gói**); "
                f"vị **{best_profit['Vị bánh']}** mang lại lợi nhuận gộp cao nhất (**{fmt_vnd(best_profit['Lợi nhuận gộp'])}**)."
            )

        # 3. Kênh bán hiệu quả nhất
        if not by_channel.empty:
            top_ch = by_channel.sort_values("gross_sales", ascending=False).iloc[0]
            ch_share = (top_ch["gross_sales"] / orders_df["gross_sales"].sum()) * 100
            insights.append(
                f"**Kênh bán chủ đạo:** Kênh **{top_ch['channel']}** đóng góp **{ch_share:.1f}%** tổng doanh thu."
            )

        # 4. Tỷ lệ khách quay lại (dựa trên SĐT)
        with get_conn() as conn:
            cust_stats = pd.read_sql_query(
                """
                SELECT customer_phone, COUNT(*) AS order_cnt
                FROM orders
                WHERE status = 'Completed'
                  AND customer_phone IS NOT NULL
                  AND trim(customer_phone) != ''
                  AND order_date BETWEEN ? AND ?
                GROUP BY customer_phone;
                """,
                conn,
                params=(start_str, end_str),
            )
        if not cust_stats.empty:
            total_cust = len(cust_stats)
            repeat_cust = int((cust_stats["order_cnt"] >= 2).sum())
            repeat_rate = (repeat_cust / total_cust) * 100
            insights.append(
                f"**Khách hàng quay lại:** Có **{repeat_cust}/{total_cust}** khách lưu SĐT mua từ 2 lần trở lên (**{repeat_rate:.1f}%**)."
            )

        # Hiển thị khung nhận xét
        with st.container(border=True):
            for text in insights:
                st.markdown(f"- {text}")
    else:
        st.info("Chưa có đơn hàng nào trong khoảng thời gian đã chọn.")