FROM python:3.10-slim

# Installer les dépendances système
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Définir le répertoire de travail
WORKDIR /app

# Copier les fichiers nécessaires
COPY requirements.txt .
COPY modules/ ./modules/
COPY config.py .
COPY main.py .
COPY gui.py .

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Créer les dossiers nécessaires
RUN mkdir -p /app/weights /app/input /app/output

# Volume pour les données
VOLUME ["/app/input", "/app/output", "/app/weights"]

# Commande par défaut
CMD ["python", "gui.py"]
