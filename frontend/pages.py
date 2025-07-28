
#pages.py

import streamlit as st
from api_client import APIClient
from components import render_movie_card
from datetime import datetime

# backend URL
BACKEND_URL = "http://localhost:8080"  # adjust if needed

# initialize API client
api_client = APIClient(base_url=BACKEND_URL)

# --- 🔎 Search Tab ---
def render_search_tab():
    """
    Enhanced Search Tab with professional styling
    """
    st.markdown("""
    <div style="text-align: left; margin-bottom: 2rem;">
        <h2 style="color: white; font-weight: 600; margin-bottom: 0.5rem;">🔍 Discover Your Next Favorite Movie</h2>
        <p style="color: white; font-size: 1.1rem;">Search for any movie and get personalized recommendations</p>
    </div>
    """, unsafe_allow_html=True)

    # Custom CSS to force input text to black
    st.markdown("""
        <style>
        /* Force all input text to be black */
        input {
            color: black !important;
        }

        input::placeholder {
            color: black !important;  /* optional: controls placeholder color */
        }
        </style>
    """, unsafe_allow_html=True)
    # Enhanced input with placeholder animation
    search_query = st.text_input(
        "",
        placeholder=" Enter a movie title (e.g., Inception, The Matrix, Interstellar)...",
        key="search_input",
    )

    # Show recent searches with enhanced styling
    if st.session_state.search_history:
        st.markdown("""
        <div style="margin: 1.5rem 0;">
            <h4 style="color: white; margin-bottom: 1rem;">📚 Recently Searched</h4>
        </div>
        """, unsafe_allow_html=True)
        
        # Create responsive columns for search pills
        recent_searches = st.session_state.search_history[-5:]
        cols = st.columns(min(len(recent_searches), 5))
        
        for i, item in enumerate(recent_searches):
            with cols[i]:
                st.markdown(
                    f'<div class="search-pill" style="text-align: center; margin: 0.25rem 0;">{item}</div>',
                    unsafe_allow_html=True,
                )

    # Enhanced search button
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    if st.button("🎬 Get Recommendations", use_container_width=True, key="search_btn"):
        if search_query.strip():
            with st.spinner("🔍 Searching for amazing movies..."):
                # Add loading animation
                st.markdown("""
                <div style="text-align: left;color: white; margin: 1rem 0;">
                    <div class="loading-text">Finding the perfect matches for you...</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Save search to history
                if search_query not in st.session_state.search_history:
                    st.session_state.search_history.append(search_query)

                # Fetch the queried movie
                queried_movie = api_client.get_movie_details(search_query)
                if queried_movie:
                    st.session_state.queried_movie = queried_movie
                else:
                    st.warning("🤔 Could not find the exact movie you searched for.")
                    st.session_state.queried_movie = None

                # Fetch recommendations
                recommendations = api_client.get_movie_recommendations(search_query)

                if recommendations:
                    # Remove the queried movie from recommendations
                    filtered_recommendations = [
                        movie for movie in recommendations
                        if movie.get("title", "").strip().lower() != search_query.strip().lower()
                    ]
                    st.session_state.recommendations = filtered_recommendations

                    if not filtered_recommendations:
                        st.warning("🎭 No additional recommendations found. Try another title.")
                else:
                    st.warning("🎬 No recommendations found. Try another title.")
                    st.session_state.recommendations = []
        else:
            st.error("⚠️ Please enter a valid movie title.")

    # Display the queried movie with enhanced styling
    if "queried_movie" in st.session_state and st.session_state.queried_movie:
        st.markdown("""
        <div style="margin: 1.5rem 0 0.75rem 0;">
            <h3 style="text-align: left; color: white; font-weight: 600; margin-bottom: 0.25rem;">
                🎥 You searched for:
            </h3>
        </div>
        """, unsafe_allow_html=True)
        
        cols = st.columns([1, 1, 1])
        with cols[1]:
            render_movie_card(st.session_state.queried_movie, index=1)

    # Display recommendations with enhanced styling
    if "recommendations" in st.session_state and st.session_state.recommendations:
        st.markdown("""
        <div style="margin: 3rem 0 2rem 0;">
            <hr style="border: none; height: 2px; background: linear-gradient(135deg, #667eea, #764ba2); margin: 2rem 0;">
            <h3 style="text-align: center; color: white; font-weight: 600; margin-bottom: 1rem;">
                ✨ Similar Movies & Shows You'll Love
            </h3>
            <p style="text-align: center; color: white; margin-bottom: 2rem;">
                Handpicked recommendations based on your search
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Create responsive grid
        cols = st.columns(3)
        for i, movie in enumerate(st.session_state.recommendations):
            with cols[i % 3]:
                render_movie_card(movie, index=i)

# --- 🌈 Mood Tab ---
def render_mood_tab():
    """
    Enhanced Mood Tab with professional styling
    """
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h2 style="color: white; font-weight: 600; margin-bottom: 0.5rem;">🌈 Find Movies by Your Mood</h2>
        <p style="color: white; font-size: 1.1rem;">Tell us how you're feeling and we'll find the perfect match</p>
    </div>
    """, unsafe_allow_html=True)

    # Mood options with enhanced styling
    mood_options = [
        "Action", "Crime", "Family", "Fantasy", "Dark", "Intense",
        "Drama", "Romance", "Historical Epics", "Documentary", "Indie"
    ]

    genre_options = [
        "Action", "Adventure", "Animation", "Comedy", "Crime", "Documentary", "Drama", 
        "Family", "Fantasy", "Foreign", "History", "Horror", "Music", "Mystery", 
        "Romance", "Science Fiction", "TV Movie", "Thriller", "War", "Western"
    ]

    language_options = [
        "Any", "en", "ja", "fr", "zh", "cn", "es", "de", "hi", "ru", "ko", "te", "it", "nl",
        "ta", "sv", "th", "da", "hu", "cs", "pt", "is", "tr", "nb", "no", "af", "pl",
        "he", "ar", "vi", "ky", "id", "ro", "fa", "sl", "ps", "el", "xx"
    ]

    # Main mood selection
    st.markdown("""
    <div style="margin: 2rem 0 1rem 0;">
        <h4 style="color: white; margin-bottom: 1rem;">🎭 What's your mood today?</h4>
    </div>
    """, unsafe_allow_html=True)
    
    # Inject custom CSS to override default gray text
    st.markdown("""
        <style>
        /* Target the actual select element inside the selectbox */
        div[data-baseweb="select"] > div {
            color: black !important;
        }
        </style>
    """, unsafe_allow_html=True)
    
    mood_label = st.selectbox(
        "",
        options=mood_options,
        key="mood_selector",
        label_visibility="collapsed"
    )

    # Filters section with enhanced styling
    st.markdown("""
    <div style="margin: 2rem 0 1rem 0;">
        <h4 style="color: white; margin-bottom: 1rem;">⚙️ Optional Filters</h4>
        <p style="color: white; font-size: 0.9rem; margin-bottom: 1rem;">
            Fine-tune your recommendations
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Create two columns for filters
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**🎬 Content Preferences**")
        genres = st.multiselect(
            "Genres:",
            genre_options,
            key="genre_filter"
        )
        
        language = st.selectbox(
            "Language:",
            language_options,
            key="language_filter"
        )
        
        min_rating = st.slider(
            "Minimum IMDb Rating:",
            0.0, 10.0, 6.5, 0.1,
            key="rating_filter"
        )

    with col2:
        st.markdown("**⏱️ Technical Preferences**")
        runtime_range = st.slider(
            "Runtime (minutes):",
            60, 240, (90, 150),
            key="runtime_filter"
        )
        
        platforms = st.multiselect(
            "Streaming Platforms:",
            ["Netflix", "Prime Video", "Hulu", "Hotstar"],
            key="platform_filter"
        )
        
        positive_only = st.checkbox(
            "Only positive reviews",
            value=False,
            key="sentiment_filter"
        )

    # Number of recommendations
    st.markdown("""
    <div style="margin: 2rem 0 1rem 0;">
        <h4 style="color: #374151; margin-bottom: 1rem;">📊 Results</h4>
    </div>
    """, unsafe_allow_html=True)
    
    top_n = st.slider(
        "Number of Recommendations:",
        5, 20, 10,
        key="count_filter"
    )

    # Enhanced submit button
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    if st.button("🎯 Get Mood Recommendations", use_container_width=True, key="mood_btn"):
        with st.spinner("🌈 Finding movies that match your mood..."):
            st.markdown("""
            <div style="text-align: center; margin: 1rem 0;">
                <div class="loading-text">Analyzing your preferences...</div>
            </div>
            """, unsafe_allow_html=True)
            
            recommendations = api_client.get_mood_recommendations(
                mood_label=mood_label,
                genres=genres if genres else None,
                language=None if language == "Any" else language,
                min_rating=min_rating,
                min_runtime=runtime_range[0],
                max_runtime=runtime_range[1],
                platforms=platforms if platforms else None,
                positive_sentiment_only=positive_only,
                top_n=top_n
            )

            if recommendations:
                st.success(f"🎉 Found {len(recommendations)} perfect matches!")
                st.session_state.mood_recommendations = recommendations
            else:
                st.warning("🤔 No movies found for this mood & filters. Try adjusting your preferences.")
                st.session_state.mood_recommendations = []

    # Display mood recommendations
    if "mood_recommendations" in st.session_state and st.session_state.mood_recommendations:
        st.markdown("""
        <div style="margin: 3rem 0 2rem 0;">
            <hr style="border: none; height: 2px; background: linear-gradient(135deg, #667eea, #764ba2); margin: 2rem 0;">
            <h3 style="text-align: center; color: white; font-weight: 600; margin-bottom: 1rem;">
                🎭 Movies That Match Your Mood
            </h3>
        </div>
        """, unsafe_allow_html=True)
        
        cols = st.columns(3)
        for i, movie in enumerate(st.session_state.mood_recommendations):
            with cols[i % 3]:
                render_movie_card(movie, index=i)

# --- 🎥 Watchlist Tab ---
def render_watchlist_tab():
    """
    Enhanced Watchlist Tab with professional styling
    """
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h2 style="color: white; font-weight: 600; margin-bottom: 0.5rem;">🎥 Your Personal Watchlist</h2>
        <p style="color: white; font-size: 1.1rem;">Movies you've saved for later</p>
    </div>
    """, unsafe_allow_html=True)

    watchlist = api_client.get_watchlist()

    if not watchlist:
        st.markdown("""
        <div style="text-align: center; padding: 3rem; background: rgba(59, 130, 246, 0.1); border-radius: 20px; margin: 2rem 0;">
            <h3 style="color: white; margin-bottom: 1rem;">📝 Your watchlist is empty</h3>
            <p style="color: white; font-size: 1.1rem; margin-bottom: 1.5rem;">
                Start adding movies from the Search or Mood tabs to build your personal collection!
            </p>
            <div style="font-size: 3rem; margin: 1rem 0;">🍿</div>
        </div>
        """, unsafe_allow_html=True)
        return

    # Watchlist header with controls
    col1, col2 = st.columns([2, 3])

    with col1:
        if st.button("🗑️ Clear Watchlist", use_container_width=True, key="clear_watchlist"):
            if api_client.clear_watchlist():
                st.success("✅ Watchlist cleared successfully!")
                st.rerun()
            else:
                st.error("❌ Failed to clear watchlist.")

    with col2:
        st.markdown(f"""
        <div style="padding: 1rem; background: transparent; border-radius: 12px; text-align: center;">
            <h4 style="color: white; margin: 0;">
                📚 <strong>{len(watchlist)}</strong> movies in your watchlist
            </h4>
        </div>
        """, unsafe_allow_html=True)

    # Display watchlist with enhanced styling
    st.markdown("""
    <div style="margin: 2rem 0;">
        <hr style="border: none; height: 2px; background: linear-gradient(135deg, #667eea, #764ba2); margin: 2rem 0;">
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(3)
    for i, movie in enumerate(watchlist):
        with cols[i % 3]:
            render_movie_card(movie, i, show_add_button=False)
            
            # Enhanced remove button
            if st.button(
                f"❌ Remove from Watchlist",
                key=f"remove_{movie['title']}_{i}",
                use_container_width=True
            ):
                if api_client.remove_from_watchlist(movie['title']):
                    st.success(f"✅ Removed '{movie['title']}' from watchlist!")
                    st.rerun()
                else:
                    st.error(f"❌ Failed to remove '{movie['title']}'")

    # Add some spacing at the bottom
    st.markdown("<div style='margin: 3rem 0;'></div>", unsafe_allow_html=True)