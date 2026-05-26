from services.gemini_vision import summarize_image

result = summarize_image(
  "data/MCQs.pdf"
)

print("\n")
print("=" * 80)
print("GEMINI RESPONSE:\n")
print("=" * 80)
print(result)
print("=" * 80)