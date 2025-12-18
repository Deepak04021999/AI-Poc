from paddleocr import PaddleOCR
import numpy as np
from PIL import Image, ImageEnhance

ocr_model = PaddleOCR(use_angle_cls=True, lang="en")

def extract_text(image_file):
    image = Image.open(image_file).convert("RGB")

    # Improve contrast
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2.0)

    img_array = np.array(image)
    result = ocr_model.predict(img_array, cls=True)

    extracted = []
    for line in result:
        for word in line:
            extracted.append(word[1][0])

    return " ".join(extracted)
