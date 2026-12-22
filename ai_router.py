from gemini_client import generate_with_gemini
from groq_client import generate_with_groq

PRIMARY_AI = "gemini"   # "groq" or "gemini"

def generate_summary(prompt: str) -> str:

    if PRIMARY_AI == "groq":
        try:
            print("🚀 Trying Groq...")
            print("🤖 Generating summary...")
            return generate_with_groq(prompt)
        except Exception as e:
            print(f"⚠️ Groq failed: {e}")
            print("🤖 Switching to Gemini...")
            return generate_with_gemini(prompt)

    else:
        try:
            print("🤖 Trying Gemini...")
            print("🤖 Generating summary...")
            return generate_with_gemini(prompt)
        except Exception as e:
            print(f"⚠️ Gemini failed: {e}")
            print("🚀 Switching to Groq...")
            return generate_with_groq(prompt)