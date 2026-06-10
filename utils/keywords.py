from utils.gemini import call_gemini

def extract_keywords(text):
    prompt = f"""
Extract 2 to 3 highly visual, descriptive keywords from the following text for an image search query.
Only output the keywords separated by spaces, with no extra text or punctuation.
Text: "{text}"
"""
    result = call_gemini(prompt)
    if result:
        return result.strip()
    
    # Fallback
    words = text.lower().split()
    stopwords = ["a", "the", "at", "with", "on", "in", "of", "and", "to", "is", "are", "it"]
    keywords = [w for w in words if w not in stopwords]
    return " ".join(keywords[:3])