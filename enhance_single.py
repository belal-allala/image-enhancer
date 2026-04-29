import cv2
import numpy as np
from pathlib import Path

def enhance(img):
    print("  1. Upscale x4...")
    h, w = img.shape[:2]
    target = (w*4, h*4)
    upscaled = cv2.resize(img, target, cv2.INTER_LANCZOS4)

    print("  2. Denoising...")
    denoised = cv2.fastNlMeansDenoisingColored(upscaled, None, 5, 5, 7, 21)

    print("  3. Enhancement contraste...")
    lab = cv2.cvtColor(denoised, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    clahe = cv2.createCLAHE(3.0, (8, 8))
    l = clahe.apply(l)

    enhanced = cv2.cvtColor(cv2.merge([l, a, b]), cv2.COLOR_LAB2BGR)

    print("  4. Sharpening...")
    gaussian = cv2.GaussianBlur(enhanced, (0, 0), 1.5)
    sharpened = cv2.addWeighted(enhanced, 1.5, gaussian, -0.5, 0)

    print("  5. Finalisation...")
    return sharpened

# Votre image specifique
img_path = Path("input/20260425_135418.jpg")

print("="*50)
print("ENHANCEMENT PROFESSIONNEL")
print("="*50)
print(f"Image: {img_path.name}")
print()

if not img_path.exists():
    print("ERREUR: Image non trouvee!")
else:
    print("Chargement de l'image...")
    img = cv2.imread(str(img_path))

    if img is None:
        print("ERREUR: Lecture impossible")
    else:
        print(f"Dimensions originales: {img.shape}")
        print()
        print("Debut du traitement...")
        print()

        result = enhance(img)

        output_folder = Path("input")
        output_folder.mkdir(exist_ok=True)
        output_path = output_folder / f"{img_path.stem}_PRO_FINAL{img_path.suffix}"

        print()
        print(f"Sauvegarde: {output_path.name}")
        cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, 100])

        file_size = output_path.stat().st_size / (1024 * 1024)
        print(f"Taille: {file_size:.1f} MB")
        print(f"Dimensions finales: {result.shape}")
        print()
        print("="*50)
        print("SUCCES!")
        print("="*50)
        print(f"Fichier: {output_path.absolute()}")
