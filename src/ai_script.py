import os
from pathlib import Path
from google import genai
from google.genai import types

API_KEY = os.environ.get("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=API_KEY)

topic = os.environ.get(
    "TREND_TOPIC",
    "Interesting facts about the human brain"
)

prompt = f"""
You are a professional YouTube Shorts scriptwriter.

Create an original English YouTube Shorts script about:
{topic}

Requirements:
- 35 to 45 seconds long.
- Start with a powerful hook.
- Use simple, engaging English.
- Keep sentences short.
- Make the story entertaining and informative.
- Do not invent statistics or facts.
- Avoid unsupported claims.
- Finish with an engaging question.

Return:
TITLE:
SCRIPT:
DESCRIPTION:
HASHTAGS:
"""

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        temperature=0.7,
        max_output_tokens=700
    )
)

result = response.text

if not result:
    raise RuntimeError("Gemini returned an empty response")

output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

(output_dir / "script.txt").write_text(
    result,
    encoding="utf-8"
)

print("SUCCESS: YouTube Shorts script created!")
print(result)
