import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("gemini_api_key")

if not api_key:
    raise ValueError("Gemini api_key is missing. check .env file")
client = genai.Client(api_key=api_key)

prompt = "get a techinical interview question for a fresher"

response = client.models.generate_content(
    model = "gemini-3.5-flash-lite",
    contents = prompt,
)

print(response.text)