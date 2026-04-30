@echo off
REM Script de lancement principal - Image Enhancer

echo ==========================================
echo Image Enhancer - Launcher
echo ==========================================
echo.

REM Check if Docker is available
docker --version >nul 2>&1
if not errorlevel 1 (
    echo [INFO] Docker est installe
    docker info >nul 2>&1
    if not errorlevel 1 (
        echo [INFO] Docker daemon est actif
        echo.
        echo [CHOIX] Comment voulez-vous lancer le projet ?
        echo   1. Docker (Recommande - stable)
        echo   2. Python Local
        echo.
        set /p choice="Votre choix (1 ou 2): "

        if "%choice%"=="1" (
            echo.
            echo [INFO] Lancement avec Docker...
            call docker-run.bat
            goto :end
        )
    )
)

REM Fallback to Python
echo [INFO] Lancement avec Python local...
echo.

REM Check if venv exists
if not exist "venv\Scripts\activate.bat" (
    echo [WARNING] Environnement virtuel non trouve
    echo [INFO] Creation de l'environnement...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Impossible de creer l'environnement virtuel
        echo [INFO] Veuillez installer Python 3.11+
        pause
        exit /b 1
    )

    echo [INFO] Installation des dependances...
    call venv\Scripts\activate.bat
    pip install --upgrade pip
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Erreur lors de l'installation des dependances
        pause
        exit /b 1
    )
)

REM Activate venv and run
call venv\Scripts\activate.bat

REM Check dependencies
echo [INFO] Verification des dependances...
python scripts\test_environment.py
if errorlevel 1 (
    echo.
    echo [ERROR] Environnement non valide. Installation des dependances...
    pip install -r requirements.txt
)

echo.
echo [INFO] Lancement du projet...
python main.py

:end
echo.
pause
