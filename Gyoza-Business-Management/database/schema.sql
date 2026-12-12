PRAGMA foreign_keys = ON;

-- 1. Bảng sản phẩm (Mỗi vị bánh xếp là 1 SKU riêng, mặc định 6 chiếc/gói)
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku TEXT NOT NULL UNIQUE,
    product_name TEXT NOT NULL,
    variant_name TEXT NOT NULL,
    units_per_pack INTEGER NOT NULL DEFAULT 6 CHECK (units_per_pack > 0),
    selling_price INTEGER NOT NULL CHECK (selling_price >= 0),
    average_cost INTEGER NOT NULL DEFAULT 0 CHECK (average_cost >= 0),
    reorder_level INTEGER NOT NULL DEFAULT 5 CHECK (reorder_level >= 0),
    is_active INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1)),
    created_at TEXT NOT NULL DEFAULT (datetime('now', '+7 hours'))
);

-- 2. Bảng đơn hàng (Đã tích hợp Tên, SĐT, Địa chỉ khách hàng và Kênh bán)
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_date TEXT NOT NULL DEFAULT (datetime('now', '+7 hours')),
    customer_name TEXT,
    customer_phone TEXT,
    customer_address TEXT,
    channel TEXT NOT NULL DEFAULT 'Direct' CHECK (channel IN ('Facebook', 'Direct')),
    status TEXT NOT NULL DEFAULT 'Completed' CHECK (status IN ('Completed', 'Cancelled')),
    discount_amount INTEGER NOT NULL DEFAULT 0 CHECK (discount_amount >= 0),
    delivery_fee INTEGER NOT NULL DEFAULT 0 CHECK (delivery_fee >= 0),
    note TEXT
);

-- 3. Bảng chi tiết đơn hàng (Lưu giá bán và giá vốn tại thời điểm bán)
CREATE TABLE IF NOT EXISTS order_items (
    order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price INTEGER NOT NULL CHECK (unit_price >= 0),
    unit_cost INTEGER NOT NULL CHECK (unit_cost >= 0),
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE RESTRICT
);

-- 4. Bảng sổ kho (Nhập hàng +, Bán hàng -, Hỏng/ăn thử -, Điều chỉnh)
CREATE TABLE IF NOT EXISTS inventory_logs (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    log_type TEXT NOT NULL CHECK (log_type IN ('Purchase', 'Sale', 'Waste', 'Adjustment')),
    quantity_change INTEGER NOT NULL CHECK (quantity_change != 0),
    unit_cost INTEGER DEFAULT NULL CHECK (unit_cost IS NULL OR unit_cost >= 0),
    order_id INTEGER DEFAULT NULL,
    log_date TEXT NOT NULL DEFAULT (datetime('now', '+7 hours')),
    note TEXT,
    FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE RESTRICT,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE SET NULL
);

-- 5. Bảng chi phí hoạt động (Phí ship trả shipper, hộp/túi, quảng cáo...)
CREATE TABLE IF NOT EXISTS expenses (
    expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
    expense_date TEXT NOT NULL DEFAULT (datetime('now', '+7 hours')),
    category TEXT NOT NULL CHECK (trim(category) != ''),
    amount INTEGER NOT NULL CHECK (amount > 0),
    description TEXT
);

-- Trigger tự động chặn xuất kho nếu vượt quá số gói hiện có
CREATE TRIGGER IF NOT EXISTS trg_prevent_negative_stock
BEFORE INSERT ON inventory_logs
FOR EACH ROW
WHEN NEW.quantity_change < 0
BEGIN
    SELECT CASE
        WHEN (
            SELECT COALESCE(SUM(quantity_change), 0)
            FROM inventory_logs
            WHERE product_id = NEW.product_id
        ) + NEW.quantity_change < 0
        THEN RAISE(ABORT, 'Không đủ hàng tồn kho để xuất!')
    END;
END;