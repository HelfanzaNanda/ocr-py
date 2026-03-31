import pytesseract
from PIL import Image
import io

def extract_akta(file_bytes: bytes):
    img = Image.open(io.BytesIO(file_bytes))
    text = pytesseract.image_to_string(img, lang="ind")

    return {
        "raw_text": text
    }