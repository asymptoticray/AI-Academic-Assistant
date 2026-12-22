from google import genai
import os

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def generate_with_gemini(prompt: str) -> str:
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
    )

    return response.text