@echo off
REM Script de build Docker pour Image Enhancer

echo ==========================================
echo Docker Build - Image Enhancer
echo ==========================================

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker n'est pas installé. Veuillez installer Docker d'abord.
    pause
    exit /b 1
)

echo [INFO] Construction de l'image Docker...
echo.

REM Build the image
docker build -t image-enhancer:latest .

if errorlevel 1 (
    echo.
    echo [ERROR] Build echoue!
    pause
    exit /b 1
) else (
    echo.
    echo [SUCCESS] Build reussi! L'image 'image-enhancer:latest' est prete.
    echo.
    echo Commandes disponibles :
    echo   - docker-run.bat             : Lancer le conteneur
    echo   - docker-compose up          : Lancer avec docker-compose
    echo   - docker run -it image-enhancer : Lancer directement
    echo.
)

pause
