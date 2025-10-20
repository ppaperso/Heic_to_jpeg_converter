# 🚀 Installation sur Fedora (Sans venv)

## 📋 Prérequis

- Fedora 35+
- Accès à `sudo` (droits administrateur)
- Terminal

---

## ✅ Étapes d'Installation

### **ÉTAPE 1 : Installer les dépendances système**

```bash
sudo dnf install python3-pip python3-devel libheif-devel
```

**Cela installe :**
- `python3-pip` - Gestionnaire de paquets Python
- `python3-devel` - Fichiers de développement Python
- `libheif-devel` - Bibliothèque HEIF (nécessaire pour pillow-heif)

---

### **ÉTAPE 2 : Installer les dépendances Python**

```bash
pip install --user Pillow pillow-heif
```

**Ou avec sudo (installation système) :**

```bash
sudo pip install Pillow pillow-heif
```

**Cela installe :**
- `Pillow` - Traitement d'images
- `pillow-heif` - Support du format HEIC

---

### **ÉTAPE 3 : Vérifier l'installation**

```bash
python3 -c "import PIL; print('✓ Pillow OK')"
python3 -c "import pillow_heif; print('✓ pillow-heif OK')"
```

**Vous devriez voir :**
```
✓ Pillow OK
✓ pillow-heif OK
```

---

### **ÉTAPE 4 : Vérifier les permissions**

Si vous accédez à un dossier d'un autre utilisateur, vérifiez les permissions :

```bash
# Vérifier les permissions
ls -ld /home/ppaadmin/Images/test_isa_images
ls -ld /home/Isa/Images/img_converted

# Si vous n'avez pas accès, demandez à l'autre utilisateur :
sudo chmod 755 /home/ppaadmin/Images/test_isa_images
sudo chmod 755 /home/Isa/Images/img_converted
```

---

### **ÉTAPE 5 : Lancer le script**

```bash
bash START.sh
```

**Ou directement :**

```bash
python3 -m src.app_img_converter
```

---

## 🎯 Résumé des commandes

```bash
# Installation complète
sudo dnf install python3-pip python3-devel libheif-devel
pip install --user Pillow pillow-heif

# Vérification
python3 -c "import PIL; print('✓ Pillow OK')"
python3 -c "import pillow_heif; print('✓ pillow-heif OK')"

# Permissions (si nécessaire)
sudo chmod 755 /home/ppaadmin/Images/test_isa_images
sudo chmod 755 /home/Isa/Images/img_converted

# Lancement
bash START.sh
```

---

## 🆘 Dépannage

### Erreur : "ModuleNotFoundError: No module named 'pillow_heif'"

**Solution :**
```bash
pip install --user pillow-heif
# ou
sudo pip install pillow-heif
```

### Erreur : "Permission denied"

**Solution :**
```bash
sudo chmod 755 /home/ppaadmin/Images/test_isa_images
sudo chmod 755 /home/Isa/Images/img_converted
```

### Erreur : "No such file or directory"

**Vérifiez que les chemins existent :**
```bash
ls -la /home/ppaadmin/Images/test_isa_images
ls -la /home/Isa/Images/img_converted
```

**Si les dossiers n'existent pas, créez-les :**
```bash
mkdir -p /home/ppaadmin/Images/test_isa_images
mkdir -p /home/Isa/Images/img_converted
```

### Erreur : "libheif not found"

**Solution :**
```bash
sudo dnf install libheif-devel
pip install --user --force-reinstall pillow-heif
```

---

## 📝 Configuration

Les chemins sont configurés dans `src/config.py` :

```python
DOSSIER_RACINE = "/home/ppaadmin/Images/test_isa_images"
DOSSIER_SORTIE = "/home/Isa/Images/img_converted"
```

**Pour modifier les chemins :**
1. Ouvrez `src/config.py`
2. Modifiez `DOSSIER_RACINE` et `DOSSIER_SORTIE`
3. Sauvegardez
4. Relancez le script

---

## 🚀 Utilisation

### Menu interactif
```bash
bash START.sh
```

### Conversion simple
```bash
python3 -m src.app_img_converter
```

### Conversion rapide
```bash
python3 -m src.run_with_config --profile rapide
```

### Conversion haute qualité
```bash
python3 -m src.run_with_config --profile qualite
```

### Voir les profils disponibles
```bash
python3 -m src.run_with_config --list-profiles
```

### Tests unitaires
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

---

## 📚 Fichiers importants

- `src/config.py` - Configuration (chemins, qualité, threads)
- `src/app_img_converter.py` - Convertisseur principal
- `src/run_with_config.py` - Interface CLI avec profils
- `START.sh` - Script de démarrage
- `requirements.txt` - Dépendances Python
- `conversion.log` - Logs de conversion

---

## ✨ Prêt !

Après ces étapes, vous pouvez lancer le script sans venv.

```bash
bash START.sh
```

Bon développement ! 🚀

