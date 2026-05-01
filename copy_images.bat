@echo off
REM Script utilitaire pour copier facilement les images dans input/

echo ==========================================
echo Copy Images to Input - Image Enhancer
echo ==========================================
echo.

if "%~1"=="" (
    echo [USAGE] Copiez vos images ou glissez un dossier sur ce script
    echo.
    echo [EXEMPLES]
    echo   copy_images.bat "C:\Mes Photos\Vacances"
    echo   copy_images.bat "C:\Users\Moi\Desktop\images pro"
    echo.
    echo [CONSEIL] Si le chemin contient des espaces, utilisez toujours des guillemets
    echo.
    pause
    exit /b 1
)

set "SOURCE=%~1"

echo [INFO] Dossier source: %SOURCE%
echo.

if not exist "%SOURCE%" (
    echo [ERREUR] Le dossier n'existe pas: %SOURCE%
    pause
    exit /b 1
)

echo [INFO] Copie des images vers input/...
echo.

REM Créer le dossier input s'il n'existe pas
if not exist "input" mkdir input

REM Copier toutes les images
copy "%SOURCE%\*.jpg" "input\" >nul 2>&1
copy "%SOURCE%\*.jpeg" "input\" >nul 2>&1
copy "%SOURCE%\*.png" "input\" >nul 2>&1
copy "%SOURCE%\*.bmp" "input\" >nul 2>&1
copy "%SOURCE%\*.tiff" "input\" >nul 2>&1
copy "%SOURCE%\*.webp" "input\" >nul 2>&1

REM Compter les fichiers copiés
set count=0
for %%f in (input\*.*) do set /a count+=1

echo.
echo [SUCCES] %count% image(s) copiee(s) dans input/
echo.
echo [PROCHAINE ETAPE] Lancez: docker-run.bat
echo.

pause
