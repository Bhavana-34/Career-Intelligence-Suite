import requests
import os
from dotenv import load_dotenv

load_dotenv()

url = "https://jsearch.p.rapidapi.com/search"

headers = {
    "X-RapidAPI-Key": os.getenv("RAPIDAPI_KEY"),
    "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
}

params = {"query": "data scientist in india"}

res = requests.get(url, headers=headers, params=params)

print(res.status_code)
print(res.json())