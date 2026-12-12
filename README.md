# 🥟 Gyoza House – POS & Business Management System

Hệ thống quản lý bán hàng (POS), kiểm soát tồn kho và phân tích tài chính được xây dựng để phục vụ trực tiếp hoạt động kinh doanh bánh xếp Gyoza thực tế, thay thế việc ghi chép đơn hàng và tính lãi/lỗ thủ công.

---

## 🎯 Mục tiêu dự án
* **Vận hành thực tế:** Lên đơn nhanh theo giao diện POS trực quan, tự động trừ tồn kho, cảnh báo sắp hết hàng và ghi nhận chi phí vận hành.
* **Kế toán & Dữ liệu chuẩn xác:** Tự động tính **Giá vốn bình quân gia quyền (Weighted Average Cost - WAC)** khi nhập lô mới và đóng băng giá vốn tại thời điểm bán để tính lãi ròng chính xác.
* **Hỗ trợ ra quyết định (Data-Driven):** Tổng hợp báo cáo Lãi/Lỗ (P&L) và tự động rút ra các **Business Insights** theo khoảng thời gian lọc.

---

## ✨ Tính năng chính

1. **🛒 Quầy bán hàng (POS – Phong cách Việt - Nhật Fusion)**
   * Hiển thị thực đơn dạng thẻ món ăn kèm hình ảnh, giá bán và trạng thái tồn kho.
   * Thao tác chọn món nhanh bằng nút `+` / `−`, tính tổng tiền hóa đơn theo thời gian thực (giảm giá, phí ship) và tự động trừ kho khi xác nhận đơn.
2. **📦 Nhập hàng & Quản lý tồn kho**
   * Theo dõi tổng số gói tồn kho, giá trị tồn kho và cảnh báo các vị bánh sắp hết.
   * Tự động tính lại **Giá vốn bình quân (WAC)** mỗi khi nhập lô hàng mới.
   * Ghi nhận hàng hỏng/ăn thử (`Waste`) hoặc điều chỉnh kiểm kê (`Adjustment`).
3. **🥟 Danh mục sản phẩm & Chi phí**
   * Quản lý danh mục các vị Gyoza (SKU, giá bán, ngưỡng báo hết hàng, ảnh sản phẩm).
   * Ghi nhận các khoản chi phí vận hành (phí ship, bao bì, quảng cáo...).
4. **📊 Báo cáo Lãi/Lỗ & Business Insights tự động**
   * Theo dõi 4 chỉ số cốt lõi: **Doanh thu thuần (Net Sales)**, **Giá vốn (COGS)**, **Chi phí hoạt động**, và **Lãi ròng (Net Profit)**.
   * Biểu đồ trực quan doanh thu theo ngày và tỷ trọng kênh bán (`Facebook` vs. `Direct`).
   * Module tự động rút ra nhận xét kinh doanh: **Giá trị đơn trung bình (AOV)**, **Biên lợi nhuận gộp**, **Tỷ trọng chi phí**, **Sản phẩm chủ lực** và **Tỷ lệ khách hàng quay lại (Repeat Customer Rate)**.

---

## 🛠️ Công nghệ sử dụng
* **Ngôn ngữ & Xử lý dữ liệu:** Python, Pandas
* **Cơ sở dữ liệu:** SQLite, SQL (Foreign Keys, `CHECK` Constraints, `Trigger` chống xuất âm kho)
* **Giao diện & Trực quan hóa:** Streamlit, Plotly, HTML/CSS tùy chỉnh

---

## 🗄️ Kiến trúc Cơ sở dữ liệu (5 bảng cốt lõi)
* `products`: Thông tin sản phẩm, SKU, giá bán, giá vốn bình quân (WAC), ngưỡng cảnh báo tồn.
* `orders`: Thông tin đơn hàng, khách hàng, kênh bán, giảm giá, phí ship.
* `order_items`: Chi tiết từng vị bánh trong đơn, lưu cố định `unit_price` và `unit_cost` tại thời điểm bán.
* `inventory_logs`: Lịch sử xuất/nhập/hỏng (`Purchase`, `Sale`, `Waste`, `Adjustment`) tích hợp `Trigger` chặn tồn kho âm.
* `expenses`: Lịch sử chi phí vận hành ngoài tiền nhập hàng.

---

## 📁 Cấu trúc thư mục
```text
Gyoza-Business-Management/
├── .streamlit/
│   └── config.toml        # Cấu hình bảng màu giao diện Việt - Nhật
├── app.py                 # Ứng dụng chính (POS, Tồn kho, Báo cáo & Insights)
├── init_db.py             # Script khởi tạo CSDL SQLite, ràng buộc và Trigger
├── requirements.txt       # Danh sách thư viện cần thiết
└── .gitignore             # Loại trừ môi trường ảo (.venv) và file dữ liệu thật (gyoza.db)
