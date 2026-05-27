
from fastapi import (
  APIRouter,
  UploadFile,
  File,
  HTTPException
)

from services.summarization_service import process_document
from schemas.summary_schema import (
  SummaryResponse
)
from pathlib import Path

router = APIRouter()

UPLOAD_DIR = Path("uploads")

@router.post("/summarize", response_model = SummaryResponse)
async def summarize_pdf( file: UploadFile = File(...)):
  
  if file.content_type != "application/pdf":
    raise HTTPException(
      status_Code = 400,
      detail = "Only pdf files are allowed for now."
      
    )
  
  file_path = UPLOAD_DIR / file.filename
  
  with open(file_path, "wb") as buffer:
    content = await file.read()
    buffer.write(content)
  
  result =  process_document(
    str(file_path)
  )
  
  return {
    "success": True,
    
    "document": {
      "filename": file.filename,
      "is_scanned": result["is_scanned"],
      "text_length": result["text_length"],
      "total_chunks": result["total_chunks"]
    },
    
    "metrics": {
      "processing_time": result["processing_time"]
    },
    
    "summary": {
      "content": result["summary"]
    }
  }
  