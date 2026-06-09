import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.1-flash-lite-preview")

def get_ai_response(user_input, mode):
    prompt = f"""
You are a professional AI coding assistant.

Mode: {mode}

User input:
{user_input}

Give a clear, helpful, and correct response.
"""

    response = model.generate_content(prompt)
    return response.text