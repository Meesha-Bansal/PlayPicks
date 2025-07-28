import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.recommend_movie import router as movie_router
from routes.recommend_mood import router as mood_router
from routes.watchlist import router as watchlist_router

app = FastAPI(
    title="🎬 PlayPicks API",
    description="An intelligent movie and mood-based recommendation engine built with FastAPI.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 🔐 Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API routes
app.include_router(movie_router)
app.include_router(mood_router)
app.include_router(watchlist_router)

# Health & Meta Routes
@app.get("/", tags=["Health"])
def root():
    return {"status": "✅ PlayPicks backend is running!"}

@app.get("/status", tags=["Health"])
def status():
    return {"status": "ok"}

@app.get("/version", tags=["Meta"])
def version():
    return {"version": app.version}

@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok", "version": app.version}