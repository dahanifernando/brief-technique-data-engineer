# Projet - Analyse des Ventes d'une PME

Projet réalisé dans le cadre d'un brief technique à Simplon - Data Engineer.

## Objectif

Mettre en place une architecture conteneurisée pour :
- Créer une base de données SQLite à partir de fichiers CSV.
- Importer et stocker les données (produits, magasins, ventes).
- Analyser les ventes avec des requêtes SQL.
- Générer deux visualisations (chiffre d'affaires par produit et par ville).

---

## Architecture

Architecture à **2 services logiques** :
- `script-runner` : un conteneur Python qui exécute les scripts (`create_db.py`, `import_data.py`, `analyze_data.py`).
- `sqlite` : stockage local via un fichier `ventes.db`, monté dans le conteneur via volume Docker.

---

## Prérequis

- Docker installé : [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)
- `docker compose` disponible (intégré à Docker Desktop ou installé via CLI)

---

## Lancer le projet

Dans le terminal, à la racine du projet :

docker compose up --build
