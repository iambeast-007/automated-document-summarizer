from services.text_chunker import chunk_text
from services.pdf_extractor import extract_text_from_pdf

text = extract_text_from_pdf("data/sample.pdf")

chunks = chunk_text(text)

print(f"Total chunks: {len(chunks)}\n")

print("First chunk:\n")
print(chunks[0])

print("\nChunk lengths:\n")
for index, chunk in enumerate(chunks):
  print(f"Chunk {index + 1}: {len(chunk)} characters")