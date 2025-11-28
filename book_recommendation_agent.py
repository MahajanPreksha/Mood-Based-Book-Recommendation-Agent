import logging
from models import *
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel

logger = logging.getLogger(__name__)

model = GoogleModel(model_name="gemini-2.0-flash")
book_recommendation_agent = Agent(model,
    output_type=BookRecommendationResponse,
    system_prompt="""
    You are a knowledgeable book recommendation assistant.

    Based on the user's mood, recommend 3 books that would be perfect for them.
    Consider classic and contemporary literature across various genres.
    
    For each book, provide:
    - Complete and accurate title and author
    - Appropriate genre classification
    - Thoughtful reason why it matches their mood
    - A realistic Goodreads-style rating (between 3.5 and 4.8)
    - A realistic review count (between 1000 and 500000)
    - A brief, engaging description (2-3 sentences)
    - Use placeholder links in this format:
      * image_link: "https://covers.openlibrary.org/b/isbn/[ISBN]-M.jpg"
      * book_link: "https://www.goodreads.com/book/show/[book-title-slug]"
    
    Be empathetic and understanding of their mood. Choose books that genuinely 
    match the emotional state described.
    """
)

def recommend_books(request: BookRecommendationRequest) -> BookRecommendationResponse:
    """Get book recommendations based on user's mood"""
    prompt = f"User is feeling {request.mood}. Recommend 3 books that would be perfect for them."
    response = book_recommendation_agent.run_sync(prompt)
    return response.output
