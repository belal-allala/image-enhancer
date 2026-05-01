# Image de base avec Python 3.11 (plus stable que 3.13/3.14 pour basicsr)
FROM python:3.11-slim

# Métadonnées
LABEL maintainer="youcode"
LABEL description="Image Enhancer with AI - GFPGAN & Real-ESRGAN"

# Variables d'environnement
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    DEBIAN_FRONTEND=noninteractive \
    PYTHONPATH=/app \
    TORCH_HOME=/app/.cache/torch

# Répertoire de travail
WORKDIR /app

# Installation des dépendances système
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender1 \
    libxrender-dev \
    libgomp1 \
    git \
    wget \
    build-essential \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Copie des fichiers de dépendances
COPY requirements.txt .

# Installation de pip avec wheels
RUN pip install --upgrade pip setuptools wheel

# Installation des dépendances de base
RUN pip install --no-cache-dir opencv-python-headless "numpy<2.0.0" tqdm Pillow

# Installation de PyTorch (version CPU stable)
RUN pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu

# Installation de basicsr avec patch pour le bug __version__
RUN git clone --depth 1 https://github.com/XPixelGroup/BasicSR.git /tmp/basicsr && \
    cd /tmp/basicsr && \
    mkdir -p basicsr && \
    echo "__version__ = '1.4.2'" > basicsr/version.py && \
    pip install --no-cache-dir . && \
    cd / && rm -rf /tmp/basicsr

# Installation des autres dépendances AI
RUN pip install --no-cache-dir gfpgan realesrgan facexlib

# Copie du projet
COPY . .

# Création des répertoires nécessaires
RUN mkdir -p weights input output logs

# Permissions pour les volumes
RUN chmod +x /app 2>/dev/null || true

# Point de montage pour les volumes
VOLUME ["/app/input", "/app/output", "/app/weights", "/app/logs"]

# Port exposé (pour interface web future)
EXPOSE 8501

# Commande par défaut
CMD ["python", "main.py"]
