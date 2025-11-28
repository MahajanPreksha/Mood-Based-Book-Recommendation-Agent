from pydantic import BaseModel, Field
from typing import List

class BookRecommendationRequest(BaseModel):
    """Request model for book recommendations based on mood"""
    mood: str = Field(..., description="The current mood of the user")


class BookRecommendation(BaseModel):
    """A single book recommendation"""
    title: str = Field(description="Book title")
    author: str = Field(description="Book author")
    genre: str = Field(description="Book genre")
    reason: str = Field(description="Why this book matches the user's mood")
    image_link: str = Field(description="Image link to the book")
    book_link: str = Field(description="Link to the book")
    rating: float = Field(description="Rating of the book")
    review_count: int = Field(description="Number of reviews for the book")
    description: str = Field(description="Brief description of the book")


class BookRecommendationResponse(BaseModel):
    """Response model containing a list of book recommendations"""
    mood: str = Field(description="The detected mood")
    recommendations: List[BookRecommendation] = Field(description="List of 3 book recommendations", min_length=3, max_length=3)
    mood_insight: str = Field(description="Brief insight about the mood and reading preferences")