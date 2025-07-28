from pydantic import BaseModel, Field
from typing import List, Optional

# 🎬 Movie Mode Input
class MovieRequest(BaseModel):
    title: str = Field(..., example="Inception")
    top_n: Optional[int] = Field(10, example=5)

    class Config:
        schema_extra = {
            "example": {
                "title": "Inception",
                "top_n": 5
            }
        }

# 🌈 Mood Mode Input
class MoodRequest(BaseModel):
    mood_label: str = Field(..., example="Drama + Romance")
    genres: Optional[List[str]] = Field(None, example=["Adventure", "Family"])
    language: Optional[str] = Field(None, example="en")
    min_rating: Optional[float] = Field(6.5, example=7.0)
    min_runtime: Optional[int] = Field(60, example=80)
    max_runtime: Optional[int] = Field(180, example=150)
    platforms: Optional[List[str]] = Field(None, example=["Netflix", "Prime"])
    positive_sentiment_only: Optional[bool] = Field(False, example=False)
    top_n: Optional[int] = Field(10, example=5)

    class Config:
        schema_extra = {
            "example": {
                "mood_label": "Drama + Romance",
                "genres": ["Adventure", "Family"],
                "language": "en",
                "min_rating": 7.0,
                "min_runtime": 80,
                "max_runtime": 150,
                "platforms": ["Netflix", "Prime"],
                "positive_sentiment_only": False,
                "top_n": 5
            }
        }

# 🎥 Common Output Schema
class MovieRecommendation(BaseModel):
    title: str = Field(..., example="The Shawshank Redemption")
    poster_url: str = Field(..., example="https://image.tmdb.org/t/p/w500/abc123.jpg")
    vote_average: float = Field(..., example=8.7)
    mood_label: str = Field(..., example="Drama + Inspiration")
    is_on_netflix: bool = Field(..., example=True)
    is_on_prime: bool = Field(..., example=False)
    is_on_hulu: bool = Field(..., example=False)
    is_on_hotstar: bool = Field(..., example=False)
    recommendation_tooltip: Optional[str] = Field(None, example="Critically acclaimed classic")
    review_snippets: Optional[str] = Field(None, example="A masterpiece that transcends time.")

# 🆔 Watchlist: Session ID Input
class SessionIDRequest(BaseModel):
    session_id: str = Field(..., example="127.0.0.1")

# ➕➖ Watchlist: Add/Remove Request
class WatchlistUpdateRequest(BaseModel):
    session_id: str = Field(..., example="127.0.0.1")
    movie_title: str = Field(..., example="Inception")

# ✅ Watchlist Output (reuses MovieRecommendation list)
WatchlistResponse = List[MovieRecommendation]