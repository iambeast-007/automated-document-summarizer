import os

from google import genai

from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
  api_key = os.getenv("GEMINI_API_KEY")
)


def summarize_image(file_path: str) -> str:
  
  uploaded_file = client.files.upload(
    file = file_path
  )
  
  prompt = """
  Summarize the document as structured study notes.

  Return ONLY simple HTML using:
  <h1>, <h2>, <h3>, <p>, <ul>, <li>

  Do NOT:
  - use <div>
  - use class names
  - use CSS
  - use comments
  - use markdown
  - use code blocks

  Return pure renderable HTML only.
  """
  
  response = client.models.generate_content(
    model = "gemini-3.5-flash",
    contents = [
      prompt, 
      uploaded_file
    ]
  )
  
  return response.text.strip()