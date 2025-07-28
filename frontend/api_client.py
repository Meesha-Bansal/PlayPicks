# frontend/api_client.py

import requests
import streamlit as st

class APIClient:
    """
    Client to communicate with the FastAPI backend.
    """

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        })
        self.timeout = 15  # seconds

    def _request(self, method: str, endpoint: str, data=None, params=None):
        """
        Internal helper for HTTP requests with error handling.
        """
        url = f"{self.base_url}{endpoint}"
        try:
            if method == 'GET':
                resp = self.session.get(url, params=params, timeout=self.timeout)
            elif method == 'POST':
                resp = self.session.post(url, json=data, timeout=self.timeout)
            elif method == 'DELETE':
                resp = self.session.delete(url, json=data, timeout=self.timeout)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            resp.raise_for_status()
            return resp.json()
        
        except requests.exceptions.RequestException as e:
            st.error(f"⚠️ API Error: {e}")
            return None

    # --- Movie-based Recommendations ---
    def get_movie_recommendations(self, title: str, top_n: int = 10):
        """
        POST /recommend-movie/
        """
        payload = {"title": title, "top_n": top_n}
        return self._request("POST", "/recommend-movie/", data=payload) or []
    
    def get_movie_details(self, title: str):
        """
        GET /recommend-movie/movie/{title}
        Fetch details of a movie by its exact title.
        """
        endpoint = f"/recommend-movie/movie/{title}"
        return self._request("GET", endpoint)

    # --- Mood-based Recommendations ---
    def get_mood_recommendations(
        self,
        mood_label: str,
        genres=None,
        language=None,
        min_rating=6.5,
        min_runtime=60,
        max_runtime=180,
        platforms=None,
        positive_sentiment_only=False,
        top_n=10
    ):
        """
        POST /recommend-mood/
        """
        payload = {
            "mood_label": mood_label,
            "min_rating": min_rating,
            "min_runtime": min_runtime,
            "max_runtime": max_runtime,
            "positive_sentiment_only": positive_sentiment_only,
            "top_n": top_n
        }

        if genres:
            payload["genres"] = genres
        if language:
            payload["language"] = language
        if platforms:
            payload["platforms"] = platforms

        return self._request("POST", "/recommend-mood/", data=payload) or []

    # --- Watchlist ---
    def add_to_watchlist(self, title: str):
        """
        POST /watchlist/add
        """
        payload = {"title": title}
        return self._request("POST", "/watchlist/add", data=payload)

    def remove_from_watchlist(self, title: str):
        """
        POST /watchlist/remove
        """
        payload = {"title": title}
        return self._request("POST", "/watchlist/remove", data=payload)

    def clear_watchlist(self):
        """
        POST /watchlist/clear
        """
        return self._request("POST", "/watchlist/clear")

    def get_watchlist(self):
        """
        GET /watchlist/view
        """
        return self._request("GET", "/watchlist/view") or []