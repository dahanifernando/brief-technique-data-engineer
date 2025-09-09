# Image de base : Python officiel
FROM python:3.11-slim

# Répertoire de travail dans le conteneur
WORKDIR /app

# Copier les fichiers nécessaires dans le conteneur
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier tout le reste du projet (scripts + data + db)
COPY . .

# Commande exécutée par défaut
CMD ["python", "analyze_data.py"]
