from services.pdf_extractor import extract_text_from_pdf
from services.summarizer import generate_summary
from services.text_chunker import chunk_text

text = extract_text_from_pdf("data/sample.pdf")

chunks = chunk_text(text, chunk_size = 1000)

all_summaries = []

for index, chunk in enumerate(chunks):
  print(f"\nSummarizing Chunk {index + 1}...")
  summary = generate_summary(chunk)
  all_summaries.append(summary)

final_summary = "\n".join(all_summaries)

print("\nFinal Summary:\n")
print(final_summary)