from pydantic import BaseModel

class DocumentInfo(BaseModel):
  filename: str
  is_scanned: bool
  text_length: int
  total_chunks: int

class MetricsInfo(BaseModel):
  processing_time: float

class SummaryContent(BaseModel):
  content: str

class SummaryResponse(BaseModel):
  success: bool
  document: DocumentInfo
  metrics: MetricsInfo
  summary: SummaryContent