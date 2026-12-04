import os
import pdfplumber
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("gemini_api_key")

if not api_key:
    raise ValueError("Gemini api_key is missing. check .env file")
client = genai.Client(api_key=api_key)

def get_resume_path() -> str:
    while True:
        path = input("Enter resume pdf path : ").strip().strip('"')
        if path.lower().endswith(".pdf") and os.path.isfile(path):
            return path
        print("wrong path")

def extract_text_from_pdf(path: str) ->str:
    pages_text = []

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            pages_text.append(page.extract_text() or "")
    return "\n".join(pages_text).strip()

def parse_resume(Model, resume_text: str):
    prompt = f"""
Extract the following from the resume below and return ONLY valid JSON, no extra text.
Keys: name, skills (list of strings),
projects (list of objects with title, description, tech_stack),
experience (list of objects with role, company, highlights),
education (list of strings).
Use empty lists or null for missing fields.

Resume:
{resume_text}
"""
    reply = client.models.generate_content(
        model = Model,
        contents = prompt
    )
    raw = reply.text.strip().removeprefix("'''json").removeprefix("'''").removesuffix("'''").strip()
    return json.loads(raw)





