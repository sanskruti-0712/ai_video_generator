def extract_keywords(text):
    words = text.lower().split()

    # remove common useless words
    stopwords = ["a", "the", "at", "with", "on", "in", "of", "and", "to"]

    keywords = [w for w in words if w not in stopwords]

    return " ".join(keywords[:4])  # limit to 3-4 words