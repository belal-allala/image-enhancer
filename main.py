import cv2
import os
import torch
from pathlib import Path
from tqdm import tqdm
from modules.enhancer import ImageProcessor

def enhance_with_opencv(img):
    """Fallback enhancement avec OpenCV classique"""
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

def main():
    print("=" * 60)
    print("🚀 IMAGE ENHANCER - IA POWERED")
    print("=" * 60)

    # Configuration
    path_str = input("\n📁 Entrez le chemin du dossier contenant les images : ").strip('"').strip()
    input_dir = Path(path_str)

    if not input_dir.exists():
        print("❌ Erreur: Le dossier n'existe pas.")
        return

    # Choix du mode
    print("\n🎯 Choisissez le mode de traitement :")
    print("1. Mode IA (Recommandé) - Real-ESRGAN + GFPGAN")
    print("2. Mode Classique - OpenCV uniquement (plus rapide)")
    mode = input("Votre choix (1 ou 2) : ").strip()

    output_dir = input_dir / "enhanced_output"
    output_dir.mkdir(exist_ok=True)

    # Liste des images
    valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']
    images = [f for f in input_dir.iterdir() if f.suffix.lower() in valid_extensions]

    if not images:
        print("❌ Aucune image trouvée dans le dossier.")
        return

    print(f"\n📊 {len(images)} images trouvées.")

    # Traitement
    if mode == "1":
        print("\n⚙️ Initialisation des modèles IA (Real-ESRGAN + GFPGAN)...")
        processor = ImageProcessor()

        print("\n✨ Traitement en cours (Mode IA)...")
        for img_path in tqdm(images, desc="Amélioration"):
            try:
                result = processor.process_ai_workflow(img_path)
                ext = img_path.suffix or '.jpg'
                output_path = output_dir / f"{img_path.stem}_enhanced{ext}"
                cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, 95])
            except Exception as e:
                print(f"\n⚠️ Erreur sur {img_path.name}: {e}")

    else:
        print("\n✨ Traitement en cours (Mode Classique)...")
        for img_path in tqdm(images, desc="Amélioration"):
            img = cv2.imread(str(img_path))
            if img is not None:
                result = enhance_with_opencv(img)
                ext = img_path.suffix or '.jpg'
                output_path = output_dir / f"{img_path.stem}_enhanced{ext}"
                cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, 95])

    print(f"\n✅ Traitement terminé ! Images sauvegardées dans : {output_dir}")
    print("=" * 60)

if __name__ == "__main__":
    main()
