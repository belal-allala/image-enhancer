"""
Script pour le traitement HAUTE QUALITE avec IA
Utilise Real-ESRGAN + GFPGAN pour des résultats professionnels
"""
import sys
from pathlib import Path
import cv2
from tqdm import tqdm
import torch

# Verifier CUDA
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print("=" * 60)
print("   MODE IA - HAUTE QUALITE PROFESSIONNELLE")
print("=" * 60)
print(f"Device: {device}")
print(f"CUDA Available: {torch.cuda.is_available()}")
print("=" * 60)
print()

# Importer le processeur IA
try:
    from modules.enhancer import ImageProcessor
    print("Chargement des modeles IA... (Real-ESRGAN + GFPGAN)")
    print("Ceci peut prendre quelques minutes au premier lancement...")
    print()

    processor = ImageProcessor()
    print("Modeles IA charges avec succes!")
    print()

except Exception as e:
    print(f"ERREUR lors du chargement des IA: {e}")
    print("Assurez-vous que toutes les dependances sont installees.")
    sys.exit(1)

# Dossier de traitement
input_folder = Path("input")
output_folder = Path("input/enhanced_output_ai")
output_folder.mkdir(exist_ok=True)

# Trouver les images
images = list(input_folder.glob("*.jpg"))
images += list(input_folder.glob("*.png"))
images += list(input_folder.glob("*.jpeg"))

print(f"Images a traiter: {len(images)}")
print()

# Traitement avec IA
for img_path in tqdm(images, desc="Enhancement IA"):
    try:
        print(f"Traitement de: {img_path.name}")

        # Utiliser le processeur IA
        result = processor.process_ai_workflow(img_path)

        # Sauvegarder avec qualite maximale
        output_path = output_folder / f"{img_path.stem}_enhanced_ai{img_path.suffix}"
        cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, 100])

        print(f"Sauvegarde: {output_path.name}")
        print()

    except Exception as e:
        print(f"ERREUR sur {img_path.name}: {e}")
        print()

print()
print("=" * 60)
print("TRAITEMENT IA TERMINE!")
print("=" * 60)
print(f"Dossier de sortie: {output_folder.absolute()}")
print("Qualite: Professionnelle (Real-ESRGAN x4 + GFPGAN)")
print("=" * 60)
