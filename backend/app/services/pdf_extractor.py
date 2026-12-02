import fitz
import pytesseract

from PIL import Image
from io import BytesIO


pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text_from_pdf(pdf_source):

    if isinstance(pdf_source, bytes):
        document = fitz.open(
            stream=pdf_source,
            filetype="pdf"
        )
    else:
        document = fitz.open(pdf_source)

    extracted_text = ""
    total_pages = len(document)
    ocr_used = False

    try:
        for page in document:

            page_text = page.get_text("text").strip()

            if not page_text:
                ocr_used = True

                pix = page.get_pixmap(
                    matrix=fitz.Matrix(2, 2),
                    alpha=False
                )

                image = Image.open(
                    BytesIO(pix.tobytes("png"))
                )

                page_text = pytesseract.image_to_string(
                    image,
                    lang="eng"
                ).strip()

            extracted_text += page_text + "\n"

    finally:
        document.close()

    return {
        "extracted_text": extracted_text.strip(),
        "total_pages": total_pages,
        "ocr_used": ocr_used,
        "status": "Text extraction completed"
    }