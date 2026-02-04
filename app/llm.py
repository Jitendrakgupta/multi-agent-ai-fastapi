from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # must be before getenv

api_key = os.getenv("OPENAI_API_KEY")

print("KEY LOADED:", api_key[:8] if api_key else "NO KEY")  # DEBUG LINE

client = OpenAI(api_key=api_key)

def call_llm(system_prompt, user_prompt, temperature=0.7):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=temperature,
        max_tokens=500
    )
    return response.choices[0].message.content
