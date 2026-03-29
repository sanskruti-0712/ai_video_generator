import os
import requests
from dotenv import load_dotenv

load_dotenv()

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")

def fetch_image(query, index):
    url = "https://api.pexels.com/v1/search"

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    params = {
        "query": query,
        "per_page": 1
    }

    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    try:
        image_url = data["photos"][0]["src"]["medium"]

        img_data = requests.get(image_url).content

        file_path = f"static/images/scene_{index}.jpg"

        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "wb") as f:
            f.write(img_data)

        return file_path

    except:
        print("Error fetching image for:", query)
        return None