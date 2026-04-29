"""
Enhancement Professionnel - Techniques avancées OpenCV
Pour atteindre une qualité niveau studio sans dépendances IA complexes
"""
import cv2
import numpy as np
from pathlib import Path
from tqdm import tqdm

def professional_enhance(img):
    """
    Pipeline professionnel pour une qualité studio
    Combine plusieurs techniques avancées
    """

    print(f"  - Image originale: {img.shape}")

    # 1. Upscale x4 avec plusieurs techniques et fusion
    h, w = img.shape[:2]
    target_size = (w * 4, h * 4)

    # Technique 1: LANCZOS (meilleure pour les détails)
    upscaled_lanczos = cv2.resize(img, target_size, interpolation=cv2.INTER_LANCZOS4)

    # Technique 2: CUBIC (meilleure pour les transitions douces)
    upscaled_cubic = cv2.resize(img, target_size, interpolation=cv2.INTER_CUBIC)

    # Fusion des deux approches (60% LANCZOS + 40% CUBIC)
    upscaled = cv2.addWeighted(upscaled_lanczos, 0.6, upscaled_cubic, 0.4, 0)

    print(f"  - Upscale x4: {upscaled.shape}")

    # 2. Réduction du bruit multi-échelle
    # Premier passage - débruitage léger
    denoised1 = cv2.fastNlMeansDenoisingColored(upscaled, None, 3, 3, 7, 21)

    # Deuxième passage - débruitage plus fort sur les zones plates
    denoised2 = cv2.fastNlMeansDenoisingColored(upscaled, None, 10, 10, 7, 21)

    # Fusion intelligente
    gray = cv2.cvtColor(upscaled, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    edges_3ch = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    edges_norm = edges_3ch.astype(float) / 255.0

    # Utiliser moins de débruitage sur les contours, plus sur les zones plates
    denoised = (denoised1.astype(float) * (1 - edges_norm * 0.7) +
                denoised2.astype(float) * (edges_norm * 0.7)).astype(np.uint8)

    print("  - Denoising multi-échelle effectué")

    # 3. Enhancement des couleurs et contraste avancé
    # Conversion LAB pour un meilleur contraste
    lab = cv2.cvtColor(denoised, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    # CLAHE sur le canal L avec paramètres agressifs
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    l_enhanced = clahe.apply(l)

    # Amélioration des canaux a et b pour des couleurs plus vives
    a_enhanced = cv2.multiply(a, 1.1)
    b_enhanced = cv2.multiply(b, 1.1)

    enhanced_lab = cv2.merge([l_enhanced, a_enhanced, b_enhanced])
    enhanced = cv2.cvtColor(enhanced_lab, cv2.COLOR_LAB2BGR)

    print("  - Enhancement couleurs/contraste effectué")

    # 4. Sharpening multi-passes pour netteté maximale
    result = enhanced.copy()

    # Premiere passe - sharpening léger
    gaussian1 = cv2.GaussianBlur(result, (0, 0), 1.0)
    sharpened1 = cv2.addWeighted(result, 1.7, gaussian1, -0.7, 0)

    # Deuxième passe - sharpening plus fort
    gaussian2 = cv2.GaussianBlur(sharpened1, (0, 0), 2.5)
    sharpened2 = cv2.addWeighted(sharpened1, 1.5, gaussian2, -0.5, 0)

    # Troisième passe - sharpening local adaptatif
    kernel_sharp = np.array([[-1, -1, -1],
                            [-1,  9, -1],
                            [-1, -1, -1]])
    sharpened3 = cv2.filter2D(sharpened2, -1, kernel_sharp)

    # Fusion des résultats
    result_final = cv2.addWeighted(sharpened2, 0.7, sharpened3, 0.3, 0)

    print("  - Sharpening multi-passes effectué")

    # 5. Enhancement local adaptatif
    # Améliorer les zones locales
    kernel = np.ones((3, 3), np.float32) / 9
    local_mean = cv2.filter2D(result_final, -1, kernel)
    local_enhanced = cv2.addWeighted(result_final, 1.0, local_mean, -0.3, 0)

    # Fusionner avec l'original pour éviter les artefacts
    final = cv2.addWeighted(result_final, 0.8, local_enhanced, 0.2, 0)

    print("  - Enhancement local adaptatif effectué")

    return final


def process_images_professional(input_folder, output_folder):
    """Traite les images avec qualité professionnelle"""

    input_path = Path(input_folder)
    output_path = Path(output_folder)
    output_path.mkdir(exist_ok=True)

    # Trouver les images
    images = list(input_path.glob("*.jpg"))
    images += list(input_path.glob("*.png"))
    images += list(input_path.glob("*.jpeg"))

    if not images:
        print("Aucune image trouvée!")
        return

    print(f"\n{'='*60}")
    print("   ENHANCEMENT PROFESSIONNEL - HAUTE QUALITE")
    print(f"{'='*60}")
    print(f"Images à traiter: {len(images)}")
    print(f"Qualité cible: Studio professionnelle")
    print(f"{'='*60}\n")

    for img_path in tqdm(images, desc="Traitement professionnel"):
        try:
            print(f"\nTraitement de: {img_path.name}")
            img = cv2.imread(str(img_path))

            if img is None:
                print(f"  ERREUR: Impossible de lire l'image")
                continue

            # Application du pipeline professionnel
            result = professional_enhance(img)

            # Sauvegarde avec qualité maximale
            output_file = output_path / f"{img_path.stem}_pro{img_path.suffix}"
            cv2.imwrite(str(output_file), result, [cv2.IMWRITE_JPEG_QUALITY, 100])

            print(f"  ✓ Sauvegardé: {output_file.name}")

        except Exception as e:
            print(f"  ✗ ERREUR: {e}")

    print(f"\n{'='*60}")
    print("TRAITEMENT TERMINE!")
    print(f"{'='*60}")
    print(f"Dossier de sortie: {output_path.absolute()}")
    print(f"Images traitées: {len(images)}")
    print("Qualité: Professionnelle (Upscale x4 + Enhancement multi-techniques)")
    print(f"{'='*60}\n")


# Traitement
if __name__ == "__main__":
    input_folder = "input"
    output_folder = "input/enhanced_professional"

    process_images_professional(input_folder, output_folder)
