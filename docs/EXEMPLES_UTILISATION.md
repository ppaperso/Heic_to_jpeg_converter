# Exemples d'Utilisation

## Configuration

Modifiez `src/config.py` pour définir vos chemins:

```python
DOSSIER_RACINE = "/home/ppaadmin/Images/test_isa_images"  # Où chercher les HEIC
DOSSIER_SORTIE = "/home/Isa/Images/img_converted"         # Où sauvegarder les JPEG
QUALITE_JPEG = 95                                          # Qualité (1-100)
MAX_WORKERS = 4                                            # Nombre de threads
SKIP_EXISTING = True                                       # Ignorer les fichiers existants
SUPPRIMER_ORIGINAL = False                                 # Supprimer les HEIC après conversion
```

## Utilisation Simple

### 1. Installation des dépendances

```bash
pip install -r requirements.txt
```

### 2. Conversion simple (configuration par défaut)

```bash
python src/run_with_config.py
```

Résultat:
- Cherche tous les fichiers `.heic` dans `DOSSIER_RACINE`
- Les convertit en `.jpg` dans `DOSSIER_SORTIE`
- Préserve les métadonnées EXIF
- Ignore les fichiers JPEG existants
- Utilise 4 threads

### 3. Conversion avec options

#### Qualité réduite (fichiers plus petits)
```bash
python src/run_with_config.py --quality 85
```

#### Qualité maximale
```bash
python src/run_with_config.py --quality 95
```

#### Plus de threads (plus rapide)
```bash
python src/run_with_config.py --workers 8
```

#### Un seul thread (plus stable)
```bash
python src/run_with_config.py --workers 1
```

#### Supprimer les fichiers HEIC après conversion
```bash
python src/run_with_config.py --delete
```

#### Reconvertir les fichiers existants
```bash
python src/run_with_config.py --no-skip
```

### 4. Combinaisons d'options

```bash
# Conversion rapide avec qualité réduite
python src/run_with_config.py --quality 75 --workers 8

# Conversion haute qualité, un seul thread
python src/run_with_config.py --quality 95 --workers 1

# Conversion et suppression des originaux
python src/run_with_config.py --quality 90 --delete

# Reconvertir tout avec qualité maximale
python src/run_with_config.py --quality 95 --no-skip
```

### 5. Dossiers personnalisés

```bash
# Utiliser des dossiers différents
python src/run_with_config.py --input /chemin/vers/photos --output /chemin/vers/sortie

# Combiner avec d'autres options
python src/run_with_config.py --input /photos --output /jpeg --quality 85 --workers 8
```

## Utilisation avec le Script

### Démarrage simple
```bash
./START.sh
```

### Avec options
```bash
./START.sh --quality 85 --workers 8
./START.sh --delete
./START.sh --input /photos --output /jpeg
```

## Utilisation avec Make

### Installer les dépendances
```bash
make install
```

### Exécuter la conversion
```bash
make run
```

### Exécuter les tests
```bash
make test
```

### Nettoyer les fichiers générés
```bash
make clean
```

## Cas d'Usage Courants

### 1. Conversion simple d'un dossier
```bash
# Modifier config.py avec vos chemins
python src/run_with_config.py
```

### 2. Conversion rapide (qualité réduite)
```bash
python src/run_with_config.py --quality 75 --workers 8
```

### 3. Conversion haute qualité
```bash
python src/run_with_config.py --quality 95 --workers 1
```

### 4. Conversion et suppression des originaux
```bash
python src/run_with_config.py --quality 90 --delete
```

### 5. Reconvertir tous les fichiers
```bash
python src/run_with_config.py --no-skip
```

### 6. Conversion avec dossiers personnalisés
```bash
python src/run_with_config.py \
  --input /home/user/photos \
  --output /home/user/photos_jpeg \
  --quality 85 \
  --workers 4
```

## Logs

Les détails de la conversion sont enregistrés dans `conversion.log`:

```bash
# Afficher les logs
tail -f conversion.log

# Voir les erreurs
grep ERROR conversion.log

# Voir les fichiers convertis
grep "✓" conversion.log
```

## Résumé des Options

| Option | Défaut | Description |
|--------|--------|-------------|
| `--input` | DOSSIER_RACINE | Dossier source |
| `--output` | DOSSIER_SORTIE | Dossier destination |
| `--quality` | 95 | Qualité JPEG (1-100) |
| `--workers` | 4 | Nombre de threads |
| `--delete` | False | Supprimer les HEIC |
| `--no-skip` | False | Reconvertir les existants |

## Conseils

- **Qualité 95:** Recommandé pour la plupart des cas
- **Qualité 85:** Bon compromis qualité/taille
- **Qualité 75:** Pour économiser de l'espace
- **Workers 4:** Bon compromis pour la plupart des systèmes
- **Workers 8:** Pour les systèmes puissants
- **Workers 1:** Pour les systèmes faibles ou si vous avez des problèmes

## Dépannage

### Erreur: "Aucun fichier HEIC trouvé"
- Vérifiez que `DOSSIER_RACINE` existe
- Vérifiez que les fichiers ont l'extension `.heic`
- Vérifiez les permissions de lecture

### Erreur: "Dossier de sortie n'existe pas"
- Le dossier sera créé automatiquement
- Vérifiez les permissions d'écriture du parent

### Conversion lente
- Augmentez `--workers` (ex: 8)
- Réduisez `--quality` (ex: 75)

### Erreurs de conversion
- Consultez `conversion.log`
- Vérifiez que les fichiers HEIC sont valides
- Essayez avec `--workers 1`

