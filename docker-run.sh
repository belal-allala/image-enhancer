#!/bin/bash

# Script de run Docker pour Image Enhancer

echo "=========================================="
echo "🚀 Docker Run - Image Enhancer"
echo "=========================================="

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if image exists
if ! docker images | grep -q "image-enhancer"; then
    echo -e "${YELLOW}📦 Image non trouvée. Construction en cours...${NC}"
    ./docker-build.sh
fi

# Create necessary directories
mkdir -p input output weights logs

echo -e "${BLUE}📁 Dossiers :${NC}"
echo "  - Input  : $(pwd)/input"
echo "  - Output : $(pwd)/output"
echo "  - Weights: $(pwd)/weights"
echo "  - Logs   : $(pwd)/logs"
echo ""

echo -e "${GREEN}🎯 Lancement du conteneur...${NC}"
echo -e "${YELLOW}💡 Placez vos images dans le dossier 'input/' avant de lancer${NC}"
echo ""

# Run the container
docker run -it \
    --name image-enhancer-ai \
    --rm \
    -v "$(pwd)/input:/app/input" \
    -v "$(pwd)/output:/app/output" \
    -v "$(pwd)/weights:/app/weights" \
    -v "$(pwd)/logs:/app/logs" \
    -e PYTHONUNBUFFERED=1 \
    image-enhancer:latest

echo ""
echo -e "${GREEN}✅ Conteneur arrêté.${NC}"
