#!/bin/bash

# Script de lancement principal - Image Enhancer

echo "=========================================="
echo "Image Enhancer - Launcher"
echo "=========================================="
echo ""

# Check if Docker is available
if command -v docker &> /dev/null; then
    if docker info &> /dev/null; then
        echo "[INFO] Docker est disponible et actif"
        echo ""
        echo "[CHOIX] Comment voulez-vous lancer le projet ?"
        echo "  1. Docker (Recommandé - stable)"
        echo "  2. Python Local"
        echo ""
        read -p "Votre choix (1 ou 2): " choice

        if [ "$choice" = "1" ]; then
            echo ""
            echo "[INFO] Lancement avec Docker..."
            ./docker-run.sh
            exit 0
        fi
    fi
fi

# Fallback to Python
echo "[INFO] Lancement avec Python local..."
echo ""

# Check if venv exists
if [ ! -f "venv/bin/activate" ]; then
    echo "[WARNING] Environnement virtuel non trouvé"
    echo "[INFO] Création de l'environnement..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Impossible de créer l'environnement virtuel"
        echo "[INFO] Veuillez installer Python 3.11+"
        exit 1
    fi

    echo "[INFO] Installation des dépendances..."
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "[ERROR] Erreur lors de l'installation des dépendances"
        exit 1
    fi
fi

# Activate venv and run
source venv/bin/activate

# Check dependencies
echo "[INFO] Vérification des dépendances..."
python scripts/test_environment.py
if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] Environnement non valide. Installation des dépendances..."
    pip install -r requirements.txt
fi

echo ""
echo "[INFO] Lancement du projet..."
python main.py
