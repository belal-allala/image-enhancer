# 🚀 Image Enhancer - IA Powered

**Améliorez la qualité de vos images grâce à l'intelligence artificielle !**

Ce projet utilise des modèles de deep learning state-of-the-art pour restaurer et améliorer automatiquement vos images.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

## ✨ Fonctionnalités

- 🤖 **Super-Resolution IA** : Upscale x4 avec Real-ESRGAN
- 👤 **Restauration de visages** : GFPGAN pour restaurer les visages flous ou endommagés
- ⚡ **Mode classique** : Amélioration OpenCV (plus rapide, moins puissant)
- 🖥️ **Double interface** : CLI et GUI graphique
- 📁 **Traitement par lot** : Traitez des dossiers entiers d'images
- 🎨 **Formats supportés** : JPG, PNG, BMP, TIFF, WEBP

## 🎬 Démo

### Avant / Après

```
Image originale (floue, basse résolution)
          ↓
   [Traitement IA]
          ↓
Image améliorée (net, haute résolution)
```

## 📋 Prérequis

- Python 3.8 ou supérieur
- GPU NVIDIA (recommandé pour le mode IA) ou CPU
- 8GB+ RAM

## 🛠️ Installation

### 🐳 Option 1 : Docker (Recommandé)

**Le plus simple et le plus stable !**

#### Windows

```cmd
docker-build.bat    # Construire l'image
docker-run.bat      # Lancer le conteneur
```

#### Linux/Mac

```bash
chmod +x docker-build.sh docker-run.sh
./docker-build.sh   # Construire l'image
./docker-run.sh     # Lancer le conteneur
```

**Pour plus de détails, voir [DOCKER.md](DOCKER.md)**

### 💻 Option 2 : Installation Manuelle

#### 1. Cloner le repository

```bash
git clone https://github.com/belal-allala/image-enhancer.git
cd image-enhancer
```

#### 2. Créer un environnement virtuel

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

#### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

⚠️ **Note importante** : Si vous rencontrez des erreurs avec `basicsr` sur Python 3.13+, utilisez Python 3.11 ou 3.12.

#### 4. Télécharger les modèles IA (optionnel)

Les modèles seront téléchargés automatiquement au premier lancement :

- **Real-ESRGAN** (~67MB) - Super-resolution
- **GFPGAN** (~350MB) - Restauration de visages

## 🚀 Utilisation

### Interface Graphique (Recommandé)

```bash
python gui.py
```

1. Cliquez sur "Parcourir" pour sélectionner votre dossier d'images
2. Choisissez le mode :
   - **Mode IA** : Meilleurs résultats, plus lent
   - **Mode Classique** : Résultats corrects, très rapide
3. Ajustez la qualité de sortie (70-100%)
4. Cliquez sur "Lancer le traitement"

### Ligne de commande (CLI)

```bash
python main.py
```

Suivez les instructions :
1. Entrez le chemin du dossier contenant vos images
2. Choisissez le mode de traitement (1 pour IA, 2 pour Classique)
3. Attendez le traitement

Les images améliorées seront sauvegardées dans : `votre_dossier/enhanced_output/`

## 📁 Structure du projet

```
image-enhancer/
├── main.py              # Interface CLI
├── gui.py               # Interface Graphique
├── requirements.txt     # Dépendances Python
├── modules/
│   ├── __init__.py
│   └── enhancer.py      # Cœur du traitement IA
├── weights/             # Modèles IA (téléchargés auto)
├── input/               # Vos images (exemples)
└── output/              # Résultats générés
```

## 🎯 Comparaison des modes

### Mode de Traitement

| Fonctionnalité | Mode IA | Mode Classique |
|----------------|---------|----------------|
| Super-résolution | ✅ Real-ESRGAN | ⚠️ Interpolation |
| Restauration visages | ✅ GFPGAN | ❌ Non |
| Vitesse | ⏱️ ~5-10s/image | ⚡ ~1-2s/image |
| Qualité | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| GPU | Recommandé | Non requis |

### Méthode d'Installation

| Critère | Docker | Installation Locale |
|---------|---------|---------------------|
| **Complexité** | ⭐ Simple (1 commande) | ⭐⭐⭐ Plus complexe |
| **Stabilité** | ⭐⭐⭐⭐⭐ Isolé | ⭐⭐⭐ Dépend du système |
| **Portabilité** | ⭐⭐⭐⭐⭐ Toute machine | ⭐⭐ Dépend de l'OS |
| **Performance** | ⭐⭐⭐⭐ Légère overhead | ⭐⭐⭐⭐⭐ Natif |
| **Maintenance** | ⭐⭐⭐⭐⭐ Automatique | ⭐⭐ Manuel |
| **Recommandé pour** | Production, utilisateurs novices | Développement, utilisateurs avancés |

| Fonctionnalité | Mode IA | Mode Classique |
|----------------|---------|----------------|
| Super-résolution | ✅ Real-ESRGAN | ⚠️ Interpolation |
| Restauration visages | ✅ GFPGAN | ❌ Non |
| Vitesse | ⏱️ ~5-10s/image | ⚡ ~1-2s/image |
| Qualité | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| GPU | Recommandé | Non requis |

## 🔧 Technologies utilisées

- **OpenCV** - Traitement d'image classique
- **PyTorch** - Framework deep learning
- **Real-ESRGAN** - Super-resolution GAN
- **GFPGAN** - Restauration de visages
- **BasicSR** - Outils pour modèles SR
- **Tkinter** - Interface graphique
- **TQDM** - Barres de progression

## 🐛 Dépannage

### Erreur : CUDA out of memory

**Solution** : Utilisez le mode Classique ou réduisez la taille des images.

### Erreur : Module not found

**Solution** : Réinstallez les dépendances :
```bash
pip install -r requirements.txt --upgrade
```

### Les résultats sont trop lents

**Solutions** :
- Utilisez le mode Classique
- Réduisez la taille des images
- Ajoutez un GPU NVIDIA

## 📝 Exemples d'utilisation

### Améliorer une seule photo

```bash
# Placez votre photo dans un dossier, puis :
python main.py
# Entrez le chemin du dossier
```

### Traiter un album entier

```bash
# Mettez toutes vos photos dans un dossier
python gui.py
# Sélectionnez le dossier et lancez
```

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit (`git commit -m 'Add AmazingFeature'`)
4. Push (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📄 Licence

Ce projet est sous licence MIT.

## 🙏 Remerciements

- [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) - Training & inference
- [GFPGAN](https://github.com/TencentARC/GFPGAN) - Face restoration
- [BasicSR](https://github.com/xinntao/BasicSR) - Image restoration toolbox

## 📧 Contact

Pour toute question ou suggestion, ouvrez une issue sur GitHub.

---

**⭐ Si ce projet vous aide, n'hésitez pas à le noter sur GitHub !**
