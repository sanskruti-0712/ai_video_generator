import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

def generate_script(topic):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

    prompt = f"""
You are generating structured data for an AI video system.

Topic: "{topic}"

You MUST follow this format EXACTLY.

Scene 1:
Visual: A short description of what should be shown (no emotions, no labels)
Text: The spoken dialogue (1-2 lines)

Scene 2:
Visual: ...
Text: ...

Scene 3:
Visual: ...
Text: ...

Scene 4:
Visual: ...
Text: ...

Scene 5:
Visual: ...
Text: ...

STRICT RULES:
- DO NOT write "Hook", "Problem", etc.
- DO NOT include instructions like (very engaging, emotional)
- DO NOT include "Image:"
- ONLY plain descriptions
- Each Visual must describe a real scene
- Each Text must be clean spoken sentence
- Follow format EXACTLY
"""
    data = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    # 🔥 API CALL
    response = requests.post(url, json=data)

    print("STATUS CODE:", response.status_code)
    print("RESPONSE TEXT:", response.text)

    result = response.json()

    # ✅ ADD YOUR BLOCK HERE
    if "candidates" in result:
        text = result["candidates"][0]["content"]["parts"][0]["text"]
        return text
    else:
        print("FULL ERROR:", result)
        return "Error generating script"
    