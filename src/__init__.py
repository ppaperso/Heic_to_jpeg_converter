"""
Convertisseur HEIC vers JPEG - Package principal

Ce package contient les modules pour convertir des fichiers HEIC en JPEG
avec traitement parallèle, logging complet et configuration centralisée.

Modules:
    - app_img_converter: Convertisseur principal avec traitement parallèle
    - config: Configuration centralisée avec profils prédéfinis
    - run_with_config: Script d'utilisation avancée avec CLI

Utilisation:
    >>> from src.app_img_converter import find_and_convert_heic_files
    >>> find_and_convert_heic_files(
    ...     root_folder="./images",
    ...     output_folder="./output",
    ...     quality=90,
    ...     max_workers=4
    ... )

Version: 2.0
Auteur: Optimisé par Augment Agent
"""

__version__ = "2.0"
__author__ = "Augment Agent"
__all__ = [
    "app_img_converter",
    "config",
    "run_with_config",
]

