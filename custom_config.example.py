"""
Configuration personnalisée
Copiez ce fichier et renommez-le en 'custom_config.py'
Modifiez les valeurs selon vos besoins
"""

from config import Config


class CustomConfig(Config):
    """Vos préférences personnalisées"""

    # Exemple : Mode classique par défaut (plus rapide)
    # DEFAULT_MODE = "classical"

    # Exemple : Qualité JPEG plus basse pour des fichiers plus petits
    # DEFAULT_JPEG_QUALITY = 85

    # Exemple : Tiles plus petites pour moins de VRAM
    # TILE_SIZE = 200

    # Exemple : Ne pas utiliser le GPU même si disponible
    # USE_GPU_IF_AVAILABLE = False

    # Exemple : Upscale x2 au lieu de x4
    # UPSCALE_FACTOR = 2
