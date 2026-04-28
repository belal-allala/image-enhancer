# 🤝 Contribuer à Image Enhancer

Merci de votre intérêt pour contribuer à Image Enhancer ! Ce document vous guide pour contribuer efficacement.

## 📋 Table des matières

- [Comment contribuer](#comment-contribuer)
- [Processus de développement](#processus-de-développement)
- [Standards de code](#standards-de-code)
- [Tests](#tests)
- [Documentation](#documentation)

## 🚀 Comment contribuer

### Signaler des bugs

Ouvrez une issue sur GitHub avec :
- Un titre descriptif
- Les étapes pour reproduire
- Votre environnement (OS, Python, GPU/CPU)
- Screenshots si applicable

### Suggérer des fonctionnalités

1. Vérifiez qu'une feature request n'existe pas déjà
2. Ouvrez une issue avec le tag `enhancement`
3. Décrivez la fonctionnalité proposée
4. Expliquez pourquoi elle serait utile

### Soumettre du code

1. **Fork** le projet
2. Créez une **branche** pour votre feature
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit** vos changements
   ```bash
   git commit -m 'feat: Add AmazingFeature'
   ```
4. **Push** vers la branche
   ```bash
   git push origin feature/AmazingFeature
   ```
5. Ouvrez une **Pull Request**

## 🔄 Processus de développement

### Workflow Git

Nous utilisons un workflow basé sur les branches :

- `main` : Branche stable de production
- `feature/*` : Nouvelles fonctionnalités
- `bugfix/*` : Corrections de bugs
- `docs/*` : Documentation

### Conventions de commit

Utilisez des messages de commit clairs et descriptifs :

```
<type>(<portée>): <sujet>

<body>

<footer>
```

**Types :**
- `feat` : Nouvelle fonctionnalité
- `fix` : Correction de bug
- `docs` : Documentation
- `style` : Formatting (pas de changement de code)
- `refactor` : Refactoring
- `test` : Ajout de tests
- `chore` : Tâches de maintenance

**Exemples :**
```
feat(enhancer): Add support for WebP format

Add WebP format support in both AI and classical modes.
Update documentation accordingly.

Closes #123
```

```
fix(gui): Prevent crash when processing invalid images

Add validation to check if image file is valid
before processing. Shows error message to user.

Fixes #456
```

## 📝 Standards de code

### Python

Suivez [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

- 4 espaces pour l'indentation
- Noms de variables en `snake_case`
- Noms de classes en `PascalCase`
- Constantes en `UPPER_SNAKE_CASE`
- Docstrings pour les fonctions publiques
- Limite de ligne : 100 caractères

### Exemple de code

```python
def enhance_image(image: np.ndarray, quality: int = 95) -> np.ndarray:
    """
    Améliore une image avec les paramètres spécifiés.

    Args:
        image: Image d'entrée (numpy array)
        quality: Qualité de sortie (70-100)

    Returns:
        Image améliorée (numpy array)

    Raises:
        ValueError: Si quality n'est pas entre 70 et 100
    """
    if not 70 <= quality <= 100:
        raise ValueError("Quality must be between 70 and 100")

    # Implementation...
    return enhanced_image
```

### Commentaires

- Commentez le **pourquoi**, pas le **quoi**
- Utilisez des commentaires pour expliquer la logique complexe
- Évitez les commentaires évidents
- Mettez à jour les commentaires si le code change

## 🧪 Tests

### Structure des tests

```
tests/
├── test_enhancer.py
├── test_gui.py
└── test_utils.py
```

### Exécuter les tests

```bash
# Tous les tests
pytest

# Un fichier spécifique
pytest tests/test_enhancer.py

# Avec coverage
pytest --cov=modules --cov-report=html
```

### Écrire des tests

```python
import pytest
import numpy as np
from modules.enhancer import ImageProcessor


def test_process_ai_workflow():
    """Test le traitement IA"""
    processor = ImageProcessor()
    # Test code here
    assert result is not None


def test_invalid_image():
    """Test la gestion d'images invalides"""
    with pytest.raises(ValueError):
        processor.process_ai_workflow("nonexistent.jpg")
```

## 📚 Documentation

### Mettre à jour la documentation

Quand vous ajoutez une fonctionnalité :
1. Mettez à jour le README.md
2. Ajoutez des docstrings
3. Mettez à jour les commentaires si nécessaire
4. Ajoutez des exemples d'utilisation

### Documentation API

Si vous modifiez l'API publique :
- Documentez tous les paramètres
- Ajoutez des exemples
- Notez les changements cassants

## 🎨 Priorités

Nous priorisons :
1. **Bugs critiques** : Sécurité, crashs, perte de données
2. **Bugs majeurs** : Fonctionnalités ne marchant pas
3. **Nouvelles fonctionnalités** : En fonction de la demande
4. **Améliorations** : Performance, UX
5. **Documentation** : Toujours bienvenu !

## 💬 Communication

- Soyez respectueux et constructif
- Expliquez vos changements clairement
- Répondez aux commentaires sur vos PRs
- Demandez de l'aide si nécessaire

## 📦 Dépendances

Pour ajouter une nouvelle dépendance :

1. Vérifiez si elle est vraiment nécessaire
2. Préférez les bibliothèques légères
3. Ajoutez à `requirements.txt`
4. Mettez à jour ce README si nécessaire

## 🚢 Release Process

Les releases sont gérées via les tags Git :

```bash
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0
```

## 📝 Licence

En contribuant, vous acceptez que vos contributions soient licensiées sous la licence MIT du projet.

---

**Questions ?** N'hésitez pas à ouvrir une issue ou contacter les mainteneurs !
