"""
Outil avancé de traitement d'images avec options étendues
"""

import cv2
import numpy as np
from pathlib import Path
from modules.enhancer import ImageProcessor
from config import config
import argparse


class AdvancedImageProcessor:
    """Processeur avancé avec plus d'options"""

    def __init__(self):
        self.ai_processor = None

    def apply_filters(self, img, filters):
        """Applique des filtres personnalisés"""
        result = img.copy()

        # Denoising
        if filters.get('denoise', True):
            result = cv2.fastNlMeansDenoisingColored(
                result, None,
                filters.get('denoise_h', 10),
                filters.get('denoise_hcolor', 10),
                filters.get('denoise_template', 7),
                filters.get('denoise_search', 21)
            )

        # Deblur (si activé)
        if filters.get('deblur', False):
            kernel = np.ones((3, 3), np.float32) / 9
            result = cv2.filter2D(result, -1, kernel)

        # Auto contrast
        if filters.get('auto_contrast', True):
            lab = cv2.cvtColor(result, cv2.COLOR_BGR2LAB)
            l, a, b = cv2.split(lab)
            clahe = cv2.createCLAHE(
                clipLimit=filters.get('clahe_clip', 2.0),
                tileGridSize=filters.get('clahe_tiles', (8, 8))
            )
            cl = clahe.apply(l)
            result = cv2.cvtColor(cv2.merge((cl, a, b)), cv2.COLOR_LAB2BGR)

        # Sharpening
        if filters.get('sharpen', True):
            gaussian = cv2.GaussianBlur(result, (0, 0), filters.get('sharpen_sigma', 3))
            result = cv2.addWeighted(result, 1.5, gaussian, -0.5, 0)

        # Color enhancement (saturation)
        if filters.get('enhance_color', False):
            hsv = cv2.cvtColor(result, cv2.COLOR_BGR2HSV)
            h, s, v = cv2.split(hsv)
            s = cv2.multiply(s, filters.get('saturation_factor', 1.2))
            result = cv2.cvtColor(cv2.merge((h, s, v)), cv2.COLOR_HSV2BGR)

        return result

    def process_single_image(self, input_path, output_path, mode='ai', quality=95, **filters):
        """Traite une seule image avec options personnalisées"""

        img = cv2.imread(str(input_path))
        if img is None:
            raise ValueError(f"Impossible de lire l'image : {input_path}")

        print(f"📸 Traitement de {input_path.name}...")

        if mode == 'ai':
            if self.ai_processor is None:
                print("⚙️ Initialisation IA...")
                self.ai_processor = ImageProcessor()

            result = self.ai_processor.process_ai_workflow(input_path)

            # Appliquer des filtres supplémentaires si demandé
            if filters:
                result = self.apply_filters(result, filters)

        else:
            result = self.apply_filters(img, filters)

            # Upscale
            if filters.get('upscale', True):
                scale = filters.get('scale', 4)
                h, w = result.shape[:2]
                result = cv2.resize(result, (w * scale, h * scale), interpolation=cv2.INTER_LANCZOS4)

        # Sauvegarder
        cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, quality])
        print(f"✅ Sauvegardé : {output_path.name}")

    def batch_process(self, input_dir, output_dir=None, mode='ai', quality=95, **filters):
        """Traite un dossier d'images"""

        input_path = Path(input_dir)
        if not input_path.exists():
            raise ValueError(f"Dossier introuvable : {input_dir}")

        if output_dir is None:
            output_path = input_path / "enhanced_output"
        else:
            output_path = Path(output_dir)

        output_path.mkdir(exist_ok=True)

        # Trouver les images
        images = [f for f in input_path.iterdir() if f.suffix.lower() in config.SUPPORTED_FORMATS]

        if not images:
            print("❌ Aucune image trouvée!")
            return

        print(f"\n📊 {len(images)} images à traiter")
        print(f"🎯 Mode : {mode.upper()}")
        print(f"📁 Dossier de sortie : {output_path}\n")

        for idx, img_path in enumerate(images, 1):
            try:
                output_file = output_path / f"{img_path.stem}_enhanced{img_path.suffix}"
                print(f"[{idx}/{len(images)}] ", end="")
                self.process_single_image(img_path, output_file, mode, quality, **filters)
            except Exception as e:
                print(f"❌ Erreur sur {img_path.name}: {e}")

        print(f"\n✅ Traitement terminé ! {len(images)} images dans {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Outil avancé de traitement d'images")

    parser.add_argument("input", help="Dossier ou image d'entrée")
    parser.add_argument("-o", "--output", help="Dossier de sortie")
    parser.add_argument("-m", "--mode", choices=['ai', 'classical'], default='ai',
                        help="Mode de traitement (defaut: ai)")
    parser.add_argument("-q", "--quality", type=int, default=95,
                        help="Qualité JPEG 70-100 (defaut: 95)")
    parser.add_argument("--scale", type=int, default=4,
                        help="Facteur d'upscale 2/4/8 (defaut: 4)")

    # Filtres
    parser.add_argument("--no-denoise", action="store_true", help="Désactiver le denoising")
    parser.add_argument("--deblur", action="store_true", help="Activer le débruitage")
    parser.add_argument("--enhance-color", action="store_true", help="Améliorer les couleurs")
    parser.add_argument("--saturation", type=float, default=1.2,
                        help="Facteur de saturation (defaut: 1.2)")

    args = parser.parse_args()

    # Construire les filtres
    filters = {
        'denoise': not args.no_denoise,
        'deblur': args.deblur,
        'enhance_color': args.enhance_color,
        'saturation_factor': args.saturation,
        'upscale': True,
        'scale': args.scale
    }

    processor = AdvancedImageProcessor()
    input_path = Path(args.input)

    # Traiter une seule image ou un dossier
    if input_path.is_file():
        output_file = args.output or f"{input_path.stem}_enhanced{input_path.suffix}"
        processor.process_single_image(
            input_path,
            Path(output_file),
            mode=args.mode,
            quality=args.quality,
            **filters
        )
    else:
        processor.batch_process(
            input_path,
            args.output,
            mode=args.mode,
            quality=args.quality,
            **filters
        )


if __name__ == "__main__":
    main()
