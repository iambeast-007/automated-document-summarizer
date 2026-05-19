from services.pdf_extractor import extract_text_from_pdf
from services.summarizer import generate_summary

text = extract_text_from_pdf("data/sample.pdf")

summary = generate_summary(text[:1000])

print("\nSummary:\n")
print(summary)