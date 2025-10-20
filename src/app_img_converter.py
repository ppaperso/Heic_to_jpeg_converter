import os
import logging
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from PIL import Image
import pillow_heif

# Enregistrer le format HEIF une seule fois au démarrage
pillow_heif.register_heif_opener()

# Configuration du logging
def setup_logging(log_file="conversion.log"):
    """Configure le logging pour fichier et console"""
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.DEBUG)

    # Handler fichier
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.DEBUG)

    # Handler console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # Format
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger

logger = setup_logging()

def convert_heic_to_jpeg(heic_path, jpeg_path, quality=95, skip_existing=True):
    """
    Convertit une image HEIC en JPEG en préservant les métadonnées EXIF

    Args:
        heic_path: Chemin du fichier HEIC source
        jpeg_path: Chemin du fichier JPEG de sortie
        quality: Qualité JPEG (1-100, défaut: 95)
        skip_existing: Si True, ignore les fichiers JPEG existants

    Returns:
        tuple: (succès: bool, message: str)
    """
    # Validation de la qualité
    if not 1 <= quality <= 100:
        return False, f"Qualité invalide: {quality} (doit être entre 1 et 100)"

    # Vérifier si le fichier existe déjà
    if skip_existing and Path(jpeg_path).exists():
        return True, "Fichier JPEG existe déjà (ignoré)"

    try:
        # Ouvrir l'image HEIC
        img = Image.open(heic_path)

        # Extraire les métadonnées EXIF
        exif_data = img.getexif()

        # Convertir en RGB si nécessaire (JPEG ne supporte pas RGBA)
        if img.mode != 'RGB':
            if img.mode in ('RGBA', 'LA'):
                # Créer un fond blanc et coller l'image avec son alpha
                background = Image.new('RGB', img.size, (255, 255, 255))
                background.paste(img, mask=img.split()[-1])
                img = background
            elif img.mode == 'P':
                # Palette -> RGBA -> RGB
                img = img.convert('RGBA')
                background = Image.new('RGB', img.size, (255, 255, 255))
                background.paste(img, mask=img.split()[-1])
                img = background
            else:
                # Autres modes
                img = img.convert('RGB')

        # Sauvegarder en JPEG avec métadonnées EXIF
        save_kwargs = {'quality': quality, 'optimize': True}
        if exif_data:
            save_kwargs['exif'] = exif_data

        img.save(jpeg_path, 'JPEG', **save_kwargs)

        # Copier les timestamps du fichier original
        stat = os.stat(heic_path)
        os.utime(jpeg_path, (stat.st_atime, stat.st_mtime))

        return True, "Converti avec succès"
    except FileNotFoundError:
        return False, f"Fichier non trouvé: {heic_path}"
    except IOError as e:
        return False, f"Erreur I/O: {e}"
    except Exception as e:
        return False, f"Erreur: {type(e).__name__}: {e}"

def find_and_convert_heic_files(root_dir, output_dir="output", quality=95, delete_original=False,
                                max_workers=4, skip_existing=True):
    """
    Trouve et convertit tous les fichiers HEIC en JPEG récursivement (traitement parallèle)

    Args:
        root_dir: Dossier racine où chercher
        output_dir: Dossier de sortie pour les fichiers JPEG
        quality: Qualité JPEG (1-100, défaut: 95)
        delete_original: Si True, supprime les fichiers HEIC après conversion
        max_workers: Nombre de threads parallèles (défaut: 4)
        skip_existing: Si True, ignore les fichiers JPEG existants
    """
    root_path = Path(root_dir)
    output_path = Path(output_dir)

    # Validation
    if not root_path.exists():
        logger.error(f"Le dossier {root_dir} n'existe pas!")
        return

    if not 1 <= quality <= 100:
        logger.error(f"Qualité invalide: {quality} (doit être entre 1 et 100)")
        return

    # Créer le dossier de sortie s'il n'existe pas
    output_path.mkdir(parents=True, exist_ok=True)
    logger.info(f"Dossier de sortie: {output_path.absolute()}")

    # Trouver tous les fichiers HEIC (insensible à la casse)
    heic_files = sorted(root_path.rglob('*.[Hh][Ee][Ii][Cc]'))

    if not heic_files:
        logger.warning("Aucun fichier HEIC trouvé.")
        return

    logger.info(f"{len(heic_files)} fichier(s) HEIC trouvé(s).")

    # Préparer les tâches de conversion
    tasks = []
    for heic_file in heic_files:
        rel_path = heic_file.relative_to(root_path)
        jpeg_file = output_path / rel_path.with_suffix('.jpg')
        jpeg_file.parent.mkdir(parents=True, exist_ok=True)
        tasks.append((heic_file, jpeg_file, quality, skip_existing, delete_original))

    # Traitement parallèle
    converted = 0
    failed = 0
    skipped = 0

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(
                _process_heic_file,
                heic_file, jpeg_file, quality, skip_existing, delete_original
            ): (heic_file, jpeg_file)
            for heic_file, jpeg_file, quality, skip_existing, delete_original in tasks
        }

        for future in as_completed(futures):
            heic_file, jpeg_file = futures[future]
            try:
                success, message, was_skipped = future.result()
                rel_path = heic_file.relative_to(root_path)

                if was_skipped:
                    skipped += 1
                    logger.info(f"[IGNORÉ] {rel_path}: {message}")
                elif success:
                    converted += 1
                    logger.info(f"[✓] {rel_path}: {message}")
                else:
                    failed += 1
                    logger.error(f"[✗] {rel_path}: {message}")
            except Exception as e:
                failed += 1
                logger.error(f"[✗] Erreur lors du traitement: {e}")

    # Résumé
    logger.info("="*60)
    logger.info("Résumé de la conversion:")
    logger.info(f"  Fichiers convertis: {converted}")
    logger.info(f"  Fichiers ignorés: {skipped}")
    logger.info(f"  Fichiers échoués: {failed}")
    logger.info(f"  Total traité: {len(heic_files)}")
    logger.info(f"  Dossier de sortie: {output_path.absolute()}")
    logger.info("="*60)

def _process_heic_file(heic_file, jpeg_file, quality, skip_existing, delete_original):
    """
    Traite la conversion d'un fichier HEIC (fonction worker pour ThreadPoolExecutor)

    Returns:
        tuple: (succès: bool, message: str, was_skipped: bool)
    """
    success, message = convert_heic_to_jpeg(str(heic_file), str(jpeg_file), quality, skip_existing)

    if success and skip_existing and Path(jpeg_file).exists() and not Path(heic_file).exists():
        # Fichier était déjà converti
        return True, message, True

    if success and delete_original:
        try:
            heic_file.unlink()
            message += " (original supprimé)"
        except Exception as e:
            logger.warning(f"Impossible de supprimer {heic_file}: {e}")

    was_skipped = "existe déjà" in message
    return success, message, was_skipped

if __name__ == "__main__":
    # Importer la configuration depuis config.py
    from .config import (
        DOSSIER_RACINE,
        DOSSIER_SORTIE,
        QUALITE_JPEG,
        SUPPRIMER_ORIGINAL,
        MAX_WORKERS,
        SKIP_EXISTING
    )

    logger.info("="*60)
    logger.info("Convertisseur HEIC vers JPEG (optimisé)")
    logger.info("="*60)
    logger.info(f"Dossier de recherche: {os.path.abspath(DOSSIER_RACINE)}")
    logger.info(f"Dossier de sortie: {os.path.abspath(DOSSIER_SORTIE)}")
    logger.info(f"Qualité JPEG: {QUALITE_JPEG}")
    logger.info(f"Suppression des originaux: {'Oui' if SUPPRIMER_ORIGINAL else 'Non'}")
    logger.info(f"Threads parallèles: {MAX_WORKERS}")
    logger.info(f"Ignorer les fichiers existants: {'Oui' if SKIP_EXISTING else 'Non'}\n")

    find_and_convert_heic_files(
        DOSSIER_RACINE,
        DOSSIER_SORTIE,
        QUALITE_JPEG,
        SUPPRIMER_ORIGINAL,
        MAX_WORKERS,
        SKIP_EXISTING
    )