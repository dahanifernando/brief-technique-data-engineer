import sqlite3

conn = sqlite3.connect("ventes.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM products")
print("Nombre de produits :", cursor.fetchone()[0])

cursor.execute("SELECT COUNT(*) FROM stores")
print("Nombre de magasins :", cursor.fetchone()[0])

cursor.execute("SELECT COUNT(*) FROM sales")
print("Nombre de ventes :", cursor.fetchone()[0])

conn.close()