import os
import json
import feedparser
from google import genai

# 1. Grab real headlines from free public news feeds
FEEDS = [
    "http://feeds.bbci.co.uk/news/world/rss.xml",
    "https://techcrunch.com/feed/"
]

raw_headlines = []
for url in FEEDS:
    feed = feedparser.parse(url)
    for entry in feed.entries[:5]:
        raw_headlines.append({
            "original": entry.title,
            "link": entry.link
        })

# 2. Ask Gemini to rewrite them in brain-rot slang
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

prompt = f"""
Rewrite these news headlines into short, chaotic, funny Gen-Z / brain-rot slang suitable for a phone home-screen widget.
Rules:
- Keep it understandable so the reader STILL knows what actually happened.
- Max 12 words per headline.
- Add a 1-sentence plain summary under each so people aren't totally lost.
- Return ONLY a valid JSON array with keys: "headline", "summary", "link". No extra text, no markdown code blocks.

Headlines:
{json.dumps(raw_headlines, indent=2)}
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

# 3. Clean up the answer and save it to news.json
text = response.text.strip()
if text.startswith("```"):
    text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()

with open("news.json", "w", encoding="utf-8") as f:
    f.write(text)

print("Successfully updated news.json!")
