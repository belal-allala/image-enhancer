#!/bin/bash

# Script de build Docker pour Image Enhancer

echo "=========================================="
echo "🐳 Docker Build - Image Enhancer"
echo "=========================================="

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker n'est pas installé. Veuillez installer Docker d'abord.${NC}"
    exit 1
fi

echo -e "${YELLOW}📦 Construction de l'image Docker...${NC}"

# Build the image
docker build -t image-enhancer:latest .

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Build réussi! L'image 'image-enhancer:latest' est prête.${NC}"
    echo ""
    echo "Commandes disponibles :"
    echo "  - ./docker-run.sh              : Lancer le conteneur"
    echo "  - docker-compose up            : Lancer avec docker-compose"
    echo "  - docker run -it image-enhancer: Lancer directement"
else
    echo -e "${RED}❌ Build échoué!${NC}"
    exit 1
fi
