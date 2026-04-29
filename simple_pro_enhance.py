"""
Enhancement Professionnel - Version simplifiée
Traitement robuste sans tqdm
"""
import cv2
import numpy as np
from pathlib import Path
import sys

def professional_enhance(img):
    """Pipeline professionnel pour qualité studio"""

    print(f"  Dimensions originales: {img.shape}")

    # 1. Upscale hybride x4
    h, w = img.shape[:2]
    target_size = (w * 4, h * 4)

    upscaled_lanczos = cv2.resize(img, target_size, interpolation=cv2.INTER_LANCZOS4)
    upscaled_cubic = cv2.resize(img, target_size, interpolation=cv2.INTER_CUBIC)
    upscaled = cv2.addWeighted(upscaled_lanczos, 0.6, upscaled_cubic, 0.4, 0)

    print(f"  Dimensions apres upscale: {upscaled.shape}")

    # 2. Denoising progressif
    denoised = cv2.fastNlMeansDenoisingColored(upscaled, None, 5, 5, 7, 21)

    # 3. Enhancement couleurs/contraste
    lab = cv2.cvtColor(denoised, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    l = clahe.apply(l)

    enhanced = cv2.cvtColor(cv2.merge([l, a, b]), cv2.COLOR_LAB2BGR)

    # 4. Sharpening multi-passes
    gaussian1 = cv2.GaussianBlur(enhanced, (0, 0), 1.0)
    sharpened1 = cv2.addWeighted(enhanced, 1.7, gaussian1, -0.7, 0)

    gaussian2 = cv2.GaussianBlur(sharpened1, (0, 0), 2.0)
    sharpened2 = cv2.addWeighted(sharpened1, 1.5, gaussian2, -0.5, 0)

    # Sharpening local
    kernel_sharp = np.array([[-1, -1, -1], [-1, 9, -1], [-1, -1, -1]])
    sharpened3 = cv2.filter2D(sharpened2, -1, kernel_sharp)

    result = cv2.addWeighted(sharpened2, 0.7, sharpened3, 0.3, 0)

    return result


def main():
    input_folder = Path("input")
    output_folder = Path("input/enhanced_professional")
    output_folder.mkdir(exist_ok=True)

    images = list(input_folder.glob("*.jpg"))
    images += list(input_folder.glob("*.png"))

    if not images:
        print("Aucune image trouvée!")
        return

    print("=" * 60)
    print("   ENHANCEMENT PROFESSIONNEL")
    print("=" * 60)
    print(f"Images à traiter: {len(images)}")
    print("=" * 60)
    print()

    for idx, img_path in enumerate(images, 1):
        try:
            print(f"[{idx}/{len(images)}] {img_path.name}")

            img = cv2.imread(str(img_path))
            if img is None:
                print("  ERREUR: Lecture impossible")
                continue

            result = professional_enhance(img)

            output_file = output_folder / f"{img_path.stem}_pro{img_path.suffix}"
            cv2.imwrite(str(output_file), result, [cv2.IMWRITE_JPEG_QUALITY, 100])

            file_size = output_file.stat().st_size / (1024 * 1024)
            print(f"  OK: {output_file.name} ({file_size:.1f} MB)")
            print()

        except Exception as e:
            print(f"  ERREUR: {e}")
            print()

    print("=" * 60)
    print("TERMINE!")
    print(f"Dossier: {output_folder.absolute()}")
    print("=" * 60)


if __name__ == "__main__":
    main()
