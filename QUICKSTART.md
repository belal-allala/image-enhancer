# 🚀 Guide de Démarrage Rapide - Docker

## Installation Docker (1 min)

### 1. Vérifiez que Docker Desktop est installé et lancé

```bash
# Windows/Mac: Ouvrez "Docker Desktop" depuis vos applications
# Linux: sudo systemctl start docker
```

### 2. Testez Docker

```bash
docker --version
docker info
```

## Build + Run (2 min)

### Windows
```cmd
docker-build.bat    # Une seule fois (5-10 min)
docker-run.bat      # À chaque fois que vous voulez utiliser
```

### Linux/Mac
```bash
chmod +x docker-build.sh docker-run.sh
./docker-build.sh   # Une seule fois (5-10 min)
./docker-run.sh     # À chaque fois que vous voulez utiliser
```

## Utilisation (30 sec)

1. **Placez vos images** dans le dossier `input/`
2. **Lancez** : `docker-run.bat` (Windows) ou `./docker-run.sh` (Linux/Mac)
3. **Récupérez** les résultats dans `output/`

## 🆘 Problèmes ?

### Docker ne fonctionne pas
```cmd
docker-check.bat
```

###重建镜像
```bash
docker build --no-cache -t image-enhancer:latest .
```

### Voir les logs
```bash
docker-compose logs -f
```

## 📚 Documentation complète

Voir [DOCKER.md](DOCKER.md) pour plus de détails.
