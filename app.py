from fastapi import FastAPI, HTTPException
from models import BookRecommendationRequest, BookRecommendationResponse
from book_recommendation_agent import recommend_books

app = FastAPI(title="Mood-based Book Recommendation Agent", version="1.0.0")

@app.get("/")
def root():
    return {"status": "ok", "message": "Use POST /recommend with { mood: '...' }"}

@app.post("/recommend", response_model=BookRecommendationResponse)
def recommend(request: BookRecommendationRequest):
    result = recommend_books(request)
    if result is None:
        raise HTTPException(status_code=500, detail="Agent failed to generate recommendations.")
    return result