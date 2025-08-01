import feedparser
from bs4 import BeautifulSoup
import requests

RSS_FEEDS = [
    "https://www.psychologytoday.com/us/rss",
    "https://timesofindia.indiatimes.com/rssfeeds/1081479906.cms",  # TOI - Lifestyle/Health
    "https://www.healthline.com/rss"  # Healthline
]

def extract_text_from_url(url):
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.content, "html.parser")
        paragraphs = soup.find_all("p")
        return " ".join(p.get_text() for p in paragraphs)
    except Exception as e:
        return ""

def fetch_articles():
    articles = []
    for feed in RSS_FEEDS:
        parsed = feedparser.parse(feed)
        for entry in parsed.entries:
            content = extract_text_from_url(entry.link)
            if content:
                articles.append({
                    "title": entry.title,
                    "link": entry.link,
                    "content": content
                })
    return articles
