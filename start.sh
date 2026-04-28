#!/bin/bash
# Launcher pour Image Enhancer - Linux/Mac

echo "============================================"
echo "   IMAGE ENHANCER - Launcher"
echo "============================================"
echo ""
echo "Choisissez le mode :"
echo "1. Interface Graphique (GUI) - Recommandé"
echo "2. Ligne de commande (CLI)"
echo ""

read -p "Votre choix (1 ou 2) : " choice

if [ "$choice" == "1" ]; then
    echo ""
    echo "Lancement de l'interface graphique..."
    python3 gui.py
elif [ "$choice" == "2" ]; then
    echo ""
    echo "Lancement en mode ligne de commande..."
    python3 main.py
else
    echo "Choix invalide. Lancement en mode GUI par défaut..."
    python3 gui.py
fi
