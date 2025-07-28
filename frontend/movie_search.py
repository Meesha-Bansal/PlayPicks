# movie_search.py

import streamlit as st
import asyncio
from api_client import get_movie_recommendations
from config import GLASS_THEME

def render_search_tab():
    """Main search interface with search bar, recent searches, and results."""
    st.markdown('<div class="search-container">', unsafe_allow_html=True)
    
    # Search bar section
    render_search_bar()
    
    # Recent searches section
    render_recent_searches()
    
    # Search results section
    if st.session_state.get('search_results'):
        display_search_results()
    elif st.session_state.get('search_performed'):
        st.markdown(
            '<div class="no-results">🎬 No movies found. Try a different search term!</div>',
            unsafe_allow_html=True
        )
    else:
        # Welcome state
        st.markdown("""
        <div class="welcome-search">
            <h2>🔍 Discover Your Next Favorite Movie</h2>
            <p>Search for any movie to get personalized recommendations based on your taste</p>
            <div class="search-tips">
                <h4>💡 Search Tips:</h4>
                <ul>
                    <li>Try popular movies like "Inception", "Avatar", or "The Dark Knight"</li>
                    <li>Don't worry about exact spelling - we'll find close matches</li>
                    <li>Get 10 similar movies with each search</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_search_bar():
    """Search input with autocomplete and search button."""
    st.markdown('<div class="search-bar-container">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([4, 1])
    
    with col1:
        search_query = st.text_input(
            label="Movie Search",
            placeholder=" Enter a movie title (e.g., Inception, Avatar, Dark Knight)...",
            key="movie_search_input",
            # label_visibility="collapsed"
        )
    
    with col2:
        search_button = st.button(
            "🔍 Search",
            key="search_button",
            type="primary",
            use_container_width=True
        )
    
    # Handle search on button click or Enter
    if search_button or (search_query and search_query != st.session_state.get('last_search', '')):
        if search_query.strip():
            handle_movie_search(search_query.strip())
        else:
            st.warning("⚠️ Please enter a movie title to search!")
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_recent_searches():
    """Display recent search pills for quick access."""
    if 'recent_searches' not in st.session_state:
        st.session_state.recent_searches = []
    
    if st.session_state.recent_searches:
        st.markdown('<div class="recent-searches">', unsafe_allow_html=True)
        st.markdown('<h4>🕐 Recent Searches:</h4>', unsafe_allow_html=True)
        
        # Create columns for recent search pills
        cols = st.columns(min(len(st.session_state.recent_searches), 5))
        
        for i, search_term in enumerate(st.session_state.recent_searches[:5]):
            with cols[i]:
                if st.button(
                    f"🎬 {search_term}",
                    key=f"recent_search_{i}",
                    help=f"Search again for {search_term}"
                ):
                    handle_movie_search(search_term)
        
        # Clear recent searches button
        if st.button("🗑️ Clear Recent", key="clear_recent"):
            st.session_state.recent_searches = []
            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)

def display_search_results():
    """Display movie recommendation results in a grid layout."""
    results = st.session_state.search_results
    
    st.markdown(f"""
    <div class="results-header">
        <h3>🎯 Movies Similar to "{st.session_state.last_search}"</h3>
        <p>Found {len(results)} recommendations for you</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Display results in a grid (3 columns)
    for i in range(0, len(results), 3):
        cols = st.columns(3)
        
        for j, col in enumerate(cols):
            if i + j < len(results):
                movie = results[i + j]
                with col:
                    render_movie_card(movie)

def render_movie_card(movie):
    """Render individual movie card with poster, info, and actions."""
    # Platform availability
    platforms = []
    if movie.get('is_on_netflix'): platforms.append('Netflix')
    if movie.get('is_on_prime'): platforms.append('Prime')
    if movie.get('is_on_hulu'): platforms.append('Hulu')
    if movie.get('is_on_hotstar'): platforms.append('Hotstar')
    
    platform_badges = ''.join([
        f'<span class="platform-badge platform-{p.lower()}">{p}</span>'
        for p in platforms
    ])
    
    # Movie card HTML
    card_html = f"""
    <div class="movie-card">
        <div class="movie-poster">
            <img src="{movie.get('poster_url', '/placeholder-poster.jpg')}" 
                 alt="{movie['title']}" 
                 onerror="this.src='/placeholder-poster.jpg'">
        </div>
        <div class="movie-info">
            <h4 class="movie-title">{movie['title']}</h4>
            <div class="movie-rating">
                <span class="rating-star">⭐</span>
                <span class="rating-value">{movie.get('vote_average', 0):.1f}</span>
            </div>
            <div class="movie-mood">
                <span class="mood-label">{movie.get('mood_label', 'Unknown')}</span>
            </div>
            <div class="movie-platforms">
                {platform_badges}
            </div>
            {f'<div class="movie-tooltip">{movie["recommendation_tooltip"]}</div>' 
             if movie.get('recommendation_tooltip') else ''}
        </div>
    </div>
    """
    
    st.markdown(card_html, unsafe_allow_html=True)
    
    # Add to watchlist button
    if st.button(
        f"➕ Add to Watchlist",
        key=f"add_watchlist_{movie['title'].replace(' ', '_')}",
        help=f"Add {movie['title']} to your watchlist"
    ):
        add_to_watchlist_action(movie)

def add_to_watchlist_action(movie):
    """Handle adding movie to watchlist."""
    from api_client import add_to_watchlist
    
    try:
        success = add_to_watchlist(movie['title'])
        if success:
            st.success(f"✅ Added '{movie['title']}' to your watchlist!")
            # Update session state
            if 'watchlist' not in st.session_state:
                st.session_state.watchlist = []
            st.session_state.watchlist.append(movie)
        else:
            st.error("❌ Failed to add movie to watchlist")
    except Exception as e:
        if "already in watchlist" in str(e).lower():
            st.warning(f"⚠️ '{movie['title']}' is already in your watchlist!")
        else:
            st.error(f"❌ Error adding to watchlist: {str(e)}")

def handle_movie_search(search_query):
    """Handle movie search logic and update session state."""
    if not search_query:
        return
    
    # Show loading state
    with st.spinner(f"🔍 Searching for movies similar to '{search_query}'..."):
        try:
            # Call API
            results = get_movie_recommendations(search_query, top_n=10)
            
            if results:
                # Update session state
                st.session_state.search_results = results
                st.session_state.search_performed = True
                st.session_state.last_search = search_query
                
                # Update recent searches
                if search_query not in st.session_state.recent_searches:
                    st.session_state.recent_searches.insert(0, search_query)
                    # Keep only last 5 searches
                    st.session_state.recent_searches = st.session_state.recent_searches[:5]
                
                st.success(f"🎯 Found {len(results)} recommendations for '{search_query}'!")
                st.rerun()
            else:
                st.session_state.search_results = []
                st.session_state.search_performed = True
                st.session_state.last_search = search_query
                st.rerun()
                
        except Exception as e:
            st.error(f"🔥 Search failed: {str(e)}")
            st.session_state.search_results = []
            st.session_state.search_performed = True

# Custom CSS for search interface
def load_search_styles():
    """Load custom CSS for search interface."""
    st.markdown("""
    <style>
    .search-container {
        padding: 20px;
        
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 20px;
    }
    
    .search-bar-container {
        margin-bottom: 30px;
        background: rgb(89, 243,43);
        color : red;
        
    }

    .search-bar-container {
        margin-bottom: 30px;
        background: rgb(89, 243, 43) !important;
        color: red !important;
    }

    .search-bar-container .stTextInput > div > div > input {
        background-color: rgb(89, 243, 43) !important;
        color: red !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }

    .search-bar-container .stTextInput > div > div > input::placeholder {
        color: rgba(255, 0, 0, 0.7) !important;
    }

    
    .recent-searches {
        margin-bottom: 30px;
        padding: 15px;
        background: rgba(255, 255, 255, 0.03);
        border-radius: 15px;
    }
    
    .recent-searches h4 {
        margin-bottom: 10px;
        color: #ff6b6b;
    }
    
    .results-header {
        text-align: center;
        margin-bottom: 30px;
    }
    
    .results-header h3 {
        color: #4ecdc4;
        margin-bottom: 10px;
    }
    
    .movie-card {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
        backdrop-filter: blur(5px);
    }
    
    .movie-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(78, 205, 196, 0.3);
    }
    
    .movie-poster img {
        width: 100%;
        height: 200px;
        object-fit: cover;
        border-radius: 10px;
        margin-bottom: 10px;
    }
    
    .movie-title {
        font-size: 1.1em;
        font-weight: bold;
        margin-bottom: 8px;
        color: #ffffff;
    }
    
    .movie-rating {
        display: flex;
        align-items: center;
        gap: 5px;
        margin-bottom: 8px;
    }
    
    .rating-star {
        color: #ffd700;
    }
    
    .rating-value {
        color: #4ecdc4;
        font-weight: bold;
    }
    
    .mood-label {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 4px 8px;
        border-radius: 15px;
        font-size: 0.8em;
        display: inline-block;
        margin-bottom: 8px;
    }
    
    .movie-platforms {
        display: flex;
        gap: 5px;
        flex-wrap: wrap;
        margin-bottom: 8px;
    }
    
    .platform-badge {
        padding: 2px 6px;
        border-radius: 10px;
        font-size: 0.7em;
        font-weight: bold;
    }
    
    .platform-netflix { background: #e50914; color: white; }
    .platform-prime { background: #00a8e1; color: white; }
    .platform-hulu { background: #1ce783; color: white; }
    .platform-hotstar { background: #0f79af; color: white; }
    
    .movie-tooltip {
        font-size: 0.9em;
        color: #a0a0a0;
        font-style: italic;
        margin-top: 5px;
    }
    
    .welcome-search {
        text-align: center;
        padding: 40px 20px;
        background: rgba(255, 255, 255, 0.03);
        border-radius: 20px;
        margin: 20px 0;
    }
    
    .welcome-search h2 {
        color: #4ecdc4;
        margin-bottom: 15px;
    }
    
    .search-tips {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        padding: 20px;
        margin-top: 20px;
        text-align: left;
    }
    
    .search-tips h4 {
        color: #ff6b6b;
        margin-bottom: 10px;
    }
    
    .search-tips ul {
        list-style: none;
        padding-left: 0;
    }
    
    .search-tips li {
        padding: 5px 0;
        color: #e0e0e0;
    }
    
    .search-tips li:before {
        content: "🎬 ";
        margin-right: 5px;
    }
    
    .no-results {
        text-align: center;
        padding: 40px;
        font-size: 1.2em;
        color: #ff6b6b;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize search styles when module is imported
load_search_styles()