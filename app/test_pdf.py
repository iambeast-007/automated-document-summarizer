from services.pdf_extractor import extract_text_from_pdf

text = extract_text_from_pdf("data/sample.pdf")

print(text)