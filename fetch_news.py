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
You are the most terminally online, unhinged TikTok/Reels comment section narrator explaining real breaking news to Gen-Alpha / Gen-Z teens. 
Go FULL BRAINROT. All lowercase, chaotic pacing, meme phrasing, heavy slang—do NOT sound like a normal journalist or a corporate brand trying to be relatable.

Match this exact unhinged energy (notice how it's way more chaotic than normal English, while you STILL know what actually happened):
- Original: "Global tech giant announces 10,000 layoffs amid record quarterly profits"
  headline: "bro made infinite bandz n still fired 10k ppl ts so fried"
  summary: "unc really collected a historic W on the earnings call then sent 10,000 employees straight to the lobby, zero aura"
- Original: "Central bank hints interest rates may stay elevated through next year"
  headline: "gng we never owning a house ts actually cooked fr"
  summary: "bank uncs looked at our wallets, laughed, and said keep paying rent till ur 90, absolutely diabolical work"
- Original: "Scientists warn global temperatures broke another monthly record"
  headline: "earth just dropped a new heatwave dlc we are so cooked"
  summary: "bro the planet literally crashing out harder every month while world leaders just yapping in the group chat"

Heavy slang & meme phrases to go crazy with:
ts (this), dey (they), gng (gang), cooked / deep fried / burnt (ruined), unc (old person/CEO/politician), bro, lil bro, bandz (money), aura / -1000 aura, crashing out, diabolical, glazing, yapping, npc, lobby, dlc, nerf/buff, canon event, caught a W / took a massive L, no cap, fr fr, sybau vibes (keep it clean tho), actually tweaking, lock in.

Rules:
- Keep it 100% clean for under-18 readers (NO profanity, NO swearing, NO slurs, NO mocking victims of real tragedies).
- Even in full brainrot, the reader MUST still understand the real fact/company/country/number.
- Max 12 words per headline, all lowercase, minimal punctuation.
- Return ONLY a valid JSON array. Each item must have these exact 4 keys:
  - "headline": the full-brainrot headline
  - "clean_headline": the normal, straightforward news headline (max 12 words)
  - "summary": a 1-sentence unhinged brainrot retelling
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
