from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from sentiment import group_reviews
from summarizer import summarize_reviews

app = FastAPI() # Creates the FastAPI application instance

class ReviewsRequest(BaseModel):
    reviews: List[str]

@app.post("/analyze")
def analyze(request: ReviewsRequest):
    grouped = group_reviews(request.reviews)
    summaries = summarize_reviews(grouped)
    return summaries