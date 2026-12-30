import sqlite3

DB_PATH = "orders.db"

def init_db():
    # تفتح الملف ولومو موجود بتم انشاؤه تلقايئا
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                product TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                address TEXT NOT NULL,
                order_type TEXT DEFAULT 'عادي',
                status TEXT DEFAULT 'جديد',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit() #امر حفظ التغييرات بالملف
    finally:
        conn.close()   

def add_order(customer_name, product, quantity, address, order_type="عادي"):
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.execute(
            """
            INSERT INTO orders (customer_name, product, quantity, address, order_type)
            VALUES (?, ?, ?, ?, ?)
            """,
            (customer_name, product, quantity, address, order_type),)
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()    

def get_orders():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()

def update_order_status(order_id, new_status):
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.execute(
            "UPDATE orders SET status = ? WHERE id = ?",
            (new_status, order_id),
        )
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()







