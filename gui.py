import tkinter as tk
from tkinter import filedialog, ttk, messagebox
from pathlib import Path
import threading
import cv2
from modules.enhancer import ImageProcessor


class ImageEnhancerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 Image Enhancer - IA Powered")
        self.root.geometry("600x500")
        self.root.configure(bg="#2c3e50")

        self.input_dir = None
        self.processor = None
        self.processing = False

        self.setup_ui()

    def setup_ui(self):
        # Title
        title = tk.Label(
            self.root,
            text="🚀 IMAGE ENHANCER",
            font=("Arial", 24, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        title.pack(pady=20)

        # Frame principal
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20)
        frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Sélection du dossier
        tk.Label(
            frame,
            text="📁 Dossier des images :",
            font=("Arial", 12),
            bg="#34495e",
            fg="#ecf0f1"
        ).pack(anchor="w")

        self.folder_label = tk.Label(
            frame,
            text="Aucun dossier sélectionné",
            font=("Arial", 10),
            bg="#34495e",
            fg="#95a5a6",
            wraplength=500
        )
        self.folder_label.pack(pady=5, anchor="w")

        tk.Button(
            frame,
            text="Parcourir",
            command=self.select_folder,
            font=("Arial", 11),
            bg="#3498db",
            fg="white",
            relief="flat",
            padx=20
        ).pack(pady=10, anchor="w")

        # Mode de traitement
        tk.Label(
            frame,
            text="🎯 Mode de traitement :",
            font=("Arial", 12),
            bg="#34495e",
            fg="#ecf0f1"
        ).pack(pady=(20, 5), anchor="w")

        self.mode_var = tk.StringVar(value="ai")

        modes_frame = tk.Frame(frame, bg="#34495e")
        modes_frame.pack(fill="x", pady=5)

        tk.Radiobutton(
            modes_frame,
            text="🤖 Mode IA (Recommandé)",
            variable=self.mode_var,
            value="ai",
            font=("Arial", 11),
            bg="#34495e",
            fg="#ecf0f1",
            selectcolor="#2c3e50",
            activebackground="#34495e"
        ).pack(anchor="w")

        tk.Radiobutton(
            modes_frame,
            text="⚡ Mode Classique (Rapide)",
            variable=self.mode_var,
            value="classical",
            font=("Arial", 11),
            bg="#34495e",
            fg="#ecf0f1",
            selectcolor="#2c3e50",
            activebackground="#34495e"
        ).pack(anchor="w")

        # Options avancées
        tk.Label(
            frame,
            text="⚙️ Options :",
            font=("Arial", 12),
            bg="#34495e",
            fg="#ecf0f1"
        ).pack(pady=(20, 5), anchor="w")

        options_frame = tk.Frame(frame, bg="#34495e")
        options_frame.pack(fill="x", pady=5)

        self.quality_var = tk.IntVar(value=95)
        tk.Scale(
            options_frame,
            from_=70,
            to=100,
            orient="horizontal",
            variable=self.quality_var,
            label="Qualité JPEG (%)",
            font=("Arial", 10),
            bg="#34495e",
            fg="#ecf0f1",
            highlightthickness=0
        ).pack(fill="x")

        # Progress bar
        self.progress = ttk.Progressbar(
            frame,
            mode="determinate",
            length=560
        )
        self.progress.pack(pady=(30, 10))

        self.status_label = tk.Label(
            frame,
            text="Prêt",
            font=("Arial", 11),
            bg="#34495e",
            fg="#95a5a6"
        )
        self.status_label.pack()

        # Bouton de traitement
        self.process_btn = tk.Button(
            frame,
            text="🚀 Lancer le traitement",
            command=self.start_processing,
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            relief="flat",
            padx=30,
            pady=10,
            state="disabled"
        )
        self.process_btn.pack(pady=20)

    def select_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.input_dir = Path(folder)
            self.folder_label.config(text=str(self.input_dir), fg="#2ecc71")
            self.process_btn.config(state="normal")

            # Compter les images
            valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']
            images = [f for f in self.input_dir.iterdir() if f.suffix.lower() in valid_extensions]
            self.status_label.config(text=f"{len(images)} images trouvées")

    def start_processing(self):
        if not self.input_dir:
            messagebox.showerror("Erreur", "Veuillez sélectionner un dossier!")
            return

        self.processing = True
        self.process_btn.config(state="disabled", text="⏳ Traitement en cours...")
        self.progress["value"] = 0

        # Lancer dans un thread séparé
        thread = threading.Thread(target=self.process_images)
        thread.start()

    def process_images(self):
        try:
            output_dir = self.input_dir / "enhanced_output"
            output_dir.mkdir(exist_ok=True)

            valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']
            images = list(self.input_dir.iterdir())
            images = [f for f in images if f.suffix.lower() in valid_extensions]

            if not images:
                self.root.after(0, lambda: messagebox.showwarning("Avertissement", "Aucune image trouvée!"))
                self.reset_ui()
                return

            # Initialiser le processeur si mode IA
            if self.mode_var.get() == "ai":
                self.root.after(0, lambda: self.status_label.config(text="Initialisation des modèles IA..."))
                self.processor = ImageProcessor()

            # Traiter les images
            for idx, img_path in enumerate(images):
                if not self.processing:
                    break

                try:
                    if self.mode_var.get() == "ai":
                        result = self.processor.process_ai_workflow(img_path)
                    else:
                        img = cv2.imread(str(img_path))
                        result = self.enhance_classical(img)

                    ext = img_path.suffix or '.jpg'
                    output_path = output_dir / f"{img_path.stem}_enhanced{ext}"
                    cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, self.quality_var.get()])

                    # Update progress
                    progress = ((idx + 1) / len(images)) * 100
                    self.root.after(0, lambda p=progress: self.progress.config(value=p))
                    self.root.after(0, lambda i=idx+1, t=len(images): self.status_label.config(text=f"Traitement : {i}/{t}"))

                except Exception as e:
                    print(f"Erreur sur {img_path.name}: {e}")

            self.root.after(0, lambda: messagebox.showinfo("Succès", f"Traitement terminé!\n{len(images)} images sauvegardées dans:\n{output_dir}"))
            self.reset_ui()

        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Erreur", f"Une erreur est survenue:\n{str(e)}"))
            self.reset_ui()

    def enhance_classical(self, img):
        """Enhancement avec OpenCV classique"""
        denoised = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)
        h, w = img.shape[:2]
        upscaled = cv2.resize(denoised, (w*4, h*4), interpolation=cv2.INTER_LANCZOS4)

        lab = cv2.cvtColor(upscaled, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        cl = clahe.apply(l)
        enhanced = cv2.cvtColor(cv2.merge((cl,a,b)), cv2.COLOR_LAB2BGR)

        gaussian = cv2.GaussianBlur(enhanced, (0, 0), 3)
        final = cv2.addWeighted(enhanced, 1.5, gaussian, -0.5, 0)

        return final

    def reset_ui(self):
        self.processing = False
        self.process_btn.config(state="normal", text="🚀 Lancer le traitement")
        self.status_label.config(text="Prêt")


def main():
    root = tk.Tk()
    app = ImageEnhancerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
