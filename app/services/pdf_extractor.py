import fitz

def extract_text_from_pdf(pdf_path: str) -> str:
  
  extracted_text = ""
  
  with fitz.open(pdf_path) as doc:
    for page in doc:
      
      extracted_text += page.get_text()
  
  
  cleaned_text = extracted_text.strip()
  
  # Heuristic scanned PDF detection
  is_scanned = (
    len(cleaned_text) < 10
  )
  
  return {
    "text": cleaned_text,
    "is_scanned": is_scanned
  }

