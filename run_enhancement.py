"""
Script pour lancer le traitement automatique des images
"""
import sys
from pathlib import Path

# Configurer l'encodage UTF-8
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

# Simuler les entrées utilisateur
input_folder = Path("input").absolute()

print("=" * 60)
print("   LANCEMENT AUTOMATIQUE - IMAGE ENHANCER")
print("=" * 60)
print(f"Dossier source : {input_folder}")
print(f"Images trouvees : {len(list(input_folder.glob('*.jpg')))}")
print("=" * 60)
print()

# Choisir le mode (Classique pour être rapide)
print("Mode selectionne : CLASSIQUE (rapide)")
print("Note: Pour la meilleure qualite, utilisez le mode IA dans gui.py")
print()

# Importer et lancer
import cv2
from tqdm import tqdm

def enhance_with_opencv(img):
    """Enhancement avec OpenCV classique"""
    # 1. Réduction du bruit
    denoised = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)

    # 2. Upscale x4
    h, w = img.shape[:2]
    upscaled = cv2.resize(denoised, (w*4, h*4), interpolation=cv2.INTER_LANCZOS4)

    # 3. Correction Contrast/Lumière (CLAHE)
    lab = cv2.cvtColor(upscaled, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    cl = clahe.apply(l)
    enhanced = cv2.cvtColor(cv2.merge((cl,a,b)), cv2.COLOR_LAB2BGR)

    # 4. Sharpening
    gaussian = cv2.GaussianBlur(enhanced, (0, 0), 3)
    final = cv2.addWeighted(enhanced, 1.5, gaussian, -0.5, 0)

    return final

# Créer le dossier de sortie
output_dir = input_folder / "enhanced_output"
output_dir.mkdir(exist_ok=True)

# Trouver les images
images = list(input_folder.glob("*.jpg"))
images += list(input_folder.glob("*.png"))
images += list(input_folder.glob("*.jpeg"))

print(f"Debut du traitement de {len(images)} images...")
print()

# Traiter les images
for img_path in tqdm(images, desc="Amélioration"):
    img = cv2.imread(str(img_path))
    if img is not None:
        result = enhance_with_opencv(img)
        output_path = output_dir / f"{img_path.stem}_enhanced{img_path.suffix}"
        cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, 95])

print()
print("TRAITEMENT TERMINE !")
print(f"Images ameliorees sauvegardees dans : {output_dir}")
print()
print("=" * 60)
print("RESUME")
print("=" * 60)
print(f"Images traitees : {len(images)}")
print(f"Upscale : x4")
print(f"Ameliorations : Denoise + Contrast + Sharpening")
print(f"Qualite : 95%")
print("=" * 60)
print()
