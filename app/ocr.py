# app/ocr.py
import easyocr
import numpy as np
from PIL import Image
from io import BytesIO

reader = easyocr.Reader(['en'], gpu=True)

def run_ocr(image_bytes: BytesIO):
    image = Image.open(image_bytes).convert("RGB")
    np_image = np.array(image)
    results = reader.readtext(np_image)  # returns [ (bbox, text, confidence), ... ]
    return results
