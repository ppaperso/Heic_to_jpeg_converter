#!/usr/bin/env python3
"""
Convertisseur HEIC vers JPEG (Linux uniquement)
Utilise la configuration définie dans config.py
"""

import sys
import argparse
from pathlib import Path
from app_img_converter import find_and_convert_heic_files, logger

try:
    import config
except ImportError:
    print("Erreur: fichier config.py non trouvé!")
    sys.exit(1)


def main():
    """Fonction principale"""
    parser = argparse.ArgumentParser(
        description="Convertisseur HEIC vers JPEG (Linux uniquement)",
        epilog="Exemples:\n  python run_with_config.py\n  python run_with_config.py --quality 85 --workers 8"
    )

    parser.add_argument(
        "--input",
        default=config.DOSSIER_RACINE,
        help=f"Dossier d'entrée (défaut: {config.DOSSIER_RACINE})"
    )

    parser.add_argument(
        "--output",
        default=config.DOSSIER_SORTIE,
        help=f"Dossier de sortie (défaut: {config.DOSSIER_SORTIE})"
    )

    parser.add_argument(
        "--quality",
        type=int,
        default=config.QUALITE_JPEG,
        help=f"Qualité JPEG 1-100 (défaut: {config.QUALITE_JPEG})"
    )

    parser.add_argument(
        "--workers",
        type=int,
        default=config.MAX_WORKERS,
        help=f"Nombre de threads (défaut: {config.MAX_WORKERS})"
    )

    parser.add_argument(
        "--delete",
        action="store_true",
        help="Supprimer les fichiers HEIC après conversion"
    )

    parser.add_argument(
        "--no-skip",
        action="store_true",
        help="Ne pas ignorer les fichiers JPEG existants"
    )

    args = parser.parse_args()

    # Afficher la configuration
    logger.info("="*60)
    logger.info("Configuration de la conversion:")
    logger.info("="*60)
    logger.info(f"  Dossier d'entrée: {Path(args.input).absolute()}")
    logger.info(f"  Dossier de sortie: {Path(args.output).absolute()}")
    logger.info(f"  Qualité JPEG: {args.quality}")
    logger.info(f"  Threads: {args.workers}")
    logger.info(f"  Supprimer originaux: {'Oui' if args.delete else 'Non'}")
    logger.info(f"  Ignorer existants: {'Oui' if not args.no_skip else 'Non'}")
    logger.info("="*60 + "\n")

    # Lancer la conversion
    find_and_convert_heic_files(
        root_dir=args.input,
        output_dir=args.output,
        quality=args.quality,
        delete_original=args.delete,
        max_workers=args.workers,
        skip_existing=not args.no_skip
    )


if __name__ == "__main__":
    main()

