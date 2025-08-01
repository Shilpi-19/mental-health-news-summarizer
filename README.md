# 🧘 Mental Health & Productivity News Summarizer

A powerful tool to stay updated on mental wellness and productivity trends. This project fetches, summarizes, and visualizes recent news articles, along with a bonus chatbot for burnout-related queries.

---

## 🧠 Problem Statement

With rising stress and burnout levels in Gen Z, remote workers, and professionals, it’s essential to stay informed on practical wellness and productivity strategies. This tool automates that process using LLMs.

---

## 🔍 What It Does

- Collects articles from trusted sites (e.g., PsychologyToday, TOI, Healthline)
- Summarizes using Groq’s LLM or fallback extractive methods
- Classifies into categories: `Stress`, `Mindfulness`, `Focus`, `Burnout`
- Bonus: Visualizes trends (word cloud + category chart)
- Bonus 2: A Groq-powered chatbot answers burnout-related queries

---

## ⚙️ Approach

1. Use **Feedparser + Newspaper3k** to extract full news articles.
2. Summarize with **Groq API** (`llama3-8b-8192`), fallback to extractive summarizer if quota fails.
3. Categorize using keywords and themes.
4. Visualize top words + category distribution using Matplotlib & WordCloud.
5. Add a chatbot using **Flask** for user Q&A.

---

## 🚧 Challenges Faced

- **Title issues** from Google News — fixed using `newspaper3k` for clean parsing.
- **Summarization failures** when Groq quota was exhausted — solved using fallback method.
- **Decommissioned Groq model** — replaced `mixtral-8x7b` with `llama3-8b-8192`.
- **Empty visualizations** — handled with checks and more robust text processing.

---

## 🛠️ Tech Stack

- Python 3.10+
- [Groq API](https://console.groq.com)
- Newspaper3k + Feedparser
- WordCloud + Matplotlib
- Flask (for ChatBot UI)
- dotenv (API key management)

---

## 📂 Project Structure

mental-health-news-summarizer/
├── data/ # Output data (JSON, images)
├── notebooks/ # Jupyter test notebook
│ └── summarizer_test.ipynb
├── src/ # Core scripts
│ ├── fetch_news.py
│ ├── summarize.py
│ ├── categorize.py
│ ├── visualize.py
│ ├── main.py
│ ├── chat.py # CLI-based chatbot
│ └── chatbot_web/
│ ├── app.py # Flask app
│ └── templates/
│ └── index.html
├── .env # API keys
├── .gitignore
├── requirements.txt
├── README.md

## ChatBot Q&A (Web)

Ask natural questions like:
"How to stay focused while working remotely?"
"How do I deal with burnout after long screen time?"