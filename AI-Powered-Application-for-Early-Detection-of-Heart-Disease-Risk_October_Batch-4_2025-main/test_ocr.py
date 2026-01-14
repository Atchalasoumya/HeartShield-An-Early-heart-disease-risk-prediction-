from pdf2image import convert_from_path
import pytesseract

# Convert PDF to images
images = convert_from_path(r'C:\Users\soumyasujan\Downloads\merged (1).pdf', poppler_path=r'C:\Program Files\poppler-25.11.0\bin')

# Perform OCR on each image
for image in images:
    text = pytesseract.image_to_string(image)
    print(text)