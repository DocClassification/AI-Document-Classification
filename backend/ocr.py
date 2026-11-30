# backend/ocr.py

import fitz
from PIL import Image
import pytesseract
import os

class OCRProcessor:

    def extract_text(self, filepath):

        extension = os.path.splitext(filepath)[1].lower()

        if extension == ".pdf":

            return self.process_pdf(filepath)

        return self.process_image(filepath)

    def process_pdf(self, filepath):
        document = fitz.open(filepath)

        text = ""

        for page in document:
            text += page.get_text()
        return text

    def process_image(self, filepath):
        image = Image.open(filepath)

        return pytesseract.image_to_string(image)