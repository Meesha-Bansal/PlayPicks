# models/session_store.py

from typing import Dict, List

# Global in-memory store for all session watchlists
SESSIONS: Dict[str, List[dict]] = {}

def get_session_watchlist(session_id: str) -> List[dict]:
    """
    Get or initialize the watchlist for a given session ID.
    """
    if session_id not in SESSIONS:
        SESSIONS[session_id] = []
    return SESSIONS[session_id]