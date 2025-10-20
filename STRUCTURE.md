# 📁 Structure du Projet

## Vue d'ensemble

```
heic-to-jpeg-converter/
├── 📂 src/                          # Code source principal
│   ├── __init__.py                  # Package Python
│   ├── app_img_converter.py         # Convertisseur principal
│   ├── config.py                    # Configuration centralisée
│   └── run_with_config.py           # Script d'utilisation avancée
│
├── 📂 tests/                        # Tests unitaires
│   ├── __init__.py                  # Package Python
│   └── test_converter.py            # Tests du convertisseur
│
├── 📂 docs/                         # Documentation
│   ├── __init__.py                  # Package Python
│   ├── README.md                    # Documentation complète
│   ├── GUIDE_RAPIDE.md             # Guide d'utilisation rapide
│   ├── OPTIMISATIONS.md            # Détails des optimisations
│   ├── COMPARAISON_AVANT_APRES.md  # Comparaison visuelle
│   ├── SYNTHESE.md                 # Synthèse du projet
│   ├── CHECKLIST.md                # Checklist de vérification
│   ├── INDEX.md                    # Index des fichiers
│   ├── RESUME_VISUEL.txt           # Résumé visuel en ASCII art
│   ├── FINAL.md                    # Résumé final
│   ├── FICHIERS.txt                # Liste complète des fichiers
│   └── LISEZMOI.txt                # Fichier de bienvenue
│
├── 📂 output/                       # Dossier de sortie (généré)
│   └── *.jpg                        # Fichiers JPEG convertis
│
├── 📄 .gitignore                    # Fichiers à ignorer par Git
├── 📄 requirements.txt              # Dépendances Python
├── 📄 setup.py                      # Configuration d'installation
├── 📄 project_summary.json          # Résumé du projet en JSON
├── 📄 STRUCTURE.md                  # Ce fichier
├── 📄 START.sh                      # Menu interactif Linux/Mac
├── 📄 START.bat                     # Menu interactif Windows
└── 📄 conversion.log                # Fichier de log (généré)
```

## Description des dossiers

### 📂 `src/` - Code source

Contient le code principal du convertisseur :

- **`__init__.py`** : Rend le dossier un package Python
- **`app_img_converter.py`** : Module principal avec :
  - `setup_logging()` : Configuration du logging
  - `convert_heic_to_jpeg()` : Conversion d'un fichier
  - `find_and_convert_heic_files()` : Traitement parallèle
  - `_process_heic_file()` : Worker pour ThreadPoolExecutor

- **`config.py`** : Configuration centralisée avec :
  - Paramètres par défaut
  - Profils prédéfinis (rapide, qualité, économique, sécurisé)
  - Extensions supportées
  - Couleur de fond pour transparence

- **`run_with_config.py`** : Script d'utilisation avancée avec :
  - Parsing des arguments en ligne de commande
  - Chargement de profils
  - Affichage des profils disponibles

### 📂 `tests/` - Tests unitaires

Contient les tests du projet :

- **`__init__.py`** : Rend le dossier un package Python
- **`test_converter.py`** : Suite de tests unitaires avec :
  - Tests de validation
  - Tests de gestion d'erreurs
  - Tests de logging
  - Tests de configuration

### 📂 `docs/` - Documentation

Contient toute la documentation du projet :

- **`__init__.py`** : Rend le dossier un package Python
- **`README.md`** : Documentation complète
- **`GUIDE_RAPIDE.md`** : Guide d'utilisation rapide
- **`OPTIMISATIONS.md`** : Détails des optimisations
- **`COMPARAISON_AVANT_APRES.md`** : Comparaison visuelle
- **`SYNTHESE.md`** : Synthèse du projet
- **`CHECKLIST.md`** : Checklist de vérification
- **`INDEX.md`** : Index des fichiers
- **`RESUME_VISUEL.txt`** : Résumé visuel en ASCII art
- **`FINAL.md`** : Résumé final
- **`FICHIERS.txt`** : Liste complète des fichiers
- **`LISEZMOI.txt`** : Fichier de bienvenue

### 📂 `output/` - Dossier de sortie

Dossier généré automatiquement lors de l'exécution :

- Contient les fichiers JPEG convertis
- Préserve la structure des dossiers source
- Ignoré par Git (voir `.gitignore`)

## Fichiers à la racine

### Configuration et installation

- **`.gitignore`** : Fichiers à ignorer par Git
- **`requirements.txt`** : Dépendances Python
- **`setup.py`** : Configuration d'installation (setuptools)
- **`project_summary.json`** : Résumé du projet en JSON

### Scripts de démarrage

- **`START.sh`** : Menu interactif pour Linux/Mac
- **`START.bat`** : Menu interactif pour Windows

### Documentation

- **`STRUCTURE.md`** : Ce fichier (structure du projet)

### Fichiers générés

- **`conversion.log`** : Fichier de log (généré lors de l'exécution)

## Avantages de cette structure

✅ **Séparation des préoccupations**
- Code source dans `src/`
- Tests dans `tests/`
- Documentation dans `docs/`

✅ **Facilité de maintenance**
- Structure claire et organisée
- Facile à naviguer
- Facile à étendre

✅ **Compatibilité Python**
- Fichiers `__init__.py` pour les packages
- `setup.py` pour l'installation
- Importations faciles

✅ **Gestion des fichiers**
- `.gitignore` pour ignorer les fichiers inutiles
- Dossier `output/` pour les résultats
- Dossier `docs/` pour la documentation

✅ **Déploiement**
- `setup.py` pour l'installation via pip
- `requirements.txt` pour les dépendances
- Scripts de démarrage pour les utilisateurs

## Utilisation

### Installation

```bash
# Installation des dépendances
pip install -r requirements.txt

# Installation du package
pip install -e .
```

### Utilisation simple

```bash
# Depuis la racine du projet
python -m src.app_img_converter

# Ou directement
python src/app_img_converter.py
```

### Utilisation avancée

```bash
# Avec profils
python -m src.run_with_config --profile rapide

# Avec paramètres personnalisés
python -m src.run_with_config --quality 90 --workers 4
```

### Tests

```bash
# Exécuter tous les tests
python -m unittest discover -s tests -p "test_*.py" -v

# Ou avec pytest
pytest tests/ -v
```

### Menu interactif

```bash
# Linux/Mac
bash START.sh

# Windows
START.bat
```

## Prochaines étapes

Pour améliorer la structure :

1. **Ajouter des tests d'intégration** dans `tests/`
2. **Créer un fichier `Makefile`** pour les commandes courantes
3. **Ajouter une configuration CI/CD** (GitHub Actions, GitLab CI, etc.)
4. **Créer un fichier `CONTRIBUTING.md`** pour les contributeurs
5. **Ajouter des exemples** dans un dossier `examples/`
6. **Créer un fichier `LICENSE`** pour la licence du projet

## Conclusion

Cette structure professionnelle rend le projet :
- **Facile à maintenir** : Code bien organisé
- **Facile à étendre** : Nouvelle fonctionnalité = nouveau module
- **Facile à tester** : Tests séparés du code
- **Facile à documenter** : Documentation centralisée
- **Facile à déployer** : Installation via pip

Bon développement ! 🚀

