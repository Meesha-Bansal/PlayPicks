# routes/watchlist.py

from fastapi import APIRouter, HTTPException, Request, Depends
from models.schemas import MovieRecommendation
from models.recommend import get_movie_by_title
from models.session_store import get_session_watchlist

router = APIRouter(
    prefix="/watchlist",
    tags=["Watchlist"]
)

# Helper to extract session ID (based on client IP for now)
def get_session_id(request: Request) -> str:
    return request.headers.get("X-Session-ID") or request.client.host

@router.post(
    "/add",
    response_model=MovieRecommendation,
    summary="➕ Add movie to watchlist",
    description="Adds a movie to the current session's watchlist based on movie title. Rejects duplicates or invalid titles.",
    response_description="Movie added to watchlist"
)
def add_to_watchlist(
    request: Request,
    movie: dict,
    session_id: str = Depends(get_session_id)
):
    title = movie.get("title")
    if not title:
        raise HTTPException(status_code=400, detail="Title is required.")

    movie_data = get_movie_by_title(title)
    if movie_data is None:
        raise HTTPException(status_code=404, detail="Movie not found.")

    watchlist = get_session_watchlist(session_id)
    if any(m['title'].lower() == title.lower() for m in watchlist):
        raise HTTPException(status_code=409, detail="Movie already in watchlist.")

    watchlist.append(movie_data)
    return movie_data

@router.post(
    "/remove",
    summary="➖ Remove movie from watchlist",
    description="Removes a movie from the session's watchlist by title. If the movie is not present, returns 404.",
    response_description="Removal confirmation message"
)
def remove_from_watchlist(
    request: Request,
    movie: dict,
    session_id: str = Depends(get_session_id)
):
    title = movie.get("title")
    if not title:
        raise HTTPException(status_code=400, detail="Title is required.")

    watchlist = get_session_watchlist(session_id)
    before_len = len(watchlist)
    watchlist[:] = [m for m in watchlist if m['title'].lower() != title.lower()]
    if len(watchlist) == before_len:
        raise HTTPException(status_code=404, detail="Movie not found in watchlist.")
    
    return {"message": f"Removed '{title}' from watchlist."}

@router.get(
    "/view",
    response_model=list[MovieRecommendation],
    summary="👀 View current watchlist",
    description="Retrieves all movies currently in the session's watchlist.",
    response_description="List of movies in watchlist"
)
def view_watchlist(session_id: str = Depends(get_session_id)):
    return get_session_watchlist(session_id)

@router.post(
    "/clear",
    summary="🗑️ Clear entire watchlist",
    description="Clears all movies from the current session's watchlist.",
    response_description="Confirmation message after clearing watchlist"
)
def clear_watchlist(session_id: str = Depends(get_session_id)):
    from models.session_store import SESSIONS
    SESSIONS[session_id] = []
    return {"message": "Watchlist cleared."}