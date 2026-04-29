import cv2
import numpy as np
from pathlib import Path

def enhance(img):
    h, w = img.shape[:2]
    target = (w*4, h*4)

    upscaled = cv2.resize(img, target, cv2.INTER_LANCZOS4)

    denoised = cv2.fastNlMeansDenoisingColored(upscaled, None, 5, 5, 7, 21)

    lab = cv2.cvtColor(denoised, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    clahe = cv2.createCLAHE(3.0, (8, 8))
    l = clahe.apply(l)

    enhanced = cv2.cvtColor(cv2.merge([l, a, b]), cv2.COLOR_LAB2BGR)

    gaussian = cv2.GaussianBlur(enhanced, (0, 0), 1.5)
    sharpened = cv2.addWeighted(enhanced, 1.5, gaussian, -0.5, 0)

    return sharpened

input_folder = Path("input")
output_folder = Path("input/enhanced_final")
output_folder.mkdir(exist_ok=True)

for img_path in input_folder.glob("*.jpg"):
    print(f"Processing: {img_path.name}")

    img = cv2.imread(str(img_path))
    if img is None:
        continue

    result = enhance(img)

    output_path = output_folder / f"{img_path.stem}_final{img_path.suffix}"
    cv2.imwrite(str(output_path), result, [cv2.IMWRITE_JPEG_QUALITY, 100])

    print(f"Saved: {output_path.name}")

print("Done!")
