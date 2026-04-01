import pytesseract
from PIL import Image
import io
import re
from pdf2image import convert_from_bytes


def extract_npwp(file_bytes: bytes):
    images = []

    # coba buka sebagai image dulu
    try:
        img = Image.open(io.BytesIO(file_bytes))
        images.append(img)
    except:
        # kalau gagal, kemungkinan PDF → convert
        pages = convert_from_bytes(file_bytes)
        images.extend(pages)

    full_text = ""

    for img in images:
        text = pytesseract.image_to_string(img, lang="ind")
        full_text += text + "\n"

    match = re.search(r"\d{2}\.\d{3}\.\d{3}\.\d-\d{3}\.\d{3}", full_text)

    return {
        "raw_text": full_text,
        "npwp": match.group(0) if match else None
    }