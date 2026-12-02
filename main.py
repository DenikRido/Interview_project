import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("gemini_api_key")

if not api_key:
    raise ValueError("Gemini api_key is missing. check .env file")
client = genai.Client(api_key=api_key)


Model = "gemini-3.5-flash-lite"

system_instruction = ("You are a technical interviewer for a fresher backend developer role. "
    "Ask one question at a time. After the candidate answers, give brief feedback "
    "(what was good, what was missing, a stronger version in 2-3 sentences), "
    "then ask a follow-up question."
    )

history = []

history.append("Interviewer: Start the interview with your first question.")
reply = client.models.generate_content(
    model = Model,
    contents = (f"{system_instruction}\n" + "\n".join(history))
)

print(f"Interviewer: {reply.text}")
history.append(f"Interviewer: {reply.text}")

while True:
    answer = input("\n you type 'quit' to stop: ")
    if answer.lower() == "quit":
        break

    history.append(f"Candidate: {answer}")

    reply = client.models.generate_content(
    model = Model,
    contents = (f"{system_instruction}\n" + "\n".join(history))
    )
    print(f"Interviewer: {reply.text}")
    history.append(f"Interviewer: {reply.text}")