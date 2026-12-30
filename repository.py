
import logging
import sqlite3

log = logging.getLogger("shop.repository")
DB_PATH = "shop.db"


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with connect() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS orders (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   email TEXT NOT NULL,
                   quantity INTEGER NOT NULL,
                   total INTEGER NOT NULL)"""
        )


def insert_order(email: str, quantity: int, total: int) -> int:
    log.debug("insert order quantity=%s total=%s", quantity, total)
    with connect() as conn:
        cur = conn.execute(
            "INSERT INTO orders (email, quantity, total) VALUES (?, ?, ?)",
            (email, quantity,total),
        )
    log.info("order saved order_id=%s", cur.lastrowid)
    return cur.lastrowid


def get_order(order_id: int):
    with connect() as conn:
        row = conn.execute(
            "SELECT id, quantity, total FROM orders WHERE id = ?", (order_id,)
        ).fetchone()
    if row is None:
        log.warning("order not found order_id=%s", order_id)
        return None
    log.debug("read order order_id=%s quantity=%s total=%s",
              row["id"], row["quantity"], row["total"])
    return dict(row)