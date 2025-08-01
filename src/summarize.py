import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
model = "llama3-8b-8192"  # use supported model

def summarize_article(text):
    try:
        prompt = f"Summarize the following mental health/productivity article into 2-3 sentences:\n{text[:4000]}"
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"[ERROR - Summarization]: {e}")
        return "No summary available."
