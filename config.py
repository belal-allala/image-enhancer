"""
Configuration pour Image Enhancer
Modifiez ces valeurs selon vos préférences
"""

class Config:
    """Configuration principale de l'application"""

    # Mode de traitement par défaut
    DEFAULT_MODE = "ai"  # "ai" ou "classical"

    # Qualité JPEG par défaut (70-100)
    DEFAULT_JPEG_QUALITY = 95

    # Facteur d'upscale (2, 4, ou 8)
    UPSCALE_FACTOR = 4

    # GPU Settings
    USE_GPU_IF_AVAILABLE = True
    GPU_HALF_PRECISION = True  # Utilise moins de VRAM mais peut réduire la qualité

    # Traitement par lot
    TILE_SIZE = 400  # Taille des tiles pour le traitement (0 pour désactiver)
    TILE_PAD = 10

    # Formats d'image supportés
    SUPPORTED_FORMATS = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']

    # Dossiers
    OUTPUT_FOLDER_NAME = "enhanced_output"
    WEIGHTS_FOLDER = "weights"

    # Téléchargement des modèles
    AUTO_DOWNLOAD_MODELS = True
    SHOW_DOWNLOAD_PROGRESS = True

    # Enhancement OpenCV (Mode classique)
    OPENCV_DENOISE_H = 10
    OPENCV_DENOISE_HCOLOR = 10
    OPENCV_DENOISE_TEMPLATE_WINDOW_SIZE = 7
    OPENCV_DENOISE_SEARCH_WINDOW_SIZE = 21
    OPENCV_CLAHE_CLIP_LIMIT = 2.0
    OPENCV_CLAHE_TILE_GRID_SIZE = (8, 8)
    OPENCV_SHARPEN_SIGMA = 3

    # URLs des modèles (officielles)
    REAL_ESRGAN_URL = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth"
    GFPGAN_URL = "https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.3.pth"

    # Interface
    GUI_THEME = "dark"  # "dark" ou "light"
    GUI_WINDOW_SIZE = "600x500"

    # Logging
    LOG_LEVEL = "INFO"  # "DEBUG", "INFO", "WARNING", "ERROR"
    SAVE_LOGS = False
    LOG_FILE = "image_enhancer.log"

    @classmethod
    def display(cls):
        """Affiche la configuration actuelle"""
        print("\n" + "=" * 60)
        print("📋 CONFIGURATION ACTUELLE")
        print("=" * 60)
        print(f"Mode par défaut : {cls.DEFAULT_MODE}")
        print(f"Qualité JPEG : {cls.DEFAULT_JPEG_QUALITY}%")
        print(f"Facteur d'upscale : x{cls.UPSCALE_FACTOR}")
        print(f"Utilisation GPU : {cls.USE_GPU_IF_AVAILABLE}")
        print(f"Taille des tiles : {cls.TILE_SIZE}")
        print(f"Formats supportés : {', '.join(cls.SUPPORTED_FORMATS)}")
        print("=" * 60 + "\n")


# Chargement de la configuration personnalisée (optionnel)
try:
    from custom_config import CustomConfig
    config = CustomConfig()
except ImportError:
    config = Config()


if __name__ == "__main__":
    Config.display()
