#!/bin/bash

# Script de démarrage rapide du convertisseur HEIC vers JPEG
# Compatible avec venv (environnement virtuel Python)

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║  🖼️  Convertisseur HEIC vers JPEG - Démarrage Rapide  🖼️      ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# ============================================================================
# DÉTECTION ET ACTIVATION DU VENV
# ============================================================================

# Chercher le venv dans les emplacements courants
VENV_PATHS=("venv" ".venv" "env" "ENV")
VENV_FOUND=0

for venv_path in "${VENV_PATHS[@]}"; do
    if [ -d "$venv_path" ]; then
        echo "✓ Environnement virtuel trouvé: $venv_path"
        source "$venv_path/bin/activate"
        VENV_FOUND=1
        break
    fi
done

if [ $VENV_FOUND -eq 0 ]; then
    echo "⚠️  Aucun environnement virtuel trouvé"
    echo "   Utilisation de Python système"
    echo ""
fi

echo ""

# Déterminer la commande Python à utiliser
PYTHON_CMD="python"
if ! command -v python &> /dev/null; then
    PYTHON_CMD="python3"
fi

# Vérifier Python
echo "✓ Vérification de Python..."
if ! command -v $PYTHON_CMD &> /dev/null; then
    echo "✗ Python n'est pas installé!"
    exit 1
fi
echo "  Python $($PYTHON_CMD --version) trouvé"
echo ""

# Vérifier les dépendances
echo "✓ Vérification des dépendances..."
if ! $PYTHON_CMD -c "import PIL" 2>/dev/null; then
    echo "  ✗ Pillow n'est pas installé"
    echo "  Installation en cours..."
    pip install -r requirements.txt
else
    echo "  ✓ Pillow trouvé"
fi

if ! $PYTHON_CMD -c "import pillow_heif" 2>/dev/null; then
    echo "  ✗ pillow-heif n'est pas installé"
    echo "  Installation en cours..."
    pip install -r requirements.txt
else
    echo "  ✓ pillow-heif trouvé"
fi
echo ""

# Menu
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║  Choisissez une option:                                        ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""
echo "  1) Conversion simple (défaut)"
echo "  2) Conversion rapide (qualité réduite)"
echo "  3) Conversion haute qualité"
echo "  4) Conversion économique (fichiers petits)"
echo "  5) Conversion sécurisée (1 thread)"
echo "  6) Afficher les profils disponibles"
echo "  7) Tests unitaires"
echo "  8) Afficher la documentation"
echo "  9) Quitter"
echo ""

read -p "Votre choix (1-9): " choice

case $choice in
    1)
        echo ""
        echo "Lancement de la conversion simple..."
        $PYTHON_CMD -m src.app_img_converter
        ;;
    2)
        echo ""
        echo "Lancement de la conversion rapide..."
        $PYTHON_CMD -m src.run_with_config --profile rapide
        ;;
    3)
        echo ""
        echo "Lancement de la conversion haute qualité..."
        $PYTHON_CMD -m src.run_with_config --profile qualite
        ;;
    4)
        echo ""
        echo "Lancement de la conversion économique..."
        $PYTHON_CMD -m src.run_with_config --profile economique
        ;;
    5)
        echo ""
        echo "Lancement de la conversion sécurisée..."
        $PYTHON_CMD -m src.run_with_config --profile securise
        ;;
    6)
        echo ""
        echo "Profils disponibles:"
        $PYTHON_CMD -m src.run_with_config --list-profiles
        ;;
    7)
        echo ""
        echo "Lancement des tests unitaires..."
        $PYTHON_CMD -m unittest discover -s tests -p "test_*.py" -v
        ;;
    8)
        echo ""
        echo "Documentation disponible:"
        echo ""
        echo "  - README.md                    : Documentation complète"
        echo "  - GUIDE_RAPIDE.md             : Guide d'utilisation rapide"
        echo "  - OPTIMISATIONS.md            : Détails des optimisations"
        echo "  - COMPARAISON_AVANT_APRES.md  : Comparaison visuelle"
        echo "  - SYNTHESE.md                 : Synthèse du projet"
        echo "  - CHECKLIST.md                : Checklist de vérification"
        echo "  - INDEX.md                    : Index des fichiers"
        echo "  - RESUME_VISUEL.txt           : Résumé visuel"
        echo "  - FINAL.md                    : Résumé final"
        echo ""
        read -p "Quel fichier voulez-vous lire? (ex: README.md): " doc
        if [ -f "$doc" ]; then
            less "$doc"
        else
            echo "Fichier non trouvé: $doc"
        fi
        ;;
    9)
        echo "Au revoir! 👋"
        exit 0
        ;;
    *)
        echo "Option invalide!"
        exit 1
        ;;
esac

echo ""
echo "✓ Terminé!"
echo ""
echo "Consultez conversion.log pour les détails."

