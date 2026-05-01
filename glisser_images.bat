@echo off
REM Script de glisser-deposer pour copier facilement les images

echo ==========================================
echo Glisser-Deposer Images - Image Enhancer
echo ==========================================
echo.
echo [INFO] Glissez un dossier contenant des images sur ce fichier
echo [INFO] Les images seront copiees automatiquement dans input/
echo.
echo [CONSEIL] Ce script supporte les chemins avec espaces!
echo ==========================================
echo.

if "%~1"=="" (
    echo [INFO] En attente de glisser-deposer...
    echo [INFO] Ou utilisez: glisser_images.bat "chemin_du_dossier"
    echo.
    pause
    exit /b 1
)

set "SOURCE=%~1"

echo [DOSSIER] %SOURCE%
echo.

if not exist "%SOURCE%" (
    echo [ERREUR] Le dossier n'existe pas
    pause
    exit /b 1
)

REM Créer le dossier input
if not exist "input" mkdir input

echo [COPIE] Des images vers input/...
echo.

REM Copier avec progression visible
xcopy "%SOURCE%\*.jpg" "input\" /Y /Q 2>nul
xcopy "%SOURCE%\*.jpeg" "input\" /Y /Q 2>nul
xcopy "%SOURCE%\*.png" "input\" /Y /Q 2>nul
xcopy "%SOURCE%\*.bmp" "input\" /Y /Q 2>nul
xcopy "%SOURCE%\*.tiff" "input\" /Y /Q 2>nul
xcopy "%SOURCE%\*.webp" "input\" /Y /Q 2>nul

REM Compter
set count=0
for %%f in (input\*.*) do set /a count+=1

echo.
echo ==========================================
echo [SUCCES] %count% image(s) copiee(s)!
echo ==========================================
echo.
echo [PROCHAINE ETAPE]
echo   1. Fermez cette fenetre
echo   2. Lancez: docker-run.bat
echo   3. Entrez le chemin: C:\Users\youcode\Desktop\image-enhancer\input
echo.
pause
