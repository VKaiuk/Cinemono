import os
import requests
from dotenv import load_dotenv
load_dotenv()

BASE_URL = "https://api.themoviedb.org/3"

def apiClient(endpoint, params={}):
    response = requests.get(
        f"{BASE_URL}/{endpoint}",
        params = {
            **(params or {}),
            "api_key": os.getenv("TMDB_KEY")
        },
        timeout=10
    )

    response.raise_for_status()

    return response.json()