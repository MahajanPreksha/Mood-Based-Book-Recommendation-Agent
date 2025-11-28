# Mood-Based Book Recommendation Agent
An intelligent book recommendation system powered by Google's Gemini AI that suggests personalized books based on your current mood.

## Features
- **Mood-based recommendations**: Get 3 tailored book suggestions based on how you're feeling
- **Comprehensive book information**: Each recommendation includes title, author, genre, rating, reviews and description
- **AI-powered insights**: Receive thoughtful explanations for why each book matches your mood
- **RESTful API**: FastAPI-powered web service for easy integration
- **Easy-to-use CLI**: Simple command-line interface for quick recommendations

## Prerequisites
- Python 3.10 or higher
- Google API Key (for Gemini AI access)

## Installation
1. **Clone or navigate to the project directory**:
```bash
cd Mood-Based-Book-Recommendation-Agent
```

2. **Create a virtual environment** (recommended):
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Set up your Google API Key**:
  Get your API key from [Google AI Studio](https://aistudio.google.com/app/api-keys), then set it as an environment variable:

   **On macOS/Linux**:
   ```bash
   export GOOGLE_API_KEY='your-api-key-here'
   ```

   **On Windows (Command Prompt)**:
   ```cmd
   set GOOGLE_API_KEY=your-api-key-here
   ```

   **On Windows (PowerShell)**:
   ```powershell
   $env:GOOGLE_API_KEY="your-api-key-here"
   ```

## Usage via Web API (Recommended)
Run the FastAPI server:
```bash
uvicorn app:app --reload
```

The API will be available at `http://localhost:8000`

#### API Endpoints
- **GET `/`**: Health check endpoint
  ```bash
  curl http://localhost:8000/
  ```

- **POST `/recommend`**: Get book recommendations
  ```bash
  curl -X POST http://localhost:8000/recommend \
    -H "Content-Type: application/json" \
    -d '{"mood": "joy"}'
  ```

- **Interactive API Documentation**: Visit `http://localhost:8000/docs` for Swagger UI

### Example Response
```json
{
  "mood": "joy",
  "recommendations": [
    {
      "title": "Pride and Prejudice",
      "author": "Jane Austen",
      "genre": "Classic Literature",
      "reason": "Austen's wit and the charming love story are sure to amplify feelings of joy.",
      "image_link": "https://covers.openlibrary.org/b/isbn/9780141439518-M.jpg",
      "book_link": "https://www.goodreads.com/book/show/1885.Pride_and_Prejudice",
      "rating": 4.28,
      "review_count": 380000,
      "description": "A sparkling comedy of manners, Pride and Prejudice follows the spirited Elizabeth Bennet as she navigates love, class, and society in 19th-century England. With its witty dialogue and heartwarming conclusion, this novel is a celebration of love and happiness."
    },
    {
      "title": "The House in the Cerulean Sea",
      "author": "T.J. Klune",
      "genre": "Fantasy",
      "reason": "This heartwarming story about found family and acceptance is an uplifting read that will enhance feelings of joy.",
      "image_link": "https://covers.openlibrary.org/b/isbn/9781250217288-M.jpg",
      "book_link": "https://www.goodreads.com/book/show/45049926-the-house-in-the-cerulean-sea",
      "rating": 4.39,
      "review_count": 180000,
      "description": "A social worker investigates a magical orphanage and discovers a family where kindness and acceptance bloom. This enchanting novel is a warm hug in book form."
    },
    {
      "title": "Anne of Green Gables",
      "author": "L.M. Montgomery",
      "genre": "Children's Literature",
      "reason": "Anne's optimistic spirit and joyful outlook on life are infectious, making this a perfect read to enhance a happy mood.",
      "image_link": "https://covers.openlibrary.org/b/isbn/9780770430401-M.jpg",
      "book_link": "https://www.goodreads.com/book/show/8127.Anne_of_Green_Gables",
      "rating": 4.25,
      "review_count": 250000,
      "description": "Follow the adventures of Anne Shirley, an imaginative and talkative orphan, as she finds a home and discovers the beauty of life in Avonlea. This classic tale is a celebration of childhood, friendship, and the simple joys of life."
    }
  ],
  "mood_insight": "When you're feeling joyful, books that offer heartwarming stories, witty humor, and optimistic characters can amplify your positive mood. These selections provide a mix of classic charm and contemporary heartwarming narratives to keep your spirits high."
}
```

## Project Structure
```
.
├── app.py                         # FastAPI web service
├── book_recommendation_agent.py   # Main agent implementation
├── models.py                      # Pydantic data models
├── requirements.txt               # Project dependencies
├── README.md                      # This file
└── .gitignore                     # Git ignore configuration
```

## Components:
### API ([`app.py`](app.py))
- **FastAPI application**: RESTful web service
- **[`/recommend`](app.py)** endpoint: POST endpoint for book recommendations
- Uses [`BookRecommendationRequest`](models.py) and [`BookRecommendationResponse`](models.py) models

### Models ([`models.py`](models.py))
- **[`BookRecommendationRequest`](models.py)**: Input model for user mood
- **[`BookRecommendation`](models.py)**: Single book recommendation with details
- **[`BookRecommendationResponse`](models.py)**: Complete response with 3 recommendations and mood insight

### Agent ([`book_recommendation_agent.py`](book_recommendation_agent.py))
- Uses Google's Gemini 2.0 Flash model
- Implements structured output using Pydantic models
- Provides empathetic and context-aware recommendations
- [`recommend_books`](book_recommendation_agent.py) function: Core recommendation logic

## Technologies Used:
- **FastAPI**: Modern web framework for building APIs
- **Uvicorn**: ASGI server for running the FastAPI application
- **Pydantic**: Data validation and settings management
- **PydanticAI**: Framework for building type-safe AI agents
- **Google Gemini**: Large language model for generating recommendations