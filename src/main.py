import os
import json
from fetch_news import fetch_articles
from summarize import summarize_article
from categorize import categorize_summary
from visualize import generate_wordcloud, generate_category_chart

DATA_DIR = os.path.join(os.path.dirname(__file__), "../data")
os.makedirs(DATA_DIR, exist_ok=True)

print("🔎 Fetching news...")
articles = fetch_articles()

print("✍️ Summarizing and categorizing...")
results = []
for article in articles:
    summary = summarize_article(article["content"])
    category = categorize_summary(summary)
    results.append({
        "title": article["title"],
        "link": article["link"],
        "summary": summary,
        "category": category
    })

with open(os.path.join(DATA_DIR, "output.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
print(f"[✔] Saved output to {os.path.join(DATA_DIR, 'output.json')}")

print("📊 Generating visualizations...")
generate_wordcloud([r["summary"] for r in results], DATA_DIR)
generate_category_chart(results, DATA_DIR)
print("✅ Done!")
