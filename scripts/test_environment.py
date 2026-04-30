#!/usr/bin/env python3
"""
Script de test pour vérifier l'environnement Image Enhancer
"""

import sys
import os

def test_python_version():
    """Vérifie la version de Python"""
    print(f"Python Version: {sys.version}")
    version = sys.version_info
    if version.major == 3 and version.minor >= 11:
        print("✅ Python 3.11+ - Compatible")
        return True
    else:
        print("⚠️ Python < 3.11 - Certains packages peuvent ne pas fonctionner")
        return False

def test_dependencies():
    """Teste les dépendances principales"""
    print("\n📦 Test des dépendances:")

    dependencies = {
        'cv2': 'OpenCV',
        'numpy': 'NumPy',
        'torch': 'PyTorch',
        'PIL': 'Pillow',
        'tqdm': 'TQDM'
    }

    optional_dependencies = {
        'gfpgan': 'GFPGAN',
        'realesrgan': 'Real-ESRGAN',
        'basicsr': 'BasicSR',
        'facexlib': 'FaceXLib'
    }

    all_ok = True

    for module, name in dependencies.items():
        try:
            __import__(module)
            print(f"  ✅ {name}")
        except ImportError:
            print(f"  ❌ {name} - MANQUANT")
            all_ok = False

    print("\n📦 Dépendances IA (optionnelles):")
    for module, name in optional_dependencies.items():
        try:
            __import__(module)
            print(f"  ✅ {name}")
        except ImportError:
            print(f"  ⚠️ {name} - Non installé (mode IA indisponible)")

    return all_ok

def test_directories():
    """Teste les dossiers nécessaires"""
    print("\n📁 Test des dossiers:")

    directories = ['input', 'output', 'weights', 'logs']
    all_exist = True

    for directory in directories:
        if os.path.exists(directory):
            print(f"  ✅ {directory}/")
        else:
            print(f"  ⚠️ {directory}/ - Création...")
            try:
                os.makedirs(directory)
                print(f"  ✅ {directory}/ - Créé")
            except Exception as e:
                print(f"  ❌ {directory}/ - Erreur: {e}")
                all_exist = False

    return all_exist

def test_torch_gpu():
    """Teste le support GPU PyTorch"""
    print("\n🎮 Test GPU PyTorch:")
    try:
        import torch
        print(f"  PyTorch Version: {torch.__version__}")
        if torch.cuda.is_available():
            print(f"  ✅ CUDA disponible: {torch.cuda.get_device_name(0)}")
            return True
        else:
            print("  ℹ️ CUDA non disponible - Mode CPU")
            return False
    except ImportError:
        print("  ❌ PyTorch non installé")
        return False

def main():
    print("=" * 60)
    print("🧪 Test Environnement - Image Enhancer")
    print("=" * 60)

    results = {
        'Python': test_python_version(),
        'Dependencies': test_dependencies(),
        'Directories': test_directories(),
        'GPU': test_torch_gpu()
    }

    print("\n" + "=" * 60)
    print("📊 Résumé:")
    print("=" * 60)

    for test, result in results.items():
        status = "✅ OK" if result else "⚠️ WARNING"
        print(f"  {test}: {status}")

    if results['Dependencies'] and results['Directories']:
        print("\n🎉 Environnement prêt!")
        print("   Lancez: python main.py")
        return 0
    else:
        print("\n❌ Veuillez corriger les erreurs avant de continuer")
        return 1

if __name__ == "__main__":
    sys.exit(main())
