# routes/recommend_movie.py

import pandas as pd
import os
import ast
import math
from fastapi import APIRouter, HTTPException
from models.schemas import MovieRequest, MovieRecommendation
from models.recommend import recommend_movies

# Load dataset
df = pd.read_csv("data/intermediate/movies_merged.csv")

list_columns = ["genres", "top_cast", "review_snippets"]

# Parse list columns
for col in list_columns:
    if col in df.columns:
        df[col] = df[col].apply(lambda x: ast.literal_eval(x) if isinstance(x, str) else [])

# Router
router = APIRouter(
    prefix="/recommend-movie",
    tags=["Movie Recommendation"]
)

# 🔷 Utility: sanitize dict/list by replacing NaN, inf, -inf → None
def sanitize_json(data):
    if isinstance(data, dict):
        return {k: sanitize_json(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [sanitize_json(v) for v in data]
    elif isinstance(data, float):
        if math.isnan(data) or math.isinf(data):
            return None
        else:
            return data
    else:
        return data


# 🔷 POST: recommend by movie title
@router.post(
    "/",
    response_model=list[MovieRecommendation],
    summary="🎬 Recommend similar movies by title",
    description="""
Get movie recommendations based on a given movie title using cosine similarity.  
If the exact title is not found, fuzzy matching is used to find a close match.

**Returns:**  
- List of top similar movies with metadata (poster, rating, platforms, etc.)
- Ordered by similarity
""",
    response_description="List of recommended movies similar to the input title"
)
def recommend_by_movie(request: MovieRequest):
    """
    Recommend similar movies based on a given movie title using cosine similarity.
    """
    try:
        recommendations = recommend_movies(
            input_title=request.title,
            top_n=request.top_n
        )

        if recommendations.empty:
            raise HTTPException(status_code=404, detail="❌ No similar movies found for the given title.")

        records = recommendations.to_dict(orient="records")
        return sanitize_json(records)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"🔥 Internal Server Error: {str(e)}")


# 🔷 GET: movie details by title
@router.get(
    "/movie/{title}",
    summary="🎬 Get movie details by title",
    response_description="Full details of the requested movie"
)
def get_movie_by_title(title: str):
    """
    Get the movie details for a specific title.
    """
    movie_row = df[df['title'].str.lower() == title.lower()]
    if movie_row.empty:
        raise HTTPException(status_code=404, detail="❌ Movie not found")

    movie = movie_row.iloc[0].to_dict()
    return sanitize_json(movie)