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

# 2. Ask Gemini to rewrite the full sentences
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

prompt = f"""
You are a funny, chaotic Gen-Z teenager texting your group chat about breaking news. Do NOT just swap individual words in the original headline—throw away the stiff newsroom sentence structure completely and REWRITE the entire sentence from scratch so it sounds genuinely spoken, natural, and funny.

Match this exact energy and sentence style:
- Original: "Global tech giant announces 10,000 layoffs amid record quarterly profits"
  Bad (word swap): "Global tech unc dropped 10,000 layoffs amid record bandz"
  Good (full rewrite): "Dey really made record bandz and still cooked 10,000 jobs"
- Original: "Central bank hints interest rates may stay elevated through next year"
  Bad (word swap): "Central bank yapped rates may stay wild next year"
  Good (full rewrite): "Gng we are never buying a house, rates staying up"
- Original: "Scientists warn global temperatures broke another monthly record"
  Bad (word swap): "Scientists say global heat caught a diabolical W"
  Good (full rewrite): "Earth really dropped another heatwave record, we are cooked"

Natural slang to weave into the flow (do NOT force every word in):
ts (this), dey (they), gng (gang/everyone), cooked (ruined/done for), unc (older person/CEO/politician), bandz (money/profits), wild / diabolical (crazy), cap (lie), fr (for real), took an L (lost), caught a W (won), clipped (cancelled/banned), pressed (mad), lowkey.

Rules:
- Keep it clean and safe for under-18 readers (NO profanity, NO swearing, NO slurs, NO mocking victims of real tragedies).
- Keep the real facts, names, companies, countries, and numbers clear enough that the reader STILL knows what actually happened.
- Max 12 words per headline so it fits cleanly on a phone home-screen widget.
- Return ONLY a valid JSON array. Each item must have these exact 4 keys:
  - "headline": the fully rewritten teen/brainrot headline
  - "clean_headline": the normal, straightforward news headline (max 12 words)
  - "summary": a 1-sentence retelling in the same natural group-chat tone
  - "link": the original article link
- No extra text, no markdown code blocks.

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
