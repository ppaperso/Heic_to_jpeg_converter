#!/bin/bash

# Convertisseur HEIC vers JPEG (Linux uniquement)

echo "Convertisseur HEIC vers JPEG"
echo ""

# Activation du venv si présent
for venv_path in venv .venv env; do
    if [ -d "$venv_path" ]; then
        source "$venv_path/bin/activate"
        break
    fi
done

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "Erreur: Python 3 n'est pas installé!"
    exit 1
fi

# Vérifier les dépendances
if ! python3 -c "import PIL; import pillow_heif" 2>/dev/null; then
    echo "Installation des dépendances..."
    pip3 install -r requirements.txt
fi

echo ""
echo "Lancement de la conversion..."
python3 src/run_with_config.py "$@"

