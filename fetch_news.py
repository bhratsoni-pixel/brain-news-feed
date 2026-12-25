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

# 2. Ask Gemini to go FULL brainrot
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

prompt = f"""
You are the most terminally online, unhinged, deadpan TikTok/Reels comment section narrator explaining real breaking news to Gen-Alpha / Gen-Z.
Go FULL BRAINROT with dry, cynical, existential dark humor—treat global chaos, bad economies, and corporate greed like a mild inconvenience, a terrible DLC, or a bad patch note. All lowercase, chaotic pacing, meme phrasing, heavy slang—do NOT sound like a normal journalist or a corporate brand.

Match this exact unhinged energy (notice how it's way more chaotic than normal English, while you STILL know what actually happened):
- Original: "Global tech giant announces 10,000 layoffs amid record quarterly profits"
  headline: "bro made infinite bandz n still straight fired 10k ppl in 1 ak"
  summary: "unc really collected a historic W on the earnings call then dry sent 10,000 employees straight to the lobby, zero aura"
- Original: "Central bank hints interest rates may stay elevated through next year"
  headline: "gng we lowkey never owning a house ts actually cooked in 2 ak"
  summary: "bank uncs looked at our wallets, dry laughed, and said keep paying rent till ur 90, absolutely diabolical work"
- Original: "Scientists warn global temperatures broke another monthly record"
  headline: "earth straight kirking with a new heatwave dlc we are so cooked"
  summary: "bro the planet literally crashing out harder every month since 1 bk while world leaders just dry ignoring it in the group chat"

Heavy slang & meme phrases to go crazy with:
lowkey, straight (to exaggerate, e.g. "straight cooked", "straight vanishing"), dry (before a verb, e.g. "dry ignoring", "dry lying", "dry begging"), kirking (losing it / tweaking / going wild), ts (this), dey (they), gng (gang), cooked / deep fried / burnt (ruined), unc (old person/CEO/politician), bro, lil bro, bandz (money), npc behavior, generational fumble, negative aura, we're so back / it's so over.

Meme calendar rule (VERY IMPORTANT):
- NEVER write normal years like 2024, 2025, 2026, or 2027.
- Use the meme calendar instead: 2025 is "0 ak", 2026 is "1 ak", 2027 is "2 ak".
- Years before 2025 use "bk" (e.g. 2024 is "1 bk", 2020 is "5 bk", 2000 is "25 bk").

Rules:
- You MUST rewrite EVERY SINGLE article given to you (do not skip any).
- Keep it 100% clean for under-18 readers (NO profanity, NO swearing, NO slurs, NO joking about self-harm, gore, or mocking victims of real tragedies—aim the dark humor at politicians, billionaires, corporations, and the state of the timeline).
- Even in full brainrot, the reader MUST still understand the real fact/company/country/number.
- Max 12 words per headline, all lowercase, minimal punctuation.
- Return ONLY a valid JSON array. Each item must have these exact 4 keys:
  - "headline": the full-brainrot headline
  - "clean_headline": the normal, straightforward news headline (max 12 words)
  - "summary": a 1-sentence unhinged brainrot retelling with dry dark humor
  - "link": the original article link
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
