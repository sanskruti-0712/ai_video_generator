import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

def extract_keywords(text):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"
    
    prompt = f"""
Extract 2 to 3 highly visual, descriptive keywords from the following text for an image search query.
Only output the keywords separated by spaces, with no extra text or punctuation.
Text: "{text}"
"""
    data = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        if "candidates" in result:
            keywords = result["candidates"][0]["content"]["parts"][0]["text"].strip()
            return keywords
    except Exception as e:
        print(f"Error fetching keywords from Gemini: {e}")
    
    # Fallback
    words = text.lower().split()
    stopwords = ["a", "the", "at", "with", "on", "in", "of", "and", "to", "is", "are", "it"]
    keywords = [w for w in words if w not in stopwords]
    return " ".join(keywords[:3])