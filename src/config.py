"""
Configuration du convertisseur HEIC vers JPEG (Linux uniquement)
Modifiez les chemins selon vos besoins
"""

# Dossier racine où chercher les fichiers HEIC
DOSSIER_RACINE = "/home/ppaadmin/Images/test_isa_images"

# Dossier de sortie pour les fichiers JPEG convertis
DOSSIER_SORTIE = "/home/ppaadmin/Images/test_conv_img_output"

# Qualité JPEG (1-100, recommandé: 95)
QUALITE_JPEG = 95

# Nombre de threads parallèles pour la conversion
MAX_WORKERS = 4

# Ignorer les fichiers JPEG existants (True = ne pas reconvertir)
SKIP_EXISTING = True

# Supprimer les fichiers HEIC après conversion réussie
SUPPRIMER_ORIGINAL = False

# Fichier de log
LOG_FILE = "conversion.log"

