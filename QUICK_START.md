# 🚀 Démarrage Rapide

## 📋 Prérequis

- Python 3.7 ou supérieur
- pip (gestionnaire de paquets Python)

## 1️⃣ Installation (2 minutes)

### Option A : Installation simple
```bash
# Installer les dépendances
pip install -r requirements.txt
```

### Option B : Installation avec Makefile
```bash
# Installer les dépendances
make install

# Ou pour le développement
make install-dev
```

### Option C : Installation du package
```bash
# Installer le package en mode développement
pip install -e .
```

## 2️⃣ Utilisation (1 minute)

### Option A : Utilisation simple
```bash
# Exécuter le convertisseur
python -m src.app_img_converter
```

### Option B : Utilisation avec profils
```bash
# Profil rapide (qualité 85, 8 threads)
python -m src.run_with_config --profile rapide

# Profil qualité (qualité 95, 4 threads)
python -m src.run_with_config --profile qualite

# Profil économique (qualité 75, 8 threads)
python -m src.run_with_config --profile economique

# Profil sécurisé (qualité 95, 1 thread)
python -m src.run_with_config --profile securise
```

### Option C : Utilisation avec Makefile
```bash
# Exécution simple
make run

# Profil rapide
make run-fast

# Profil qualité
make run-quality

# Profil économique
make run-eco
```

### Option D : Menu interactif
```bash
# Linux/Mac
bash START.sh

# Windows
START.bat
```

## 3️⃣ Paramètres personnalisés

```bash
# Qualité personnalisée (1-100)
python -m src.run_with_config --quality 90

# Nombre de threads personnalisé
python -m src.run_with_config --workers 8

# Supprimer les fichiers HEIC après conversion
python -m src.run_with_config --delete

# Ne pas ignorer les fichiers existants
python -m src.run_with_config --no-skip

# Combinaison de paramètres
python -m src.run_with_config --quality 90 --workers 4 --delete
```

## 4️⃣ Afficher les profils disponibles

```bash
python -m src.run_with_config --list-profiles
```

## 5️⃣ Tests (optionnel)

```bash
# Exécuter les tests
python -m unittest discover -s tests -p "test_*.py" -v

# Ou avec Makefile
make test

# Ou avec pytest
pytest tests/ -v
```

## 📂 Structure des fichiers

```
heic-to-jpeg-converter/
├── src/                    # Code source
│   ├── app_img_converter.py
│   ├── config.py
│   └── run_with_config.py
├── tests/                  # Tests
│   └── test_converter.py
├── docs/                   # Documentation
│   ├── README.md
│   ├── GUIDE_RAPIDE.md
│   └── ...
├── output/                 # Fichiers de sortie (généré)
├── requirements.txt        # Dépendances
├── setup.py               # Installation
├── Makefile               # Commandes
└── .gitignore             # Fichiers à ignorer
```

## 🎯 Cas d'usage courants

### Convertir tous les HEIC d'un dossier
```bash
python -m src.app_img_converter
```

### Convertir rapidement (qualité réduite)
```bash
python -m src.run_with_config --profile rapide
```

### Convertir en haute qualité
```bash
python -m src.run_with_config --profile qualite
```

### Convertir et supprimer les originaux
```bash
python -m src.run_with_config --delete
```

### Convertir avec paramètres personnalisés
```bash
python -m src.run_with_config --quality 95 --workers 4
```

## 📊 Performance

| Profil | Qualité | Threads | Temps (100 fichiers) |
|--------|---------|---------|----------------------|
| rapide | 85 | 8 | ~8s |
| qualite | 95 | 4 | ~13s |
| economique | 75 | 8 | ~8s |
| securise | 95 | 1 | ~50s |

## 📝 Fichiers de log

Les fichiers de log sont sauvegardés dans `conversion.log` :

```bash
# Afficher les logs
cat conversion.log

# Afficher les dernières lignes
tail -f conversion.log
```

## 🆘 Dépannage

### Erreur : "Module not found"
```bash
# Installer les dépendances
pip install -r requirements.txt
```

### Erreur : "No HEIC files found"
```bash
# Vérifier que le dossier contient des fichiers HEIC
ls -la *.heic
```

### Erreur : "Permission denied"
```bash
# Vérifier les permissions du dossier
chmod -R 755 .
```

### Erreur : "Pillow not installed"
```bash
# Installer Pillow
pip install Pillow>=9.0.0
```

### Erreur : "pillow-heif not installed"
```bash
# Installer pillow-heif
pip install pillow-heif>=0.7.0
```

## 📚 Documentation complète

Pour plus d'informations :

- **Structure du projet** : Lire `STRUCTURE.md`
- **Documentation complète** : Lire `docs/README.md`
- **Guide rapide** : Lire `docs/GUIDE_RAPIDE.md`
- **Optimisations** : Lire `docs/OPTIMISATIONS.md`
- **Réorganisation** : Lire `REORGANISATION.md`

## 🎉 Vous êtes prêt !

Vous pouvez maintenant commencer à convertir vos fichiers HEIC en JPEG.

```bash
# Démarrer maintenant
python -m src.app_img_converter
```

Bon courage ! 🚀

