.PHONY: help build run up down clean shell logs prune

help: ## Affiche cette aide
	@echo "Commandes disponibles:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

build: ## Construit l'image Docker
	@echo "Construction de l'image Docker..."
	docker build -t image-enhancer:latest .

run: ## Lance le conteneur en mode interactif
	@echo "Lancement du conteneur..."
	docker run -it --rm \
		-v "$(PWD)/input:/app/input" \
		-v "$(PWD)/output:/app/output" \
		-v "$(PWD)/weights:/app/weights" \
		-v "$(PWD)/logs:/app/logs" \
		image-enhancer:latest

up: ## Lance avec docker-compose
	docker-compose up --build

down: ## Arrête docker-compose
	docker-compose down

shell: ## Ouvre un shell dans le conteneur
	docker run -it --rm \
		-v "$(PWD)/input:/app/input" \
		-v "$(PWD)/output:/app/output" \
		-v "$(PWD)/weights:/app/weights" \
		image-enhancer:latest /bin/bash

logs: ## Affiche les logs du conteneur
	docker-compose logs -f

clean: ## Nettoie les ressources Docker
	docker system prune -f
	docker volume prune -f

prune: ## Nettoie tout (y compris les images)
	docker system prune -a -f
	docker volume prune -f

rebuild: clean build ## Reconstruit tout from scratch

init: ## Initialise les dossiers
	mkdir -p input output weights logs

test: build ## Teste l'image
	@echo "Test de l'image..."
	docker run --rm image-enhancer:latest python --version
	docker run --rm image-enhancer:latest python -c "import torch; print(f'PyTorch: {torch.__version__}')"
