import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def summarize_reviews(grouped_reviews):
    summaries = {}

    for sentiment, reviews in grouped_reviews.items():
        if not reviews:
            summaries[sentiment] = "No reviews in this category."
            continue

        reviews_text = "\n".join(reviews)

        prompt = f"""You are a review analyst.
Here are some {sentiment} reviews:

{reviews_text}

Write a short, clear summary (2-3 sentences) of what customers are saying in these {sentiment} reviews.
Return only the summary, nothing else."""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        summaries[sentiment] = response.choices[0].message.content

    return summaries