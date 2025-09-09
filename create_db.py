import sqlite3

conn = sqlite3.connect("ventes.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id TEXT PRIMARY KEY,
    name TEXT,
    price REAL,
    stock INTEGER
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS stores (
    id INTEGER PRIMARY KEY,
    city TEXT,
    employees INTEGER
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    product_id TEXT,
    store_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(product_id) REFERENCES products(id),
    FOREIGN KEY(store_id) REFERENCES stores(id)
);
""")

conn.commit()
conn.close()

print("Base de données créée avec succès.")
