"""Creates business.db with deterministic sample data.

Run with: uv run python setup_database.py

Idempotent — deletes existing business.db before recreating, so re-running
always produces the same data.
"""

import os, sqlite3, random
from datetime import date, timedelta

DB_PATH = os.path.abspath("business.db")
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
print("Creating SQLite database at:", DB_PATH)

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.executescript("""
CREATE TABLE customers (
    customer_id   INTEGER PRIMARY KEY,
    name          TEXT NOT NULL,
    country       TEXT NOT NULL,
    signup_date   DATE NOT NULL
);
CREATE TABLE products (
    product_id    INTEGER PRIMARY KEY,
    name          TEXT NOT NULL,
    category      TEXT NOT NULL,
    unit_price    REAL NOT NULL
);
CREATE TABLE orders (
    order_id      INTEGER PRIMARY KEY,
    customer_id   INTEGER NOT NULL REFERENCES customers(customer_id),
    order_date    DATE NOT NULL
);
CREATE TABLE order_items (
    order_id      INTEGER NOT NULL REFERENCES orders(order_id),
    product_id    INTEGER NOT NULL REFERENCES products(product_id),
    quantity      INTEGER NOT NULL,
    PRIMARY KEY (order_id, product_id)
);
""")
con.commit()

random.seed(42)
countries = ["USA","Canada","UK","Germany","India","Australia","Brazil","Japan"]
categories = {
    "Electronics":    [("Wireless Headphones",89.0),("Smart Watch",249.0),
                       ("USB-C Hub",39.0),("Mechanical Keyboard",129.0)],
    "Books":          [("Designing Data-Intensive Apps",45.0),
                       ("Deep Learning",60.0),("The Mythical Man-Month",25.0)],
    "Home & Kitchen": [("Espresso Machine",320.0),("Stand Mixer",280.0),
                       ("Chef's Knife",75.0)],
    "Apparel":        [("Hoodie",55.0),("Running Shoes",110.0),("Cotton T-Shirt",22.0)],
}

customers = []
for cid in range(1, 121):
    days_ago = random.randint(30, 720)
    signup = (date.today() - timedelta(days=days_ago)).isoformat()
    customers.append((cid, f"Customer_{cid:03d}", random.choice(countries), signup))
cur.executemany("INSERT INTO customers VALUES (?,?,?,?)", customers)

products, pid = [], 1
for cat, items in categories.items():
    for pname, price in items:
        products.append((pid, pname, cat, price)); pid += 1
cur.executemany("INSERT INTO products VALUES (?,?,?,?)", products)

orders, items, oid = [], [], 1
for cid, *_ in customers:
    n_orders = random.choices([1,2,3,4,5,6], weights=[20,25,20,15,12,8])[0]
    for _ in range(n_orders):
        days_ago = random.randint(1, 700)
        orders.append((oid, cid, (date.today() - timedelta(days=days_ago)).isoformat()))
        for p in random.sample(products, random.randint(1, 4)):
            items.append((oid, p[0], random.randint(1, 3)))
        oid += 1
cur.executemany("INSERT INTO orders VALUES (?,?,?)", orders)
cur.executemany("INSERT INTO order_items VALUES (?,?,?)", items)
con.commit()

print(f"Inserted: {len(customers)} customers, {len(products)} products, "
      f"{len(orders)} orders, {len(items)} order_items")

print()
print("Revenue by category (golden):")
for row in cur.execute("""
    SELECT p.category, ROUND(SUM(oi.quantity * p.unit_price), 2)
    FROM order_items oi JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.category ORDER BY 2 DESC
""").fetchall():
    print(f"  {row[0]:18s} ${row[1]}")

con.close()
print()
print("Done. Run agent.py next.")