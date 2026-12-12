import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "gyoza.db"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"


def init_database() -> None:
    if not SCHEMA_PATH.exists():
        raise FileNotFoundError(f"Không tìm thấy file: {SCHEMA_PATH}")

    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.executescript(schema_sql)
        conn.commit()

        # Kiểm tra nhanh các bảng vừa tạo
        cursor = conn.cursor()
        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type = 'table' AND name NOT LIKE 'sqlite_%'
            ORDER BY name;
        """)
        tables = [row[0] for row in cursor.fetchall()]

    print(f"Tạo database thành công tại: {DB_PATH}")
    print(f"Danh sách {len(tables)} bảng: {tables}")


if __name__ == "__main__":
    init_database()