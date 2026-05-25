import os

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
  api_key = os.getenv("GROQ_API_KEY")
)

def generate_summary(text: str) -> str:
  
  prompt = f"""
  You are an AI document summarizer.

  Summarize the following study material clearly in bullet points.
  Do not ask questions.
  Do not request clarification.
  Do not answer MCQs.
  Only summarize the content.

  Document:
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