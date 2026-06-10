import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

def call_gemini(prompt):
    models = ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-flash-lite-latest"]
    
    for model in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={API_KEY}"
        data = {
            "contents": [{"parts": [{"text": prompt}]}]
        }
        try:
            response = requests.post(url, json=data)
            if response.status_code == 200:
                result = response.json()
                if "candidates" in result:
                    return result["candidates"][0]["content"]["parts"][0]["text"]
            else:
                print(f"Gemini API: Model {model} failed with status {response.status_code}: {response.text}")
        except Exception as e:
            print(f"Gemini API: Error contacting model {model}: {e}")
            
    return None
