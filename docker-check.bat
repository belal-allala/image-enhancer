@echo off
REM Script de diagnostic Docker

echo ==========================================
echo Docker Diagnostic - Image Enhancer
echo ==========================================
echo.

REM Check if Docker Desktop is running
echo [1/5] Verification Docker Desktop...
docker --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker n'est pas installe
    goto :end
) else (
    echo [OK] Docker est installe
    docker --version
)

echo.
echo [2/5] Verification daemon Docker...
docker info >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker daemon ne tourne pas
    echo [ACTION] Demarrez Docker Desktop depuis le menu Demarrer
    goto :end
) else (
    echo [OK] Docker daemon est actif
)

echo.
echo [3/5] Verification de l'image...
docker images | findstr "image-enhancer"
if errorlevel 1 (
    echo [INFO] Image 'image-enhancer' non trouvee
    echo [ACTION] Lancez 'docker-build.bat' pour creer l'image
) else (
    echo [OK] Image 'image-enhancer' presente
)

echo.
echo [4/5] Conteneurs actifs...
docker ps -a | findstr "image-enhancer"
if errorlevel 1 (
    echo [INFO] Aucun conteneur image-enhancer
) else (
    echo [OK] Conteneurs presentes
)

echo.
echo [5/5] Volumes Docker...
docker volume ls

echo.
echo ==========================================
echo Resume:
echo   - Docker: OK
echo   - Daemon: OK
echo   - Projet: %cd%
echo.
echo Dossiers locaux:
if exist "input" echo   [OK] input\
if exist "output" echo   [OK] output\
if exist "weights" echo   [OK] weights\
if exist "logs" echo   [OK] logs\

:end
echo.
echo ==========================================
pause
