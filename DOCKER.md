# 🐳 Docker Guide - Image Enhancer

Ce guide explique comment utiliser Docker pour exécuter le projet Image Enhancer de manière stable et portable.

## 📋 Prérequis

- Docker Desktop installé sur votre machine
- Au moins 8 GB de RAM disponibles pour Docker
- 10 GB d'espace disque libre

## 🚀 Démarrage Rapide

### Windows

```cmd
# 1. Build l'image
docker-build.bat

# 2. Lancez le conteneur
docker-run.bat
```

### Linux/Mac

```bash
# 1. Rendez les scripts exécutables
chmod +x docker-build.sh docker-run.sh

# 2. Build l'image
./docker-build.sh

# 3. Lancez le conteneur
./docker-run.sh
```

## 📁 Structure des Dossiers

```
image-enhancer/
├── input/          # Placez vos images ici avant l'exécution
├── output/         # Images traitées automatiquement ici
├── weights/        # Modèles AI téléchargés automatiquement
├── logs/           # Logs d'exécution
└── docker-build.bat/.sh  # Scripts de build
```

## 🔧 Commandes Docker

### Build manuel

```bash
docker build -t image-enhancer:latest .
```

### Lancer avec docker-compose

```bash
# Build et run
docker-compose up --build

# Run en arrière-plan
docker-compose up -d

# Voir les logs
docker-compose logs -f

# Arrêter
docker-compose down
```

### Lancer manuellement

```bash
docker run -it \
    --name image-enhancer-ai \
    --rm \
    -v "$(pwd)/input:/app/input" \
    -v "$(pwd)/output:/app/output" \
    -v "$(pwd)/weights:/app/weights" \
    -v "$(pwd)/logs:/app/logs" \
    image-enhancer:latest
```

## 🎮 Utilisation

1. **Placez vos images** dans le dossier `input/`
2. **Lancez** le conteneur avec `docker-run.bat` (Windows) ou `./docker-run.sh` (Linux/Mac)
3. **Récupérez** vos images traitées dans le dossier `output/`

## 🔍 Dépannage

### Le conteneur ne démarre pas

```bash
# Vérifiez que Docker est lancé
docker ps

# Vérifiez les logs
docker logs image-enhancer-ai
```

### Problèmes de mémoire

```bash
# Augmentez la mémoire Docker dans Docker Desktop
# Settings → Resources → Memory → 8GB+
```

### Reconstruire l'image

```bash
# Supprimez l'ancienne image
docker rmi image-enhancer:latest

# Rebuild
docker-build.bat  # ou ./docker-build.sh
```

## 🌐 GPU Support (Optionnel)

Si vous avez une carte NVIDIA et NVIDIA Docker installé:

1. Décommentez la section GPU dans `docker-compose.yml`
2. Utilisez l'image CUDA à la place dans le Dockerfile

```dockerfile
FROM nvidia/cuda:11.8.0-cudnn8-runtime-ubuntu22.04
```

## 📊 Avantages de Docker

✅ **Portabilité**: Fonctionne sur n'importe quelle machine avec Docker
✅ **Isolation**: Pas de conflits avec votre Python système
✅ **Reproductibilité**: Même environnement partout
✅ **Facilité**: Pas besoin d'installer Python ou les dépendances
✅ **Stabilité**: Versions figées de tous les packages

## 🆘 Aide

```bash
# Voir les conteneurs actifs
docker ps

# Voir tous les conteneurs
docker ps -a

# Entrer dans un conteneur actif
docker exec -it image-enhancer-ai bash

# Nettoyer les ressources inutilisées
docker system prune -a
```
