import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


conn = sqlite3.connect("ventes.db")
cursor = conn.cursor()


cursor.execute("""
    SELECT SUM(s.quantity * p.price) AS total_revenue
    FROM sales s
    JOIN products p ON s.product_id = p.id
""")
total_revenue = cursor.fetchone()[0]
print("Chiffre d'affaires total :", round(total_revenue, 2), "€")

cursor.execute("""
    SELECT p.name, SUM(s.quantity * p.price) AS revenue
    FROM sales s
    JOIN products p ON s.product_id = p.id
    GROUP BY p.name
    ORDER BY revenue DESC
""")
ventes_par_produit = cursor.fetchall()
print("Ventes par produit :")
for nom, ca in ventes_par_produit:
    print(f" - {nom} : {round(ca, 2)} €")

df_produit = pd.DataFrame(ventes_par_produit, columns=["Produit", "Chiffre d'affaires"])
plt.figure(figsize=(8, 5))
plt.bar(df_produit["Produit"], df_produit["Chiffre d'affaires"])
plt.title("Chiffre d'affaires par produit")
plt.xlabel("Produit")
plt.ylabel("Chiffre d'affaires (€)")
plt.tight_layout()
plt.savefig("output/viz_ca_par_produit.png")
plt.close()


cursor.execute("""
    SELECT st.city, SUM(s.quantity * p.price) AS revenue
    FROM sales s
    JOIN stores st ON s.store_id = st.id
    JOIN products p ON s.product_id = p.id
    GROUP BY st.city
    ORDER BY revenue DESC
""")
ventes_par_ville = cursor.fetchall()
print("Ventes par ville :")
for ville, ca in ventes_par_ville:
    print(f" - {ville} : {round(ca, 2)} €")

df_ville = pd.DataFrame(ventes_par_ville, columns=["Ville", "Chiffre d'affaires"])
plt.figure(figsize=(8, 5))
plt.bar(df_ville["Ville"], df_ville["Chiffre d'affaires"])
plt.title("Chiffre d'affaires par ville")
plt.xlabel("Ville")
plt.ylabel("Chiffre d'affaires (€)")
plt.tight_layout()
plt.savefig("output/viz_ca_par_ville.png")
plt.close()

conn.close()
