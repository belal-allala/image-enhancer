# 📖 Exemple d'Utilisation

## Scénario: J'ai un dossier de photos de vacances

### Ma structure actuelle:
```
C:\Users\Moi\Photos\
├── photo1.jpg
├── photo2.png
├── photo3.jpg
└── photo4.bmp
```

### J'exécute le programme:
```cmd
python main.py
```

### Le programme me demande:
```
Entrez le chemin du dossier contenant les images : C:\Users\Moi\Photos

[INFO] Dossier source: C:\Users\Moi\Photos
[INFO] Dossier de sortie: C:\Users\Moi\Photos\enhanced_output

[INFO] 4 image(s) trouvee(s)
[INFO] Fichiers a traiter:
  - photo1.jpg
  - photo2.png
  - photo3.jpg
  - photo4.bmp

Traiter 4 images? (o/n): o
```

### Après traitement, j'ai:
```
C:\Users\Moi\Photos\
├── photo1.jpg              # Original
├── photo2.png              # Original
├── photo3.jpg              # Original
├── photo4.bmp              # Original
└── enhanced_output\        # NOUVEAU DOSSIER CRÉÉ
    ├── photo1_enhanced.jpg    # Amélioré
    ├── photo2_enhanced.png    # Amélioré
    ├── photo3_enhanced.jpg    # Amélioré
    └── photo4_enhanced.bmp    # Amélioré
```

## ✅ Points clés:

1. **Les originaux sont préservés** - Ils ne sont pas modifiés
2. **Sous-dossier automatique** - `enhanced_output` est créé automatiquement
3. **Dans le même dossier** - Les résultats sont à côté des originaux
4. **Nom préfixé** - Les résultats ont `_enhanced` dans le nom

## 🎯 Autre exemple avec sous-dossiers:

### Structure:
```
C:\Photos\2024\Vacances\Ete\
├── img1.jpg
├── img2.jpg
└── img3.jpg
```

### Résultat:
```
C:\Photos\2024\Vacances\Ete\
├── img1.jpg
├── img2.jpg
├── img3.jpg
└── enhanced_output\        # Créé ici!
    ├── img1_enhanced.jpg
    ├── img2_enhanced.jpg
    └── img3_enhanced.jpg
```

## 🚀 Mode rapide (Docker):

```cmd
# 1. Placez vos images dans: C:\Users\Moi\MesPhotos\input\
# 2. Lancez: docker-run.bat
# 3. Les résultats seront dans: C:\Users\Moi\MesPhotos\input\enhanced_output\
```
