import requests # to make HTTP calls to HuggingFace API
import os
from dotenv import load_dotenv # to load .env file

load_dotenv()

HF_API_TOKEN = os.getenv("HF_API_TOKEN")
API_URL = "https://router.huggingface.co/hf-inference/models/nlptown/bert-base-multilingual-uncased-sentiment"
headers = {"Authorization": f"Bearer {HF_API_TOKEN}"}

def score_review(text):
    response = requests.post(API_URL, headers=headers, json={"inputs": text})
    
    if not response.text:
        return "neutral"

    result = response.json()

    if isinstance(result, dict) and "error" in result:
        return "neutral"

    if not result or not isinstance(result[0], list) or not result[0]:
        return "neutral"

    top = result[0][0]["label"]
    stars = int(top[0])

    if stars >= 4:
        return "positive"
    elif stars == 3:
        return "neutral"
    else:
        return "negative"

def group_reviews(reviews):
    grouped = {"positive": [], "neutral": [], "negative": []}
    for review in reviews:
        sentiment = score_review(review)
        grouped[sentiment].append(review)
    return grouped