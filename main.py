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
    print("IMAGE ENHANCER - IA POWERED")
    print("=" * 60)
    print("\nCe programme va:")
    print("1. Analyser votre dossier d'images")
    print("2. Traiter chaque image avec l'IA")
    print("3. Creer un sous-dossier 'enhanced_output' dans votre dossier")
    print("4. Sauvegarder les resultats dans ce sous-dossier")
    print("=" * 60)

    # Configuration
    print("\n" + "=" * 60)
    print("IMPORTANT: Si votre chemin contient des espaces, utilisez des guillemets")
    print('Exemple: "C:\\Mes Photos\\Vacances" ou C:\\MesPhotos\\Vacances')
    print("=" * 60)

    path_str = input("Entrez le chemin du dossier contenant les images : ").strip()

    # Enlever les guillemets si présents
    if path_str.startswith('"') and path_str.endswith('"'):
        path_str = path_str[1:-1]
    elif path_str.startswith("'") and path_str.endswith("'"):
        path_str = path_str[1:-1]

    input_dir = Path(path_str)

    # Vérification plus robuste
    if not input_dir.exists():
        print(f"\n[ERREUR] Le dossier n'existe pas: {input_dir}")
        print("\n[CONSEILS]:")
        print("1. Vérifiez que le chemin est correct")
        print("2. Utilisez des guillemets si le chemin contient des espaces:")
        print(f'   Exemple: "{path_str}"')
        print("3. Ou renommez le dossier pour enlever les espaces")
        print("4. Ou copiez vos images dans: input/")
        return

    if not input_dir.is_dir():
        print(f"\n[ERREUR] Ce n'est pas un dossier: {input_dir}")
        print(f"[INFO] C'est peut-être un fichier? Chemin: {input_dir}")
        return

    # Choix du mode
    print("\n" + "=" * 60)
    print("Choisissez le mode de traitement :")
    print("=" * 60)
    print("1. Mode IA (Recommande) - Real-ESRGAN + GFPGAN")
    print("   => Meilleure qualite, traitement plus lent")
    print("2. Mode Classique - OpenCV uniquement")
    print("   => Traitement rapide, qualite correcte")
    print("=" * 60)
    mode = input("Votre choix (1 ou 2) : ").strip()

    # Creation du sous-dossier de sortie DANS le dossier original
    output_dir = input_dir / "enhanced_output"
    output_dir.mkdir(exist_ok=True)

    print(f"\n[INFO] Dossier source: {input_dir}")
    print(f"[INFO] Dossier de sortie: {output_dir}")

    # Liste des images
    valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']
    images = []
    for f in input_dir.iterdir():
        if f.is_file() and f.suffix.lower() in valid_extensions:
            images.append(f)

    if not images:
        print(f"\n[ERROR] Aucune image trouvee dans {input_dir}")
        print(f"[INFO] Extensions supportees: {', '.join(valid_extensions)}")
        return

    print(f"\n[INFO] {len(images)} image(s) trouvee(s)")

    # Affichage des fichiers trouves
    print("[INFO] Fichiers a traiter:")
    for img in images[:5]:  # Affiche max 5 fichiers
        print(f"  - {img.name}")
    if len(images) > 5:
        print(f"  ... et {len(images) - 5} autre(s)")

    # Confirmation
    print("\n" + "=" * 60)
    confirm = input(f"Traiter {len(images)} images? (o/n): ").strip().lower()
    if confirm not in ['o', 'oui', 'y', 'yes']:
        print("[INFO] Operation annulee.")
        return

    # Traitement
    success_count = 0
    error_count = 0

    if mode == "1":
        print("\n[INFO] Initialisation des modeles IA (Real-ESRGAN + GFPGAN)...")
        try:
            processor = ImageProcessor()
        except Exception as e:
            print(f"[ERROR] Erreur lors de l'initialisation IA: {e}")
            print("[INFO] Veuillez verifier que les modeles sont installes")
            return

        print("\n[INFO] Traitement en cours (Mode IA)...")
        print("=" * 60)

        for img_path in tqdm(images, desc="Amelioration"):
            try:
                result = processor.process_ai_workflow(img_path)
                ext = img_path.suffix or '.jpg'
                output_path = output_dir / f"{img_path.stem}_enhanced{ext}"
                cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, 95])
                success_count += 1
            except Exception as e:
                error_count += 1
                tqdm.write(f"[WARNING] Erreur sur {img_path.name}: {e}")

    else:
        print("\n[INFO] Traitement en cours (Mode Classique)...")
        print("=" * 60)

        for img_path in tqdm(images, desc="Amelioration"):
            try:
                img = cv2.imread(str(img_path))
                if img is not None:
                    result = enhance_with_opencv(img)
                    ext = img_path.suffix or '.jpg'
                    output_path = output_dir / f"{img_path.stem}_enhanced{ext}"
                    cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, 95])
                    success_count += 1
                else:
                    error_count += 1
                    tqdm.write(f"[WARNING] Impossible de lire {img_path.name}")
            except Exception as e:
                error_count += 1
                tqdm.write(f"[WARNING] Erreur sur {img_path.name}: {e}")

    # Resume
    print("\n" + "=" * 60)
    print("TRAITEMENT TERMINE")
    print("=" * 60)
    print(f"Succes: {success_count}/{len(images)} images traitees")
    if error_count > 0:
        print(f"Erreurs: {error_count}/{len(images)} images")
    print(f"\nResultats sauvegardes dans: {output_dir}")
    print("=" * 60)

if __name__ == "__main__":
    main()
