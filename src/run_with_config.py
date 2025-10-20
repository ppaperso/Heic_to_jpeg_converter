#!/usr/bin/env python3
"""
Script d'utilisation du convertisseur avec fichier de configuration
Permet de charger les paramètres depuis config.py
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
        description="Convertisseur HEIC vers JPEG avec configuration",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples:
  python run_with_config.py                    # Utilise la configuration par défaut
  python run_with_config.py --profile rapide   # Utilise le profil "rapide"
  python run_with_config.py --quality 85       # Surcharge la qualité
  python run_with_config.py --workers 8        # Utilise 8 threads
  python run_with_config.py --delete            # Supprime les fichiers HEIC après conversion
  python run_with_config.py --profile qualite --workers 2  # Combine profil et paramètres
        """
    )
    
    parser.add_argument(
        "--profile",
        choices=list(config.PROFILES.keys()),
        help="Utiliser un profil prédéfini"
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
        help="Ne pas ignorer les fichiers existants"
    )
    
    parser.add_argument(
        "--list-profiles",
        action="store_true",
        help="Afficher les profils disponibles"
    )
    
    args = parser.parse_args()
    
    # Afficher les profils disponibles
    if args.list_profiles:
        print("\n📋 Profils disponibles:\n")
        for name, settings in config.PROFILES.items():
            print(f"  {name}:")
            for key, value in settings.items():
                print(f"    - {key}: {value}")
        print()
        return
    
    # Charger le profil si spécifié
    if args.profile:
        profile = config.PROFILES[args.profile]
        quality = profile.get("quality", args.quality)
        max_workers = profile.get("max_workers", args.workers)
        skip_existing = profile.get("skip_existing", not args.no_skip)
        logger.info(f"Utilisation du profil: {args.profile}")
    else:
        quality = args.quality
        max_workers = args.workers
        skip_existing = not args.no_skip
    
    # Afficher la configuration
    logger.info("="*60)
    logger.info("Configuration de la conversion:")
    logger.info("="*60)
    logger.info(f"  Dossier d'entrée: {Path(args.input).absolute()}")
    logger.info(f"  Dossier de sortie: {Path(args.output).absolute()}")
    logger.info(f"  Qualité JPEG: {quality}")
    logger.info(f"  Threads: {max_workers}")
    logger.info(f"  Supprimer originaux: {'Oui' if args.delete else 'Non'}")
    logger.info(f"  Ignorer existants: {'Oui' if skip_existing else 'Non'}")
    logger.info("="*60 + "\n")
    
    # Lancer la conversion
    find_and_convert_heic_files(
        root_dir=args.input,
        output_dir=args.output,
        quality=quality,
        delete_original=args.delete,
        max_workers=max_workers,
        skip_existing=skip_existing
    )


if __name__ == "__main__":
    main()

