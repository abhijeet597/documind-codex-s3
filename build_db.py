"""Creates support.db with five sample orders."""
import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("support.db")

ROWS = [
    ("ORD-1001", "Asha Rao", "Wireless headphones", "shipped", "2026-12-01", 0),
    ("ORD-1002", "Ben Lim", "Desk lamp", "processing", "2026-12-03", 0),
    ("ORD-1003", "Carla Diaz", "Fitness watch", "delivered", "2026-12-04", 0),
    ("ORD-1004", "Dev Patel", "Phone case", "delivered", "2026-09-12", 1),
    ("ORD-1005", "Elif Kaya", "Travel backpack", "shipped", "2026-12-08", 0),
]


def build():
    """Create the orders table again from the sample rows."""
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS orders")
    con.execute(
        "CREATE TABLE orders (order_id TEXT PRIMARY KEY, customer TEXT, "
        "product TEXT, status TEXT, placed TEXT, archived INTEGER)"
    )
    con.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?)", ROWS)
    con.commit()
    con.close()


if __name__ == "__main__":
    build()
    print(f"Built {DB.name} with {len(ROWS)} orders")
