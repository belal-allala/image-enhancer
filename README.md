# 🚀 Image Enhancer - IA Powered

**Améliorez la qualité de vos images grâce à l'intelligence artificielle !**

Ce projet utilise des modèles de deep learning state-of-the-art pour restaurer et améliorer automatiquement vos images.

![Version](https://img.shields.io/badge/version-2.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11+-green)
![Docker](https://img.shields.io/badge/docker-supported-blue)
![License](https://img.shields.io/badge/license-MIT-orange)

## ✨ Fonctionnalités

- 🤖 **Super-Resolution IA** : Upscale x4 avec Real-ESRGAN
- 👤 **Restauration de visages** : GFPGAN pour restaurer les visages flous ou endommagés
- ⚡ **Mode classique** : Amélioration OpenCV (plus rapide, moins puissant)
- 📁 **Workflow intelligent** : Création automatique du sous-dossier `enhanced_output/`
- 🐳 **Support Docker** : Environnement stable et portable
- 🖥️ **Double interface** : CLI et GUI graphique
- 📊 **Traitement par lot** : Traitez des dossiers entiers d'images
- 🎨 **Formats supportés** : JPG, PNG, BMP, TIFF, WEBP
- 🛡️ **Préservation des originaux** : Vos photos source ne sont jamais modifiées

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

### 🎯 Workflow Intelligent

Le programme utilise un workflow simple et intelligent:

1. **Vous entrez le chemin** de votre dossier d'images
2. **Le programme crée automatiquement** un sous-dossier `enhanced_output/`
3. **Chaque image est traitée** individuellement
4. **Les résultats sont sauvegardés** dans `votre_dossier/enhanced_output/`

#### Exemple de structure:

**Avant traitement:**
```
C:\MesPhotos\Vacances\
├── photo1.jpg
├── photo2.png
└── photo3.jpg
```

**Après traitement:**
```
C:\MesPhotos\Vacances\
├── photo1.jpg                    # Original (préservé)
├── photo2.png                    # Original (préservé)
├── photo3.jpg                    # Original (préservé)
└── enhanced_output\              # Créé automatiquement!
    ├── photo1_enhanced.jpg       # Amélioré
    ├── photo2_enhanced.png       # Amélioré
    └── photo3_enhanced.jpg       # Amélioré
```

### 🖥️ Interface Graphique (Recommandé)

```bash
python gui.py
```

1. Cliquez sur "Parcourir" pour sélectionner votre dossier d'images
2. Choisissez le mode :
   - **Mode IA** : Meilleurs résultats, plus lent
   - **Mode Classique** : Résultats corrects, très rapide
3. Ajustez la qualité de sortie (70-100%)
4. Cliquez sur "Lancer le traitement"

### 💻 Ligne de commande (CLI)

```bash
python main.py
```

**Exemple d'exécution:**
```
Entrez le chemin du dossier : C:\MesPhotos\Vacances

[INFO] 3 image(s) trouvee(s)
[INFO] Fichiers a traiter:
  - photo1.jpg
  - photo2.png
  - photo3.jpg

Choisissez le mode (1=IA, 2=Classique): 1
Traiter 3 images? (o/n): o

[████████████████████████████] 3/3 - 100%

✅ Succes: 3/3 images traitees
📁 Resultats dans: C:\MesPhotos\Vacances\enhanced_output
```

### 🐳 Docker (Recommandé pour stabilité)

```bash
# Windows
docker-run.bat

# Linux/Mac
./docker-run.sh
```

### 🎮 Launcher Intelligent

```bash
# Windows
run.bat

# Linux/Mac
./run.sh
```

Détecte automatiquement si Docker est disponible et vous propose le choix.

## 📁 Structure du projet

```
image-enhancer/
├── main.py                 # Interface CLI (workflow intelligent)
├── gui.py                  # Interface Graphique
├── requirements.txt        # Dépendances Python
├── Dockerfile              # Configuration Docker
├── docker-compose.yml      # Docker Compose
├── docker-build.bat/.sh    # Scripts de build Docker
├── docker-run.bat/.sh      # Scripts d'exécution Docker
├── run.bat/.sh             # Launcher intelligent
├── modules/
│   ├── __init__.py
│   └── enhancer.py         # Cœur du traitement IA
├── weights/                # Modèles IA (téléchargés auto)
├── input/                  # Vos images (pour Docker)
├── output/                 # Résultats générés (pour Docker)
├── scripts/
│   └── test_environment.py # Test de l'environnement
├── DOCKER.md               # Guide Docker complet
├── QUICKSTART.md           # Démarrage rapide
└── EXAMPLE.md              # Exemples d'utilisation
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

## 🔧 Technologies utilisées

- **OpenCV** - Traitement d'image classique
- **PyTorch** - Framework deep learning
- **Real-ESRGAN** - Super-resolution GAN (x4 upscaling)
- **GFPGAN** - Restauration de visages
- **BasicSR** - Outils pour modèles SR (patché pour compatibilité)
- **Docker** - Conteneurisation pour portabilité
- **Tkinter** - Interface graphique
- **TQDM** - Barres de progression
- **Python 3.11+** - Compatible avec toutes les dépendances AI

## 🐛 Dépannage

### Problèmes courants

#### Erreur : CUDA out of memory
**Solution** : Utilisez le mode Classique ou réduisez la taille des images.

#### Erreur : Module not found
**Solution** :
```bash
# Avec venv
pip install -r requirements.txt --upgrade

# Avec Docker
docker-run.bat
```

#### Erreur : basicsr installation failed
**Solution** : Utilisez Docker ou Python 3.11/3.12 au lieu de 3.13+.

#### Les résultats sont trop lents
**Solutions** :
- Utilisez le mode Classique
- Réduisez la taille des images
- Ajoutez un GPU NVIDIA
- Utilisez Docker pour de meilleures performances

#### Docker ne fonctionne pas
**Solution** :
```bash
# Vérifiez que Docker Desktop est lancé
docker --version
docker info

# Sur Windows, lancez Docker Desktop depuis le menu Démarrer
# Sur Linux: sudo systemctl start docker
```

#### Aucune image trouvée
**Solution** :
- Vérifiez le chemin du dossier
- Vérifiez les extensions: `.jpg`, `.png`, `.bmp`, `.tiff`, `.webp`
- Le programme ne cherche que dans le dossier racine (pas récursif)

### 📚 Documentation détaillée

- **[DOCKER.md](DOCKER.md)** - Guide complet Docker
- **[QUICKSTART.md](QUICKSTART.md)** - Démarrage rapide
- **[EXAMPLE.md](EXAMPLE.md)** - Exemples d'utilisation avec structure de dossiers

## 📝 Exemples d'utilisation

### 🎸 Améliorer une seule photo

```bash
# Créez un dossier et placez-y votre photo
mkdir MesPhotos
copy photo.jpg MesPhotos\

# Lancez le programme
python main.py

# Entrez: MesPhotos
# Choisissez: 1 (Mode IA)
# Confirmez: o
```

**Résultat:**
```
MesPhotos\
├── photo.jpg              # Original
└── enhanced_output\
    └── photo_enhanced.jpg # Amélioré
```

### 📸 Traiter un album entier

```bash
# Placez toutes vos photos dans un dossier
python main.py

# Entrez le chemin de votre album
# Choisissez le mode
# Confirmez le traitement
```

**Avantages:**
- ✅ Traitement automatique de toutes les images
- ✅ Sous-dossier `enhanced_output/` créé automatiquement
- ✅ Originaux préservés
- ✅ Barre de progression en temps réel
- ✅ Rapport de succès/erreurs

### 🐳 Avec Docker (recommandé)

```bash
# Premier lancement (build 5-10 min)
docker-build.bat

# Utilisation
# 1. Placez vos images dans input/
# 2. Lancez: docker-run.bat
# 3. Les résultats seront dans input/enhanced_output/
```

### 🎯 Cas d'usage courants

- **Photographes**: Améliorer des photos de mariage/événements
- **Généalogie**: Restaurer de vieilles photos de famille
- **E-commerce**: Améliorer les photos de produits
- **Médias sociaux**: Améliorer des photos avant partage
- **Archives**: Numériser et améliorer des documents anciens

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit (`git commit -m 'Add AmazingFeature'`)
4. Push (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 🎉 Nouveautés Version 2.0

- ✨ **Workflow intelligent** avec création automatique de sous-dossier
- 🐳 **Support Docker complet** pour portabilité maximale
- 🛡️ **Préservation des originaux** - vos photos source ne sont jamais modifiées
- 📊 **Rapport détaillé** avec compteur de succès/erreurs
- 🚀 **Scripts automatisés** pour build et exécution Docker
- 📚 **Documentation améliorée** avec exemples concrets
- 🔧 **Compatibilité améliorée** avec Python 3.11+
- 🎮 **Launcher intelligent** détectant automatiquement Docker
- 🧪 **Script de test** pour vérifier l'environnement
- 📁 **Structure optimisée** pour Docker et usage local

## 📄 Licence

Ce projet est sous licence MIT.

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
