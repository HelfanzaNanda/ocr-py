import pytesseract
from PIL import Image
import io
import re

def extract_npwp(file_bytes: bytes):
    img = Image.open(io.BytesIO(file_bytes))
    text = pytesseract.image_to_string(img, lang="ind")

    match = re.search(r"\d{2}\.\d{3}\.\d{3}\.\d-\d{3}\.\d{3}", text)
    return {
        "raw_text": text,
        "npwp": match.group(0) if match else None
    }