import cv2
import os
from pathlib import Path
from tqdm import tqdm

def enhance_image(img, sr_model):
    """Workflow d'amélioration : Denoise -> SuperResolution -> Contrast -> Sharpen"""
    # 1. Réduction du bruit (pour supprimer le grain de la photo)
    denoised = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)

    # 2. Super Résolution IA (Upscale x4)
    # C'est ici que la magie de l'IA opère
    try:
        upscaled = sr_model.upsample(denoised)
    except Exception as e:
        print(f"Erreur SR: {e}. Utilisation du redimensionnement classique.")
        h, w = img.shape[:2]
        upscaled = cv2.resize(denoised, (w*4, h*4), interpolation=cv2.INTER_LANCZOS4)

    # 3. Correction Contrast/Lumière (CLAHE)
    lab = cv2.cvtColor(upscaled, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    cl = clahe.apply(l)
    enhanced = cv2.cvtColor(cv2.merge((cl,a,b)), cv2.COLOR_LAB2BGR)

    # 4. Sharpening (Netteté finale)
    gaussian = cv2.GaussianBlur(enhanced, (0, 0), 3)
    final = cv2.addWeighted(enhanced, 1.5, gaussian, -0.5, 0)
    
    return final

def main():
    # Configuration
    path_str = input("Entrez le chemin du dossier images : ").strip('"').strip()
    input_dir = Path(path_str)
    model_path = "models/EDSR_x4.pb" # Assure-toi que le fichier est bien ici

    if not input_dir.exists():
        print("Erreur: Le dossier n'existe pas.")
        return

    output_dir = input_dir / "enhanced_output"
    output_dir.mkdir(exist_ok=True)

    # Initialisation du modèle IA OpenCV
    print("Initialisation de l'IA (EDSR)...")
    sr = cv2.dnn_superres.DnnSuperResImpl_create()
    if os.path.exists(model_path):
        sr.readModel(model_path)
        sr.setModel("edsr", 4)
    else:
        print(f"ALERTE: Modèle {model_path} introuvable. On continue sans IA.")

    # Liste des images
    images = [f for f in input_dir.iterdir() if f.suffix.lower() in ['.jpg', '.jpeg', '.png']]
    print(f"Traitement de {len(images)} images en cours...")

    for img_path in tqdm(images):
        img = cv2.imread(str(img_path))
        if img is not None:
            # On applique le traitement
            result = enhance_image(img, sr)
            # Sauvegarde haute qualité
            cv2.imwrite(str(output_dir / img_path.name), result, [cv2.IMWRITE_JPEG_QUALITY, 95])

    print(f"\n✅ Bravo ! Tes 800 images ont été améliorées dans : {output_dir}")

if __name__ == "__main__":
    main()