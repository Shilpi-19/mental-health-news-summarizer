from wordcloud import WordCloud
import matplotlib.pyplot as plt
from collections import Counter
import os

def generate_wordcloud(texts, output_path):
    if not texts:
        print("[SKIP] No text for word cloud.")
        return
    text = " ".join(texts)
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)
    wc.to_file(os.path.join(output_path, "wordcloud.png"))
    print("[✔] Saved word cloud.")

def generate_category_chart(data, output_path):
    counter = Counter([item["category"] for item in data if item.get("category")])
    if not counter:
        print("[SKIP] No categories to plot.")
        return
    plt.figure(figsize=(10, 5))
    plt.bar(counter.keys(), counter.values(), color="skyblue")
    plt.title("Article Categories")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.savefig(os.path.join(output_path, "category_chart.png"))
    plt.close()
    print("[✔] Saved category chart.")
