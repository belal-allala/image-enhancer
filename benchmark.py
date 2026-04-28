"""
Utilitaire de benchmark pour comparer les performances
"""

import time
import cv2
from pathlib import Path
from modules.enhancer import ImageProcessor
import numpy as np
from config import config


def benchmark_opencv():
    """Teste le mode classique OpenCV"""

    # Créer une image test
    test_img = np.random.randint(0, 255, (500, 500, 3), dtype=np.uint8)

    print("🧪 Benchmark Mode Classique (OpenCV)")
    print("-" * 50)

    start = time.time()

    # Denoise
    denoised = cv2.fastNlMeansDenoisingColored(test_img, None, 10, 10, 7, 21)

    # Upscale
    h, w = test_img.shape[:2]
    upscaled = cv2.resize(denoised, (w * 4, h * 4), interpolation=cv2.INTER_LANCZOS4)

    # CLAHE
    lab = cv2.cvtColor(upscaled, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    cl = clahe.apply(l)
    enhanced = cv2.cvtColor(cv2.merge((cl, a, b)), cv2.COLOR_LAB2BGR)

    # Sharpen
    gaussian = cv2.GaussianBlur(enhanced, (0, 0), 3)
    final = cv2.addWeighted(enhanced, 1.5, gaussian, -0.5, 0)

    elapsed = time.time() - start

    print(f"✅ Temps : {elapsed:.3f} secondes")
    print(f"📏 Taille finale : {final.shape}")

    return elapsed


def benchmark_ai():
    """Teste le mode IA"""

    print("\n🧪 Benchmark Mode IA (Real-ESRGAN + GFPGAN)")
    print("-" * 50)

    print("⚙️ Initialisation IA...")
    start_init = time.time()
    processor = ImageProcessor()
    init_time = time.time() - start_init

    print(f"⚙️ Initialisation : {init_time:.3f} secondes")

    # Créer une image test
    test_img_path = Path("test_benchmark.jpg")
    test_img = np.random.randint(0, 255, (500, 500, 3), dtype=np.uint8)
    cv2.imwrite(str(test_img_path), test_img)

    print("🖼️ Traitement IA...")
    start = time.time()

    try:
        result = processor.process_ai_workflow(test_img_path)
        elapsed = time.time() - start

        print(f"✅ Temps : {elapsed:.3f} secondes")
        print(f"📏 Taille finale : {result.shape}")

        # Nettoyer
        test_img_path.unlink()

        return elapsed, init_time
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return None, init_time


def run_full_benchmark():
    """Exécute un benchmark complet"""

    print("\n" + "=" * 60)
    print("🔬 BENCHMARK - IMAGE ENHANCER")
    print("=" * 60)
    print(f"🖥️  Configuration GPU/CPU : {'CUDA' if config.USE_GPU_IF_AVAILABLE else 'CPU only'}")
    print("=" * 60 + "\n")

    # Benchmark OpenCV
    opencv_time = benchmark_opencv()

    # Benchmark IA
    ai_result = benchmark_ai()
    if ai_result[0]:
        ai_time, init_time = ai_result

        print("\n" + "=" * 60)
        print("📊 RÉSUMÉ")
        print("=" * 60)
        print(f"Mode Classique : {opencv_time:.3f}s")
        print(f"Mode IA (init) : {init_time:.3f}s")
        print(f"Mode IA (traitement) : {ai_time:.3f}s")
        print(f"Mode IA (total) : {init_time + ai_time:.3f}s")
        print(f"\n⚡ Le mode IA est {ai_time / opencv_time:.1f}x plus lent")
        print("🎨 mais offre une qualité bien supérieure !")
        print("=" * 60 + "\n")


if __name__ == "__main__":
    run_full_benchmark()
