import ollama

def generate_summary(text: str) -> str:
  
  response = ollama.chat(
    model = "phi3:mini",
    messages = [
      {
        "role": "User",
        "content": f"Summarize briefly:\n {text}"
      }
    ]
  )
  
  return response["message"]["content"]