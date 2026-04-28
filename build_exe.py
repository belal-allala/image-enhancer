"""
Script de construction de l'exécutable Windows
Requiert: pip install pyinstaller

Usage: python build_exe.py
"""

import os
import subprocess
import sys

def build_executable():
    """Construit un exécutable Windows avec PyInstaller"""

    print("=" * 60)
    print("🔨 Construction de l'exécutable Windows")
    print("=" * 60)

    # Vérifier PyInstaller
    try:
        import PyInstaller
    except ImportError:
        print("❌ PyInstaller n'est pas installé.")
        print("Installation en cours...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

    print("\n📦 Construction de l'exécutable...")

    # Options PyInstaller
    pyinstaller_opts = [
        "pyinstaller",
        "--name=ImageEnhancer",
        "--onefile",  # Un seul fichier
        "--windowed",  # Pas de console (pour GUI)
        "--icon=icon.ico" if os.path.exists("icon.ico") else "",
        "--add-data=modules;modules",  # Inclure les modules
        "--hidden-import=cv2",
        "--hidden-import=torch",
        "--hidden-import=gfpgan",
        "--hidden-import=realesrgan",
        "--hidden-import=basicsr",
        "gui.py",
    ]

    # Filtrer les options vides
    pyinstaller_opts = [opt for opt in pyinstaller_opts if opt]

    # Exécuter PyInstaller
    try:
        subprocess.check_call(pyinstaller_opts)
        print("\n✅ Succès ! L'exécutable est dans le dossier 'dist/'")
        print("📁 Fichier : dist/ImageEnhancer.exe")

    except subprocess.CalledProcessError as e:
        print(f"\n❌ Erreur lors de la construction : {e}")
        return False

    print("\n" + "=" * 60)
    print("💡 Pour distribuer :")
    print("1. Le fichier exe est dans dist/ImageEnhancer.exe")
    print("2. Les modèles IA seront téléchargés au premier lancement")
    print("3. Vous pouvez copier uniquement l'exécutable")
    print("=" * 60)

    return True

if __name__ == "__main__":
    build_executable()
