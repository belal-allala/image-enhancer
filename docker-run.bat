@echo off
REM Script de run Docker pour Image Enhancer

echo ==========================================
echo Docker Run - Image Enhancer
echo ==========================================

REM Check if image exists
docker images | findstr "image-enhancer" >nul
if errorlevel 1 (
    echo [INFO] Image non trouvee. Construction en cours...
    call docker-build.bat
)

REM Create necessary directories
if not exist "input" mkdir input
if not exist "output" mkdir output
if not exist "weights" mkdir weights
if not exist "logs" mkdir logs

echo.
echo [INFO] Dossiers :
echo   - Input  : %cd%\input
echo   - Output : %cd%\output
echo   - Weights: %cd%\weights
echo   - Logs   : %cd%\logs
echo.

echo [INFO] Lancement du conteneur...
echo [TIP] Placez vos images dans le dossier 'input\' avant de lancer
echo.

REM Run the container
docker run -it ^
    --name image-enhancer-ai ^
    --rm ^
    -v "%cd%\input:/app/input" ^
    -v "%cd%\output:/app/output" ^
    -v "%cd%\weights:/app/weights" ^
    -v "%cd%\logs:/app/logs" ^
    -e PYTHONUNBUFFERED=1 ^
    image-enhancer:latest

echo.
echo [INFO] Conteneur arrete.
pause
