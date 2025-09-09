import sqlite3
import pandas as pd


conn = sqlite3.connect("ventes.db")
cursor = conn.cursor()


df_produits = pd.read_csv("data/produits.csv")
for _, row in df_produits.iterrows():
    cursor.execute("""
        INSERT OR IGNORE INTO products (id, name, price, stock)
        VALUES (?, ?, ?, ?)
    """, (
        row["ID Référence produit"],
        row["Nom"],
        float(row["Prix"]),
        int(row["Stock"])
    ))


df_magasins = pd.read_csv("data/magasins.csv")
for _, row in df_magasins.iterrows():
    cursor.execute("""
        INSERT OR IGNORE INTO stores (id, city, employees)
        VALUES (?, ?, ?)
    """, (
        int(row["ID Magasin"]),
        row["Ville"],
        int(row["Nombre de salariés"])
    ))


df_ventes = pd.read_csv("data/ventes.csv")
for _, row in df_ventes.iterrows():

    cursor.execute("""
        SELECT COUNT(*) FROM sales
        WHERE date = ? AND product_id = ? AND store_id = ?
    """, (
        row["Date"],
        row["ID Référence produit"],
        int(row["ID Magasin"])
    ))
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO sales (date, product_id, store_id, quantity)
            VALUES (?, ?, ?, ?)
        """, (
            row["Date"],
            row["ID Référence produit"],
            int(row["ID Magasin"]),
            int(row["Quantité"])
        ))


conn.commit()
conn.close()

print("Données importées avec succès dans ventes.db")
