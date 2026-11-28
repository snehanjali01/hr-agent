import os

from dotenv import load_dotenv
from google import genai

load_dotenv()  # reads .env into environment variables
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

client = genai.Client()  # picks up GEMINI_API_KEY
response = client.models.generate_content(
    model=MODEL,
    contents="In one sentence, what does an HR assistant do?",
)
print(f"{MODEL}: {response.text}")
