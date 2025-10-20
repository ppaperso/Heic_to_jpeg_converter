@echo off
REM Script de démarrage rapide du convertisseur HEIC vers JPEG pour Windows
REM Compatible avec venv (environnement virtuel Python)

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║  🖼️  Convertisseur HEIC vers JPEG - Démarrage Rapide  🖼️      ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM ========================================================================
REM DÉTECTION ET ACTIVATION DU VENV
REM ========================================================================

set VENV_FOUND=0

if exist "venv\Scripts\activate.bat" (
    echo ✓ Environnement virtuel trouvé: venv
    call venv\Scripts\activate.bat
    set VENV_FOUND=1
) else if exist ".venv\Scripts\activate.bat" (
    echo ✓ Environnement virtuel trouvé: .venv
    call .venv\Scripts\activate.bat
    set VENV_FOUND=1
) else if exist "env\Scripts\activate.bat" (
    echo ✓ Environnement virtuel trouvé: env
    call env\Scripts\activate.bat
    set VENV_FOUND=1
) else if exist "ENV\Scripts\activate.bat" (
    echo ✓ Environnement virtuel trouvé: ENV
    call ENV\Scripts\activate.bat
    set VENV_FOUND=1
)

if %VENV_FOUND% equ 0 (
    echo ⚠️  Aucun environnement virtuel trouvé
    echo    Utilisation de Python système
)

echo.

REM Vérifier Python
echo ✓ Vérification de Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python n'est pas installé!
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo   %PYTHON_VERSION% trouvé
echo.

REM Vérifier les dépendances
echo ✓ Vérification des dépendances...
python -c "import PIL" >nul 2>&1
if errorlevel 1 (
    echo   ✗ Pillow n'est pas installé
    echo   Installation en cours...
    pip install -r requirements.txt
) else (
    echo   ✓ Pillow trouvé
)

python -c "import pillow_heif" >nul 2>&1
if errorlevel 1 (
    echo   ✗ pillow-heif n'est pas installé
    echo   Installation en cours...
    pip install -r requirements.txt
) else (
    echo   ✓ pillow-heif trouvé
)
echo.

REM Menu
:menu
cls
echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║  Choisissez une option:                                        ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.
echo   1) Conversion simple (défaut)
echo   2) Conversion rapide (qualité réduite)
echo   3) Conversion haute qualité
echo   4) Conversion économique (fichiers petits)
echo   5) Conversion sécurisée (1 thread)
echo   6) Afficher les profils disponibles
echo   7) Tests unitaires
echo   8) Afficher la documentation
echo   9) Quitter
echo.

set /p choice="Votre choix (1-9): "

if "%choice%"=="1" (
    echo.
    echo Lancement de la conversion simple...
    python -m src.app_img_converter
    pause
    goto menu
)

if "%choice%"=="2" (
    echo.
    echo Lancement de la conversion rapide...
    python -m src.run_with_config --profile rapide
    pause
    goto menu
)

if "%choice%"=="3" (
    echo.
    echo Lancement de la conversion haute qualité...
    python -m src.run_with_config --profile qualite
    pause
    goto menu
)

if "%choice%"=="4" (
    echo.
    echo Lancement de la conversion économique...
    python -m src.run_with_config --profile economique
    pause
    goto menu
)

if "%choice%"=="5" (
    echo.
    echo Lancement de la conversion sécurisée...
    python -m src.run_with_config --profile securise
    pause
    goto menu
)

if "%choice%"=="6" (
    echo.
    echo Profils disponibles:
    python -m src.run_with_config --list-profiles
    pause
    goto menu
)

if "%choice%"=="7" (
    echo.
    echo Lancement des tests unitaires...
    python -m unittest discover -s tests -p "test_*.py" -v
    pause
    goto menu
)

if "%choice%"=="8" (
    echo.
    echo Documentation disponible:
    echo.
    echo   - README.md                    : Documentation complète
    echo   - GUIDE_RAPIDE.md             : Guide d'utilisation rapide
    echo   - OPTIMISATIONS.md            : Détails des optimisations
    echo   - COMPARAISON_AVANT_APRES.md  : Comparaison visuelle
    echo   - SYNTHESE.md                 : Synthèse du projet
    echo   - CHECKLIST.md                : Checklist de vérification
    echo   - INDEX.md                    : Index des fichiers
    echo   - RESUME_VISUEL.txt           : Résumé visuel
    echo   - FINAL.md                    : Résumé final
    echo.
    set /p doc="Quel fichier voulez-vous lire? (ex: README.md): "
    if exist "!doc!" (
        type "!doc!" | more
    ) else (
        echo Fichier non trouvé: !doc!
    )
    pause
    goto menu
)

if "%choice%"=="9" (
    echo Au revoir! 👋
    exit /b 0
)

echo Option invalide!
pause
goto menu

