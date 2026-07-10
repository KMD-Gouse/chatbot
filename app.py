import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

while True:
    question = input("You: ")
    if question.lower() in ["exit", "quit", "bye"]:
        print("Bot: Goodbye!")
        break

    response = model.generate_content(question)
    print("Bot:", response.text)
