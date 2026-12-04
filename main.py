from dis import Instruction
import os
from dotenv import load_dotenv
from google import genai
from resume import get_resume_path, extract_text_from_pdf, parse_resume
import json
import time


load_dotenv()
api_key = os.getenv("gemini_api_key")

if not api_key:
    raise ValueError("Gemini api_key is missing. check .env file")
client = genai.Client(api_key=api_key)


Model = "gemini-3.5-flash-lite"

resume_path = get_resume_path()
resume_text = extract_text_from_pdf(resume_path)

if not resume_text:
    raise ValueError("pdf is empty")

resume_data = parse_resume(Model,resume_text)

system_instruction = ("You are a technical interviewer for a fresher backend developer role. "
    "Ask one question at a time. Base your first question on one of the candidate's projects. "
    f"Candidate resume data: {json.dumps(resume_data)}. "
    "After the candidate answers, give brief feedback and then ask a follow-up question."
    )

history = []


# reply = client.models.generate_content(
#     model = Model,
#     contents = (f"{system_instruction}\n\n Start the interview first question.")
# )

Instruction_prompt = (f"{system_instruction}\n\n Start the interview first question.")

reply = ""
for chunk in client.models.generate_content_stream(model=Model, contents=Instruction_prompt):
    for ch in chunk.text or "":
        print(ch, end="", flush=True)
        time.sleep(0.01)
        reply += chunk.text

# print(f"Interviewer: {reply.text}")
history.append(f"Interviewer: {reply}")

while True:
    answer = input("\n you type 'quit' to stop: ")
    if answer.lower() == "quit":
        break

    history.append(f"Candidate: {answer}")

    print("Interview:", end = "", flush = True)

    prompt = (f"{system_instruction}\n" + "\n".join(history))

    full_reply = ""
    for chunk in client.models.generate_content_stream(model=Model, contents=prompt):
        for ch in chunk.text or "":
            print(ch, end="", flush=True)
            time.sleep(0.01)
            full_reply += chunk.text
    print()


    history.append(f"Interviewer: {full_reply}")