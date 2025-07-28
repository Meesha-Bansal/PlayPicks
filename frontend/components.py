import streamlit as st
from api_client import APIClient

api_client = APIClient(base_url="http://localhost:8080")  # adjust if needed

# Enhanced CSS styling matching pages.py theme
def inject_custom_css():
    """Inject custom CSS for professional styling and animations"""
    st.markdown("""
    <style>
    /* Movie card styling */
    .movie-card {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 20px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }

    .movie-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
        border-color: #667eea;
    }

    .movie-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(135deg, #667eea, #764ba2);
        transition: height 0.3s ease;
    }

    .movie-card:hover::before {
        height: 6px;
    }

    /* Movie poster styling */
    .movie-poster {
        border-radius: 15px;
        overflow: hidden;
        margin-bottom: 1rem;
        transition: transform 0.3s ease;
        box-shadow: 0 8px 15px -3px rgba(0, 0, 0, 0.1);
    }

    .movie-poster:hover {
        transform: scale(1.02);
    }

    .movie-poster img {
        width: 100%;
        height: 50%;
        display: grid;
    }

    /* Movie title styling */
    .movie-title {
        color: #1f2937;
        font-size: 1.25rem;
        font-weight: 600;
        margin-bottom: 0.75rem;
        line-height: 1.4;
        text-align: center;
    }

    /* Rating styling */
    .rating-container {
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 0.75rem;
        padding: 0.5rem;
        background: rgba(59, 130, 246, 0.1);
        border-radius: 12px;
        border: 1px solid rgba(59, 130, 246, 0.2);
    }

    .rating-text {
        color: #374151;
        font-weight: 500;
        margin-right: 0.5rem;
    }

    .rating-stars {
        font-size: 1.1rem;
        animation: sparkle 2s infinite;
    }

    @keyframes sparkle {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }

    /* Platforms styling */
    .platforms-container {
        margin-bottom: 1rem;
        text-align: center;
    }

    .platform-badge {
        display: inline-block;
        background: linear-gradient(135deg, #10b981, #059669);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 500;
        margin: 0.25rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }

    .platform-badge:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
    }

    /* Button styling */
    .custom-button {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 15px;
        font-weight: 600;
        font-size: 0.9rem;
        cursor: pointer;
        transition: all 0.3s ease;
        width: 100%;
        margin: 0.5rem 0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }

    .custom-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 15px -3px rgba(0, 0, 0, 0.2);
        background: linear-gradient(135deg, #5a67d8, #6b46c1);
    }

    .details-button {
        background: linear-gradient(135deg, #f59e0b, #d97706);
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 15px;
        font-weight: 600;
        font-size: 0.9rem;
        cursor: pointer;
        transition: all 0.3s ease;
        width: 100%;
        margin: 0.5rem 0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }

    .details-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 15px -3px rgba(0, 0, 0, 0.2);
        background: linear-gradient(135deg, #f59e0b, #b45309);
    }

    /* Popup overlay */
    .popup-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.8);
        backdrop-filter: blur(5px);
        z-index: 10000;
        display: flex;
        align-items: center;
        justify-content: center;
        animation: fadeIn 0.3s ease;
    }

    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }

    /* Popup content */
    .popup-content {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        border-radius: 25px;
        padding: 2rem;
        width: 90%;
        max-width: 800px;
        max-height: 90vh;
        overflow-y: auto;
        position: relative;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
        border: 1px solid #e2e8f0;
        animation: slideIn 0.3s ease;
    }

    @keyframes slideIn {
        from { 
            transform: translateY(-50px);
            opacity: 0;
        }
        to { 
            transform: translateY(0);
            opacity: 1;
        }
    }

    /* Close button */
    .close-button {
        position: absolute;
        top: 1rem;
        right: 1rem;
        background: linear-gradient(135deg, #ef4444, #dc2626);
        color: white;
        border: none;
        width: 40px;
        height: 40px;
        border-radius: 50%;
        font-size: 1.2rem;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }

    .close-button:hover {
        transform: rotate(90deg) scale(1.1);
        box-shadow: 0 8px 15px -3px rgba(0, 0, 0, 0.2);
        background: linear-gradient(135deg, #dc2626, #b91c1c);
    }

    /* Popup header */
    .popup-header {
        text-align: center;
        margin-bottom: 2rem;
        padding-bottom: 1rem;
        border-bottom: 2px solid #e2e8f0;
    }

    .popup-title {
        color: #1f2937;
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .popup-subtitle {
        color: #6b7280;
        font-size: 1.1rem;
        font-weight: 500;
    }

    /* Details grid */
    .details-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1.5rem;
        margin-bottom: 2rem;
    }

    .detail-item {
        background: rgba(59, 130, 246, 0.05);
        padding: 1rem;
        border-radius: 15px;
        border: 1px solid rgba(59, 130, 246, 0.1);
        transition: all 0.3s ease;
    }

    .detail-item:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        border-color: rgba(59, 130, 246, 0.3);
    }

    .detail-label {
        color: #374151;
        font-weight: 600;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .detail-value {
        color: #1f2937;
        font-size: 1rem;
        font-weight: 500;
    }

    /* Tags styling */
    .tags-container {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin: 1rem 0;
        justify-content: center;
    }

    .tag-item {
        background: linear-gradient(135deg, #8b5cf6, #7c3aed);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 500;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }

    .tag-item:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
    }

    /* Reviews styling */
    .reviews-section {
        margin-top: 2rem;
        padding: 1.5rem;
        background: rgba(16, 185, 129, 0.05);
        border-radius: 15px;
        border: 1px solid rgba(16, 185, 129, 0.1);
    }

    .review-item {
        background: white;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 12px;
        border-left: 4px solid #10b981;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        transition: all 0.3s ease;
    }

    .review-item:hover {
        transform: translateX(5px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }

    /* Loading animation */
    .loading-text {
        color: #6b7280;
        font-style: italic;
        animation: pulse 2s infinite;
    }

    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }

    /* Responsive design */
    @media (max-width: 768px) {
        .popup-content {
            width: 95%;
            padding: 1.5rem;
            margin: 1rem;
        }
        
        .details-grid {
            grid-template-columns: 1fr;
        }
        
        .popup-title {
            font-size: 1.5rem;
        }
    }

    /* Scrollbar styling */
    .popup-content::-webkit-scrollbar {
        width: 8px;
    }

    .popup-content::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }

    .popup-content::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea, #764ba2);
        border-radius: 10px;
    }

    .popup-content::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #5a67d8, #6b46c1);
    }
    </style>
    """, unsafe_allow_html=True)

def render_movie_card(movie: dict, index: int, show_add_button: bool = True, detailed: bool = False):
    """
    Renders a movie card with professional styling and popup details:
    - Summary: poster, title, IMDb rating, platforms
    - Detailed: popup window with full details
    """
    # Inject custom CSS
    inject_custom_css()
    
    # Initialize session state for popup
    if f"show_popup_{index}" not in st.session_state:
        st.session_state[f"show_popup_{index}"] = False
    
    with st.container():
        # Movie card container
        # st.markdown('<div class="movie-card">', unsafe_allow_html=True)
        
        # Movie poster with enhanced styling
        poster_url = movie.get("poster_url") or "https://via.placeholder.com/300x450?text=No+Image"
        st.markdown('<div class="movie-poster">', unsafe_allow_html=True)
        st.image(poster_url, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Movie title with enhanced styling
        title = movie.get("title") or "Unknown Title"
        st.markdown(f'<h3 class="movie-title">{title}</h3>', unsafe_allow_html=True)

        # # IMDb rating with stars and enhanced styling
        # imdb_rating = movie.get("Rating")
        # if imdb_rating not in [None, '', 'N/A']:
        #     try:
        #         rating_float = float(imdb_rating)
        #         stars = "⭐" * int(round(rating_float / 2))
        #         st.markdown(f'''
        #             <span class="rating-text">IMDb: {imdb_rating}/10</span>
        #             <span class="rating-stars">{stars}</span>
        #         ''', unsafe_allow_html=True)
        #     except (ValueError, TypeError):
        #         pass

        # Streaming platforms with enhanced styling - single line
        platforms = []
        if movie.get("is_on_netflix"):  platforms.append("🎥 Netflix")
        if movie.get("is_on_prime"):    platforms.append("🎥 Prime Video")
        if movie.get("is_on_hulu"):     platforms.append("🎥 Hulu")
        if movie.get("is_on_hotstar"):  platforms.append("🎥 Hotstar")
        
        # Always show platforms container to maintain consistent spacing
        st.markdown('<div class="platforms-container">', unsafe_allow_html=True)
        if platforms:
            platform_string = " | ".join([f'<span class="platform-badge">{platform}</span>' for platform in platforms])
            st.markdown(f'<div style="text-align: center;">{platform_string}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="height: 2rem;"></div>', unsafe_allow_html=True)  # Empty space
        st.markdown('</div>', unsafe_allow_html=True)

        # Add to watchlist button with enhanced styling
        if show_add_button:
            if st.button("➕ Add to Watchlist", use_container_width=True, key=f"add_{title}_{index}"):
                resp = api_client.add_to_watchlist(title)
                if resp:
                    st.success(f"✅ Added '{title}' to watchlist!")
                else:
                    st.error("❌ Failed to add to watchlist.")

        # Show details button with enhanced styling
        if st.button("📖 Show Details", use_container_width=True, key=f"details_{title}_{index}"):
            # Store movie data in session state for the details page
            st.session_state['selected_movie'] = movie
            st.session_state['selected_movie_title'] = title
            st.session_state['movie_detailed'] = detailed
            st.session_state['current_page'] = 'movie_details'
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)




def render_movie_details_page():
    """
    Professional movie card details page with clean design and white text
    """
    # Check if we have a selected movie
    if 'selected_movie' not in st.session_state:
        st.error("No movie selected. Please go back and select a movie.")
        if st.button("← Back to Recommendations"):
            st.session_state['current_page'] = 'main'
            st.rerun()
        return
    
    movie = st.session_state['selected_movie']
    title = st.session_state['selected_movie_title']
    detailed = st.session_state.get('movie_detailed', False)
    
    # Inject professional movie card CSS
    inject_custom_css()
    st.markdown("""
    <style>
    /* Professional Movie Card Styling */
    .movie-card-container {
        max-width: 1200px;
        margin: 0 auto;
        padding: 2rem;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        background: transparent;
        color: #ffffff;
    }
    
    .movie-card {
        background: linear-gradient(145deg, #1a1a1a 0%, #2d2d2d 100%);
        border-radius: 18px;
        padding: 2.5rem;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.8);
        border: 1px solid rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(10px);
    }
    
    .card-header {
        text-align: center;
        margin-bottom: 3rem;
        padding-bottom: 2rem;
        border-bottom: 2px solid rgba(255, 255, 255, 0.1);
    }
    
    .movie-title {
        font-size: 3.5rem;
        font-weight: 800;
        color: #ffffff;
        margin: 0 0 1rem 0;
        line-height: 1.1;
        letter-spacing: -0.02em;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
    }
    
    .movie-subtitle {
        font-size: 1.2rem;
        color: #b0b0b0;
        font-weight: 400;
        margin: 0;
    }
    
    .movie-poster {
        width: 100%;
        max-width: 280px;
        height: auto;
        border-radius: 12px;
        box-shadow: 0 15px 30px rgba(0, 0, 0, 0.7);
        transition: transform 0.3s ease;
        border: 2px solid rgba(255, 255, 255, 0.15);
        object-fit: cover;
        margin: 0 auto;
        display: block;
    }
    
    .movie-poster:hover {
        transform: translateY(-5px) scale(1.02);
    }
    
    .info-section {
        color: #ffffff;
        width: 100%;
    }
    
    .info-row {
        display: flex;
        align-items: center;
        margin-bottom: 0.8rem;
        padding: 0.6rem 0;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    }
    
    .info-row:last-child {
        border-bottom: none;
    }
    
    .info-icon {
        font-size: 1.5rem;
        margin-right: 1rem;
        width: 30px;
        text-align: center;
    }
    
    .info-label {
        font-weight: 600;
        color: #cccccc;
        min-width: 120px;
        font-size: 0.95rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .info-value {
        font-size: 1.1rem;
        color: #ffffff;
        font-weight: 500;
        flex: 1;
    }
    
    .rating-stars {
        color: #fbbf24;
        margin-left: 0.5rem;
    }
    
    .platforms-section {
        margin: 2rem 0;
    }
    
    .section-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
    }
    
    .section-icon {
        margin-right: 0.75rem;
        font-size: 1.5rem;
    }
    
    .platforms-list {
        display: flex;
        flex-wrap: wrap;
        gap: 1rem;
        margin-bottom: 2rem;
    }
    
    .platform-item {
        background: linear-gradient(135deg, #4f46e5 0%, #3730a3 100%);
        color: #ffffff;
        padding: 0.6rem 1.2rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.9rem;
        box-shadow: 0 3px 12px rgba(79, 70, 229, 0.4);
        transition: all 0.3s ease;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .platform-item:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 18px rgba(79, 70, 229, 0.5);
        border-color: rgba(255, 255, 255, 0.2);
    }
    
    .description-section {
        margin: 2rem 0;
    }
    
    .description-text {
        font-size: 1.1rem;
        line-height: 1.7;
        color: #e5e5e5;
        text-align: justify;
        font-weight: 400;
        margin: 1rem 0;
    }
    
    .tags-section {
        margin: 2rem 0;
    }
    
    .tags-list {
        display: flex;
        flex-wrap: wrap;
        gap: 1rem;
    }
    
    .tag-item {
        background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
        color: #000000;
        padding: 0.6rem 1.2rem;
        border-radius: 18px;
        font-weight: 700;
        font-size: 0.85rem;
        box-shadow: 0 3px 12px rgba(245, 158, 11, 0.4);
        transition: all 0.3s ease;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .tag-item:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 18px rgba(245, 158, 11, 0.5);
    }
    
    .cast-genre-row {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 2rem;
        margin: 2rem 0;
    }
    
    .cast-genre-item {
        padding: 1.2rem;
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.08) 0%, rgba(255, 255, 255, 0.04) 100%);
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.12);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    .item-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
    }
    
    .item-content {
        font-size: 1rem;
        color: #e5e5e5;
        line-height: 1.6;
    }
    
    .insight-section {
        background: linear-gradient(135deg, rgba(79, 70, 229, 0.15) 0%, rgba(99, 102, 241, 0.1) 100%);
        border: 1px solid rgba(79, 70, 229, 0.3);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1.5rem 0;
        color: #ffffff;
        box-shadow: 0 4px 15px rgba(79, 70, 229, 0.1);
    }
    
    .insight-text {
        font-size: 1.1rem;
        line-height: 1.7;
        font-style: italic;
    }
    
    .reviews-section {
        margin: 2rem 0;
    }
    
    .review-item {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.08) 0%, rgba(255, 255, 255, 0.04) 100%);
        border-left: 3px solid #4f46e5;
        padding: 1.2rem;
        margin: 0.8rem 0;
        border-radius: 8px;
        color: #e5e5e5;
        font-style: italic;
        font-size: 0.95rem;
        line-height: 1.6;
        position: relative;
        box-shadow: 0 3px 12px rgba(0, 0, 0, 0.3);
    }
    
    .review-item::before {
        content: '"';
        position: absolute;
        top: 0.3rem;
        left: 0.8rem;
        font-size: 2rem;
        color: #4f46e5;
        opacity: 0.4;
        font-family: Georgia, serif;
    }
    
    .action-buttons {
        text-align: center;
        margin-top: 3rem;
        padding-top: 2rem;
        border-top: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .back-button {
        margin-bottom: 2rem;
    }
    
    /* Responsive Design */
    @media (max-width: 1024px) {
        .movie-title {
            font-size: 2.5rem;
        }
        
        .cast-genre-row {
            grid-template-columns: 1fr;
        }
    }
    
    @media (max-width: 640px) {
        .movie-card-container {
            padding: 1rem;
        }
        
        .movie-card {
            padding: 2rem;
        }
        
        .movie-title {
            font-size: 2rem;
        }
        
        .platforms-list {
            flex-direction: column;
        }
        
        .tags-list {
            flex-direction: column;
        }
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Fetch details if needed
    if not detailed:
        with st.spinner("🎬 Loading movie details..."):
            full_movie = api_client.get_movie_details(title) or movie
    else:
        full_movie = movie
    
    if not full_movie:
        st.error("Could not fetch movie details.")
        if st.button("← Back to Recommendations"):
            st.session_state['current_page'] = 'main'
            st.rerun()
        return
    
    # Main container
    st.markdown('<div class="movie-card-container">', unsafe_allow_html=True)
    
    # Back button
    st.markdown('<div class="back-button">', unsafe_allow_html=True)
    if st.button("← Back to Recommendations", key="back_btn_card"):
        st.session_state['current_page'] = 'main'
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Header
    st.markdown(f'''
    <div class="card-header">
        <h1 class="movie-title">{title}</h1>
        <p class="movie-subtitle">Movie Details</p>
    </div>
    ''', unsafe_allow_html=True)
    
    # Use Streamlit columns for side-by-side layout
    col1, col2 = st.columns([1, 2])
    
    # Poster Column
    with col1:
        poster_url = full_movie.get("poster_url") or "https://via.placeholder.com/350x500?text=No+Poster"
        st.markdown(f'''
        <img src="{poster_url}" alt="{title} Poster" class="movie-poster">
        ''', unsafe_allow_html=True)
    
    # Details Column
    with col2:
        st.markdown('<div class="info-section">', unsafe_allow_html=True)
        
        # Rating
        if full_movie.get('Rating'):
            try:
                rating = float(full_movie['Rating'])
                stars = "⭐" * min(int(round(rating / 2)), 5)
                st.markdown(f'''
                <div class="info-row">
                    <span class="info-icon">⭐</span>
                    <span class="info-label">Rating</span>
                    <span class="info-value">{full_movie['Rating']}/10 <span class="rating-stars">{stars}</span></span>
                </div>
                ''', unsafe_allow_html=True)
            except:
                st.markdown(f'''
                <div class="info-row">
                    <span class="info-icon">⭐</span>
                    <span class="info-label">Rating</span>
                    <span class="info-value">{full_movie['Rating']}</span>
                </div>
                ''', unsafe_allow_html=True)
        
        # Release Date
        if full_movie.get('release_date'):
            st.markdown(f'''
            <div class="info-row">
                <span class="info-icon">📅</span>
                <span class="info-label">Release</span>
                <span class="info-value">{full_movie['release_date']}</span>
            </div>
            ''', unsafe_allow_html=True)
        
        # Runtime
        if full_movie.get('runtime'):
            st.markdown(f'''
            <div class="info-row">
                <span class="info-icon">⏱️</span>
                <span class="info-label">Runtime</span>
                <span class="info-value">{full_movie['runtime']} minutes</span>
            </div>
            ''', unsafe_allow_html=True)
        
        # Director
        if full_movie.get('director'):
            st.markdown(f'''
            <div class="info-row">
                <span class="info-icon">🎬</span>
                <span class="info-label">Director</span>
                <span class="info-value">{full_movie['director']}</span>
            </div>
            ''', unsafe_allow_html=True)
        
        # Language
        if full_movie.get('original_language'):
            st.markdown(f'''
            <div class="info-row">
                <span class="info-icon">🌐</span>
                <span class="info-label">Language</span>
                <span class="info-value">{full_movie['original_language']}</span>
            </div>
            ''', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)  # Close info-section
    
    # Streaming Platforms
    platforms = []
    if full_movie.get("is_on_netflix"): platforms.append("🎥 Netflix")
    if full_movie.get("is_on_prime"): platforms.append("🎥 Prime Video")
    if full_movie.get("is_on_hulu"): platforms.append("🎥 Hulu")
    if full_movie.get("is_on_hotstar"): platforms.append("🎥 Disney+ Hotstar")
    
    if platforms:
        st.markdown(f'''
        <div class="platforms-section">
            <h3 class="section-title">
                <span class="section-icon">📺</span>
                Available On
            </h3>
            <div class="platforms-list">
                {"".join([f'<div class="platform-item">{platform}</div>' for platform in platforms])}
            </div>
        </div>
        ''', unsafe_allow_html=True)
    
    # Description
    if full_movie.get("Description"):
        st.markdown(f'''
        <div class="description-section">
            <h3 class="section-title">
                <span class="section-icon">📖</span>
                Plot Synopsis
            </h3>
            <p class="description-text">{full_movie["Description"]}</p>
        </div>
        ''', unsafe_allow_html=True)
    
    # Cast and Genres
    st.markdown('<div class="cast-genre-row">', unsafe_allow_html=True)
    
    # Cast
    if full_movie.get("top_cast"):
        cast = [c for c in full_movie["top_cast"] if c]
        if cast:
            st.markdown(f'''
            <div class="cast-genre-item">
                <h4 class="item-title">
                    <span class="section-icon">👥</span>
                    Star Cast
                </h4>
                <p class="item-content">{', '.join(cast[:6])}</p>
            </div>
            ''', unsafe_allow_html=True)
    
    # Genres
    if full_movie.get("genres"):
        genres = [g for g in full_movie["genres"] if g]
        if genres:
            st.markdown(f'''
            <div class="cast-genre-item">
                <h4 class="item-title">
                    <span class="section-icon">🎭</span>
                    Genres
                </h4>
                <p class="item-content">{', '.join(genres)}</p>
            </div>
            ''', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)  # Close cast-genre-row
    
    # Special Tags
    tags = []
    if full_movie.get("is_hidden_gem"): tags.append("💎 Hidden Gem")
    if full_movie.get("is_audience_favorite"): tags.append("❤️ Audience Favorite")
    if full_movie.get("is_highly_praised"): tags.append("🏆 Highly Praised")
    
    if tags:
        st.markdown(f'''
        <div class="tags-section">
            <h3 class="section-title">
                <span class="section-icon">🏷️</span>
                Special Recognition
            </h3>
            <div class="tags-list">
                {"".join([f'<div class="tag-item">{tag}</div>' for tag in tags])}
            </div>
        </div>
        ''', unsafe_allow_html=True)
    
    # Recommendation Insight
    if full_movie.get("recommendation_tooltip"):
        st.markdown(f'''
        <div class="insight-section">
            <h3 class="section-title">
                <span class="section-icon">💡</span>
                Why We Recommend This
            </h3>
            <p class="insight-text">{full_movie["recommendation_tooltip"]}</p>
        </div>
        ''', unsafe_allow_html=True)
    
    # Review Snippets
    snippets = full_movie.get("review_snippets")
    if snippets and isinstance(snippets, list):
        clean_snippets = [s for s in snippets if s and len(s.strip()) > 10]
        if clean_snippets:
            st.markdown('''
            <div class="reviews-section">
                <h3 class="section-title">
                    <span class="section-icon">📝</span>
                    Critical Reviews
                </h3>
            ''', unsafe_allow_html=True)
            
            for snippet in clean_snippets[:3]:  # Show max 3 reviews
                st.markdown(f'<div class="review-item">{snippet}</div>', unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    # Action Buttons
    st.markdown('<div class="action-buttons">', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("➕ Add to My Watchlist", use_container_width=True, key="add_watchlist_card"):
            if 'watchlist' not in st.session_state:
                st.session_state['watchlist'] = []
            if full_movie not in st.session_state['watchlist']:
                st.session_state['watchlist'].append(full_movie)
                st.success(f"✅ '{title}' added to your watchlist!")
            else:
                st.info("🎬 This movie is already in your watchlist!")
    
    st.markdown('</div>', unsafe_allow_html=True)  # Close action-buttons
    st.markdown('</div>', unsafe_allow_html=True)  # Close movie-card
    st.markdown('</div>', unsafe_allow_html=True)  # Close movie-card-container