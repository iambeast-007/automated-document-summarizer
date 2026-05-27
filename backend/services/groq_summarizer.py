import os

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
  api_key = os.getenv("GROQ_API_KEY")
)

def generate_summary(text: str) -> str:
  
  prompt = f"""
  Summarize the following content into clean, structured study notes with short headings and concise explanations.
  Strictly avoid using markdown formatting like:
  " #, ##, **, or bullet "
  
  requirements:
  - Make the output look like an html page.
  content:
  {text}
  """
  
  response = client.chat.completions.create(
    model = "llama-3.1-8b-instant",
    messages = [
      {
        "role": "user",
        "content": prompt
      }
    ],
    temperature = 0.3,
  )
  
  return response.choices[0].message.content