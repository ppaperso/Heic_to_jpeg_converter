# Convertisseur HEIC vers JPEG (Linux)

Programme simple et efficace pour convertir les images HEIC en JPEG sur Linux, en préservant les métadonnées EXIF (localisation, date/heure).

## Installation

### Prérequis
- Python 3.7+
- Linux (Ubuntu, Fedora, Debian, etc.)

### Dépendances
```bash
pip install -r requirements.txt
```

## Configuration

Modifiez le fichier `src/config.py` :

```python
DOSSIER_RACINE = "/home/ppaadmin/Images/test_isa_images"  # Dossier source
DOSSIER_SORTIE = "/home/Isa/Images/img_converted"         # Dossier destination
QUALITE_JPEG = 95                                          # Qualité (1-100)
MAX_WORKERS = 4                                            # Nombre de threads
SKIP_EXISTING = True                                       # Ignorer les fichiers existants
SUPPRIMER_ORIGINAL = False                                 # Supprimer les HEIC après conversion
```

## Utilisation

### Utiliser la configuration par défaut
```bash
python src/run_with_config.py
```

### Options disponibles
```bash
python src/run_with_config.py --quality 85 --workers 8
python src/run_with_config.py --delete                    # Supprimer les HEIC après conversion
python src/run_with_config.py --no-skip                   # Reconvertir les fichiers existants
```

## Fonctionnalités

✓ Conversion HEIC → JPEG  
✓ Préservation des métadonnées EXIF (localisation, date/heure)  
✓ Préservation des timestamps des fichiers  
✓ Traitement parallèle pour performance  
✓ Gestion des images avec transparence  
✓ Logging détaillé dans `conversion.log`  
✓ 100% Linux (pas de support Windows)

## Logs

Les détails de la conversion sont enregistrés dans `conversion.log`.

## Licence

MIT

