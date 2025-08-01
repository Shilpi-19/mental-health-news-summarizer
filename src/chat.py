import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Load API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
assert GROQ_API_KEY, "GROQ_API_KEY not set in .env file"

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

def ask_groq(query: str, model="llama3-8b-8192"):
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful mental wellness assistant. Provide actionable, calm, and empathetic advice."},
                {"role": "user", "content": query}
            ],
            temperature=0.7,
            max_tokens=300
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"[ERROR] Could not get response: {str(e)}"

if __name__ == "__main__":
    print("🧠 Mental Wellness Q&A ChatBot (type 'exit' to quit)\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye 👋")
            break
        answer = ask_groq(user_input)
        print(f"Bot: {answer}\n")
