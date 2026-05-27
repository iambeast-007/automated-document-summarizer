from services.pdf_extractor import (
  extract_text_from_pdf
)

from services.text_chunker import (
  chunk_text
)

from services.groq_summarizer import (
  generate_summary
)

from services.gemini_vision import (
  summarize_image
)

import time

def process_document(
  file_path: str
):
  
  start_time = time.time()
  
  pdf_result = extract_text_from_pdf(
    file_path
  )
  
  chunks = []
  
  if not pdf_result["is_scanned"]:
    
    chunks = chunk_text(
      pdf_result["text"]
    )
    
  summary = ""
  
  # =========================
  # Scanned PDF → Gemini
  # =========================
  
  if pdf_result["is_scanned"]:
    
    summary = summarize_image(
      file_path
    )
  
  # =========================
  # Text PDF → Groq
  # =========================
  elif chunks:
    
    summary = generate_summary(
      chunks[0]
    )
  
  end_time = time.time()
  
  processing_time = round(end_time - start_time, 2)
  
  return {
    "is_scanned": pdf_result["is_scanned"],
    "text_length": len(pdf_result["text"]),
    "total_chunks": len(chunks),
    "summary": summary,
    "processing_time": processing_time
  }