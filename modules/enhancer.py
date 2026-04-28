import cv2
import numpy as np
import torch
import os
import urllib.request
from pathlib import Path

# Imports officiels
from gfpgan import GFPGANer
from realesrgan import RealESRGANer
from basicsr.archs.rrdbnet_arch import RRDBNet

class ImageProcessor:
    """
    Expert AI Image Processor utilisant la méthode officielle :
    - Real-ESRGAN pour le Super-Resolution
    - GFPGAN pour la restauration des visages
    """

    def __init__(self):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"Initialisation IA sur : {self.device}")

        # Dossier pour les modèles
        self.weights_dir = Path("weights")
        self.weights_dir.mkdir(exist_ok=True)

        # 1. Configuration Real-ESRGAN
        # Lien officiel du README
        self.upsampler_model_url = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth"
        self.upsampler_path = self.weights_dir / "RealESRGAN_x4plus.pth"
        self._download_if_needed(self.upsampler_model_url, self.upsampler_path)

        model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
        self.upsampler = RealESRGANer(
            scale=4,
            model_path=str(self.upsampler_path),
            model=model,
            tile=400,
            tile_pad=10,
            pre_pad=0,
            half=True if self.device.type == 'cuda' else False,
            device=self.device
        )

        # 2. Configuration GFPGAN (Visages)
        # Lien officiel du README
        self.face_model_url = "https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.3.pth"
        self.face_path = self.weights_dir / "GFPGANv1.3.pth"
        self._download_if_needed(self.face_model_url, self.face_path)

        self.face_enhancer = GFPGANer(
            model_path=str(self.face_path),
            upscale=2,
            arch='clean',
            channel_multiplier=2,
            bg_upsampler=self.upsampler,
            device=self.device
        )

    def _download_if_needed(self, url, path):
        if not path.exists():
            print(f"Téléchargement du modèle : {path.name}... Veuillez patienter.")
            urllib.request.urlretrieve(url, path)
            print(f"Modèle {path.name} prêt.")

    def process_ai_workflow(self, image_path: Path) -> np.ndarray:
        """
        Applique le traitement officiel : Restauration de visage + Upscaling Real-ESRGAN.
        """
        img = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
        if img is None:
            raise ValueError(f"Impossible de lire l'image : {image_path}")

        # Traitement combiné
        # restored_img contiendra l'image agrandie avec les visages restaurés
        _, _, restored_img = self.face_enhancer.enhance(
            img,
            has_aligned=False,
            only_center_face=False,
            paste_back=True
        )

        return restored_img
