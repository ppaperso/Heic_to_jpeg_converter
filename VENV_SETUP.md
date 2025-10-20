# 🐍 Configuration de l'Environnement Virtuel (venv)

## Qu'est-ce qu'un venv ?

Un **environnement virtuel** (venv) est un dossier isolé qui contient :
- Une version spécifique de Python
- Les dépendances du projet (Pillow, pillow-heif, etc.)
- Les scripts d'activation

**Avantages** :
- ✅ Isolation des dépendances par projet
- ✅ Pas de conflit entre projets
- ✅ Facile à supprimer (juste supprimer le dossier)
- ✅ Reproductible sur d'autres machines

---

## 📋 Prérequis

- Python 3.7 ou supérieur
- Terminal/Invite de commande

---

## 🚀 Création du venv

### Linux/Mac

```bash
# Créer le venv
python3 -m venv venv

# Activer le venv
source venv/bin/activate

# Vous devriez voir (venv) au début de votre prompt
(venv) $ 
```

### Windows

```bash
# Créer le venv
python -m venv venv

# Activer le venv
venv\Scripts\activate.bat

# Vous devriez voir (venv) au début de votre prompt
(venv) C:\...>
```

---

## 📦 Installation des dépendances

Une fois le venv activé :

```bash
# Installer les dépendances
pip install -r requirements.txt

# Vérifier l'installation
pip list
```

---

## ✅ Vérification

Pour vérifier que le venv est correctement configuré :

```bash
# Vérifier Python
python --version

# Vérifier Pillow
python -c "import PIL; print(PIL.__version__)"

# Vérifier pillow-heif
python -c "import pillow_heif; print('pillow-heif OK')"
```

---

## 🎯 Utilisation

### Avec START.sh (Linux/Mac)

```bash
# Le script active automatiquement le venv
bash START.sh
```

### Avec START.bat (Windows)

```bash
# Le script active automatiquement le venv
START.bat
```

### Manuellement

```bash
# Activer le venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate.bat # Windows

# Exécuter le convertisseur
python -m src.app_img_converter

# Désactiver le venv
deactivate
```

### Avec Makefile

```bash
# Le Makefile utilise le venv s'il existe
make run
make test
```

---

## 🔄 Désactivation du venv

```bash
# Désactiver le venv
deactivate

# Le prompt revient à la normale
$ 
```

---

## 🗑️ Suppression du venv

Si vous voulez supprimer le venv :

```bash
# Linux/Mac
rm -rf venv

# Windows
rmdir /s venv
```

---

## 📍 Emplacements supportés

Les scripts `START.sh` et `START.bat` cherchent automatiquement le venv dans :

1. `venv/` (recommandé)
2. `.venv/`
3. `env/`
4. `ENV/`

Si le venv n'est pas trouvé, le script utilise Python système.

---

## 🆘 Dépannage

### Erreur : "command not found: python3"

**Solution** : Installer Python 3
```bash
# Ubuntu/Debian
sudo apt-get install python3

# macOS
brew install python3

# Windows
Télécharger depuis python.org
```

### Erreur : "No module named 'PIL'"

**Solution** : Installer les dépendances
```bash
# Vérifier que le venv est activé
which python  # Linux/Mac
where python  # Windows

# Installer les dépendances
pip install -r requirements.txt
```

### Erreur : "Permission denied"

**Solution** : Donner les permissions
```bash
# Linux/Mac
chmod +x START.sh
chmod +x venv/bin/activate
```

### Le venv n'est pas activé

**Solution** : Vérifier l'activation
```bash
# Vérifier que (venv) apparaît dans le prompt
# Si non, activer manuellement
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate.bat # Windows
```

---

## 📚 Fichiers importants

- `requirements.txt` - Liste des dépendances
- `venv/` - Dossier du venv (à ignorer par Git)
- `START.sh` - Script de démarrage Linux/Mac
- `START.bat` - Script de démarrage Windows
- `.gitignore` - Ignore le venv

---

## 🎓 Bonnes pratiques

✅ **À faire** :
- Créer un venv par projet
- Activer le venv avant de travailler
- Utiliser `pip install -r requirements.txt`
- Ajouter `venv/` à `.gitignore`

❌ **À éviter** :
- Utiliser Python système pour les projets
- Installer les dépendances globalement
- Commiter le venv dans Git
- Utiliser des chemins absolus

---

## 📖 Ressources

- [Documentation Python venv](https://docs.python.org/3/library/venv.html)
- [Guide pip](https://pip.pypa.io/)
- [Bonnes pratiques Python](https://docs.python-guide.org/)

---

## 🎉 Vous êtes prêt !

Votre environnement virtuel est configuré et prêt à l'emploi.

```bash
# Démarrer maintenant
bash START.sh      # Linux/Mac
START.bat          # Windows
```

Bon développement ! 🚀

