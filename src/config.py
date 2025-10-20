"""
Configuration du convertisseur HEIC vers JPEG
Modifiez ce fichier pour personnaliser le comportement
"""

# ============================================================================
# CHEMINS
# ============================================================================

# Dossier racine où chercher les fichiers HEIC
# "." = dossier courant
# Exemples: "./photos", "/home/user/pictures", "C:\\Users\\User\\Pictures"
DOSSIER_RACINE = "/home/ppaadmin/Images/test_isa_images"

# Dossier de sortie pour les fichiers JPEG convertis
# Sera créé s'il n'existe pas
DOSSIER_SORTIE = "/home/Isa/Images/img_converted"

# ============================================================================
# QUALITÉ ET CONVERSION
# ============================================================================

# Qualité JPEG (1-100)
# 95 = très haute qualité (recommandé)
# 85 = haute qualité (bon compromis)
# 75 = qualité moyenne (fichiers plus petits)
QUALITE_JPEG = 95

# Supprimer les fichiers HEIC après conversion réussie
# False = garder les originaux (recommandé)
# True = supprimer les HEIC après conversion
SUPPRIMER_ORIGINAL = False

# ============================================================================
# PERFORMANCE
# ============================================================================

# Nombre de threads parallèles pour la conversion
# 1 = séquentiel (lent mais stable)
# 4 = par défaut (bon compromis)
# 8 = rapide (peut utiliser beaucoup de ressources)
# Recommandation: nombre de CPU cores
MAX_WORKERS = 4

# ============================================================================
# COMPORTEMENT
# ============================================================================

# Ignorer les fichiers JPEG existants
# True = ne pas reconvertir les fichiers déjà convertis
# False = reconvertir tous les fichiers
SKIP_EXISTING = True

# ============================================================================
# LOGGING
# ============================================================================

# Nom du fichier de log
# Contient tous les détails de la conversion
LOG_FILE = "conversion.log"

# Niveau de log pour le fichier (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL_FILE = "DEBUG"

# Niveau de log pour la console (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL_CONSOLE = "INFO"

# ============================================================================
# PROFILS PRÉDÉFINIS
# ============================================================================

PROFILES = {
    "rapide": {
        "quality": 85,
        "max_workers": 8,
        "skip_existing": True,
    },
    "qualite": {
        "quality": 95,
        "max_workers": 4,
        "skip_existing": True,
    },
    "economique": {
        "quality": 75,
        "max_workers": 8,
        "skip_existing": True,
    },
    "securise": {
        "quality": 95,
        "max_workers": 1,
        "skip_existing": True,
    },
}

# ============================================================================
# EXTENSIONS SUPPORTÉES
# ============================================================================

# Extensions de fichiers HEIC à chercher (insensible à la casse)
HEIC_EXTENSIONS = ['.heic', '.HEIC', '.heif', '.HEIF']

# Extension de sortie
JPEG_EXTENSION = '.jpg'

# ============================================================================
# COULEUR DE FOND POUR LES IMAGES AVEC TRANSPARENCE
# ============================================================================

# Couleur RGB utilisée comme fond pour les images RGBA/LA
# (255, 255, 255) = blanc
# (0, 0, 0) = noir
# (128, 128, 128) = gris
BACKGROUND_COLOR = (255, 255, 255)

