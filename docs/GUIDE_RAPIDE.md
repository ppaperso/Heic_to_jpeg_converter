# ⚡ Guide Rapide

## 🚀 Démarrage en 3 étapes

### 1. Installation
```bash
pip install -r requirements.txt
```

### 2. Configuration (optionnel)
Modifiez `config.py` ou utilisez les paramètres en ligne de commande.

### 3. Lancement
```bash
python app_img_converter.py
```

---

## 📋 Cas d'usage courants

### 💡 Cas 1 : Conversion simple du dossier courant
```bash
python app_img_converter.py
```
✅ Convertit tous les HEIC du dossier courant dans `output/`

---

### 💡 Cas 2 : Conversion rapide (qualité réduite)
Modifiez `config.py` :
```python
QUALITE_JPEG = 85
MAX_WORKERS = 8
```
Puis :
```bash
python app_img_converter.py
```
✅ Conversion 2x plus rapide, fichiers 30% plus petits

---

### 💡 Cas 3 : Conversion avec suppression des originaux
Modifiez `config.py` :
```python
SUPPRIMER_ORIGINAL = True
```
Puis :
```bash
python app_img_converter.py
```
⚠️ **Attention** : Les fichiers HEIC seront supprimés après conversion

---

### 💡 Cas 4 : Utilisation en ligne de commande
```bash
# Profil rapide
python run_with_config.py --profile rapide

# Profil qualité
python run_with_config.py --profile qualite

# Personnalisé
python run_with_config.py --input ./photos --output ./jpeg --quality 90 --workers 8

# Avec suppression
python run_with_config.py --delete

# Afficher les profils
python run_with_config.py --list-profiles
```

---

### 💡 Cas 5 : Utilisation en tant que module Python
```python
from app_img_converter import find_and_convert_heic_files

find_and_convert_heic_files(
    root_dir="./photos",
    output_dir="./photos_jpeg",
    quality=95,
    max_workers=4
)
```

---

### 💡 Cas 6 : Conversion avec gestion d'erreurs
```python
from app_img_converter import find_and_convert_heic_files, logger

try:
    find_and_convert_heic_files(
        root_dir="./photos",
        output_dir="./photos_jpeg",
        quality=95
    )
except Exception as e:
    logger.error(f"Erreur: {e}")
```

---

## 🎯 Profils prédéfinis

### 🚀 Profil "rapide"
```bash
python run_with_config.py --profile rapide
```
- Qualité : 85
- Threads : 8
- Temps : ~8s pour 100 fichiers

### 🎨 Profil "qualite"
```bash
python run_with_config.py --profile qualite
```
- Qualité : 95
- Threads : 4
- Temps : ~13s pour 100 fichiers

### 💰 Profil "economique"
```bash
python run_with_config.py --profile economique
```
- Qualité : 75
- Threads : 8
- Temps : ~8s pour 100 fichiers

### 🔒 Profil "securise"
```bash
python run_with_config.py --profile securise
```
- Qualité : 95
- Threads : 1 (séquentiel)
- Temps : ~50s pour 100 fichiers

---

## 📊 Résultats

Après exécution, vous trouverez :

```
output/
├── photo1.jpg
├── photo2.jpg
├── subfolder/
│   ├── photo3.jpg
│   └── photo4.jpg
└── ...

conversion.log  # Fichier de log avec tous les détails
```

---

## 🔍 Vérifier les résultats

### Voir le fichier de log
```bash
cat conversion.log
```

### Comparer les fichiers
```bash
# Taille des fichiers
du -sh output/
du -sh *.heic

# Nombre de fichiers
find . -name "*.heic" | wc -l
find output -name "*.jpg" | wc -l
```

---

## ⚙️ Paramètres courants

| Paramètre | Valeur | Effet |
|-----------|--------|-------|
| `quality` | 75 | Fichiers petits, qualité moyenne |
| `quality` | 85 | Bon compromis |
| `quality` | 95 | Haute qualité (défaut) |
| `max_workers` | 1 | Séquentiel (stable) |
| `max_workers` | 4 | Défaut (bon compromis) |
| `max_workers` | 8 | Rapide (utilise plus de ressources) |
| `skip_existing` | True | Ne reconvertit pas (défaut) |
| `skip_existing` | False | Reconvertit tous les fichiers |
| `delete_original` | False | Garde les HEIC (défaut) |
| `delete_original` | True | Supprime les HEIC après conversion |

---

## 🐛 Dépannage rapide

### ❌ "ModuleNotFoundError: No module named 'pillow_heif'"
```bash
pip install pillow-heif
```

### ❌ "Aucun fichier HEIC trouvé"
- Vérifiez que le dossier contient des `.heic`
- Vérifiez le chemin : `python -c "import os; print(os.path.abspath('.'))"` 

### ❌ Conversion lente
- Augmentez `max_workers` : `--workers 8`
- Réduisez `quality` : `--quality 85`

### ❌ Fichiers corrompus
- Consultez `conversion.log`
- Vérifiez que les fichiers HEIC sont valides

---

## 💡 Conseils

1. **Première utilisation** : Utilisez le profil "qualite"
2. **Beaucoup de fichiers** : Utilisez le profil "rapide"
3. **Stockage limité** : Utilisez le profil "economique"
4. **Doute** : Consultez `conversion.log`
5. **Relance** : Utilisez `skip_existing=True` (défaut)

---

## 📞 Besoin d'aide ?

1. Consultez `README.md` pour la documentation complète
2. Consultez `OPTIMISATIONS.md` pour les détails techniques
3. Consultez `conversion.log` pour les erreurs
4. Consultez `COMPARAISON_AVANT_APRES.md` pour comprendre les améliorations

