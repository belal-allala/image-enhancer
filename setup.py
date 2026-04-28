"""
Setup script pour Image Enhancer
Permet l'installation facile avec: pip install .
"""

from setuptools import setup, find_packages
from pathlib import Path

# Lire le README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

# Lire les requirements
requirements_file = Path(__file__).parent / "requirements.txt"
requirements = []
if requirements_file.exists():
    requirements = [
        line.strip()
        for line in requirements_file.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]

setup(
    name="image-enhancer",
    version="1.0.0",
    author="Belal Allala",
    author_email="your.email@example.com",
    description="Améliorateur d'images avec IA (Real-ESRGAN + GFPGAN)",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/belal-allala/image-enhancer",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Graphics :: Graphics Conversion",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "image-enhancer=main:main",
            "image-enhancer-gui=gui:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
