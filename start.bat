@echo off
REM Launcher pour Image Enhancer - Windows
REM Permet de choisir entre GUI et CLI

echo ============================================
echo    IMAGE ENHANCER - Launcher
echo ============================================
echo.
echo Choisissez le mode :
echo 1. Interface Graphique (GUI) - Recommande
echo 2. Ligne de commande (CLI)
echo.

set /p choice="Votre choix (1 ou 2) : "

if "%choice%"=="1" (
    echo.
    echo Lancement de l'interface graphique...
    python gui.py
) else if "%choice%"=="2" (
    echo.
    echo Lancement en mode ligne de commande...
    python main.py
) else (
    echo Choix invalide. Lancement en mode GUI par defaut...
    python gui.py
)

pause
