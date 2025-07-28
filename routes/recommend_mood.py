# routes/recommend_mood.py

from fastapi import APIRouter, HTTPException
from models.schemas import MoodRequest, MovieRecommendation
from models.recommend import recommend_by_mood

router = APIRouter(
    prefix="/recommend-mood",
    tags=["Mood Recommendation"]
)

@router.post(
    "/",
    response_model=list[MovieRecommendation],
    summary="🌈 Recommend movies by mood & preferences",
    description="""
Get intelligent movie recommendations based on your mood, preferred genres, languages, platforms, and filters like runtime or sentiment.

**Supports:**
- Partial mood match (e.g., "Drama", "Romance", or "Drama + Romance")
- Optional filters for platform (Netflix, Prime), rating, runtime, sentiment
- Results sorted by IMDb rating

**Returns:**  
Top N movies matching your mood and filters.
    """,
    response_description="List of recommended movies matching mood and filters"
)
def recommend_by_mood_api(request: MoodRequest):
    """
    Recommend movies based on user's mood, genre, platform, and filter preferences.
    """
    try:
        recommendations = recommend_by_mood(
            mood_label=request.mood_label,
            genres=request.genres,
            language=request.language,
            min_rating=request.min_rating,
            min_runtime=request.min_runtime,
            max_runtime=request.max_runtime,
            platforms=request.platforms,
            positive_sentiment_only=request.positive_sentiment_only,
            top_n=request.top_n
        )

        if recommendations.empty:
            raise HTTPException(status_code=404, detail="⚠️ No matching movies found for the selected mood and filters.")

        return recommendations.to_dict(orient="records")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"🔥 Internal Server Error: {str(e)}")