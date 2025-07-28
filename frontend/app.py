# frontend/app.py

import streamlit as st
from datetime import datetime
from pages import render_search_tab, render_mood_tab, render_watchlist_tab
from components import render_movie_details_page

# Streamlit page config
st.set_page_config(
    page_title="🎬 PlayPicks",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Professional CSS with Animations ---
def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        background: linear-gradient(135deg, #fdfcfb, #e2d1c3);
        min-height: 100vh;
    }
    
    /* Main Container */
    .main > div {
        background: linear-gradient(135deg, #fdfcfb, #e2d1c3);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
        padding: 2rem;
        margin: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Header Styles */
    .header {
        text-align: center;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }
    
    .header::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
    }
    
    @keyframes shine {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    .header h1 {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #f5e6ca, #e4b7a0);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        animation: fadeInUp 0.8s ease-out;
    }
    
    .header p {
        font-size: 1.2rem;
        color: linear-gradient(135deg, #dfe9f3, #ffffff);
        font-weight: 400;
        animation: fadeInUp 0.8s ease-out 0.2s both;
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Tab Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #fda085, #f6d365);
        color: black;
        border: none;
        border-radius: 16px;
        padding: 1rem 2rem;
        font-weight: 800;
        font-size: 1.5rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
        transition: left 0.5s;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button:active {
        transform: translateY(0);
    }
    
    /* Input Fields */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.8);
        border: 2px solid rgba(102, 126, 234, 0.2);
        border-radius: 12px;
        padding: 1rem;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        outline: none;
    }
    
    /* Select Boxes */
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.8);
        border: 2px solid rgba(102, 126, 234, 0.2);
        border-radius: 12px;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:hover {
        border-color: #667eea;
    }
    
    /* Multiselect */
    .stMultiSelect > div > div {
        background: rgba(255, 255, 255, 0.8);
        border: 2px solid rgba(102, 126, 234, 0.2);
        border-radius: 12px;
        backdrop-filter: blur(10px);
    }
    
    /* Sliders */
    .stSlider > div > div > div > div {
        background: linear-gradient(135deg, #667eea, #764ba2);
    }
    
    /* Cards and Containers */
    .element-container {
        animation: slideInUp 0.6s ease-out;
    }
    
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(40px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Movie Cards */
    .movie-card {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 20px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .movie-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
    }
    
    /* Search Pills */
    .search-pill {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 25px;
        font-size: 0.9rem;
        font-weight: 500;
        display: inline-block;
        margin: 0.25rem;
        animation: bounceIn 0.6s ease-out;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    @keyframes bounceIn {
        0%, 20%, 40%, 60%, 80% {
            animation-timing-function: cubic-bezier(0.215, 0.610, 0.355, 1.000);
        }
        0% {
            opacity: 0;
            transform: scale3d(.3, .3, .3);
        }
        20% {
            transform: scale3d(1.1, 1.1, 1.1);
        }
        40% {
            transform: scale3d(.9, .9, .9);
        }
        60% {
            opacity: 1;
            transform: scale3d(1.03, 1.03, 1.03);
        }
        80% {
            transform: scale3d(.97, .97, .97);
        }
        100% {
            opacity: 1;
            transform: scale3d(1, 1, 1);
        }
    }
    
    /* Success/Error Messages */
    .stSuccess {
        background: linear-gradient(135deg, #10b981, #059669);
        color: white;
        border-radius: 12px;
        animation: slideInRight 0.5s ease-out;
    }
    
    .stError {
        background: linear-gradient(135deg, #ef4444, #dc2626);
        color: white;
        border-radius: 12px;
        animation: slideInRight 0.5s ease-out;
    }
    
    .stWarning {
        background: linear-gradient(135deg, #f59e0b, #d97706);
        color: white;
        border-radius: 12px;
        animation: slideInRight 0.5s ease-out;
    }
    
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(30px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    /* Footer */
    .footer {
        margin-top: 3rem;
        padding: 2rem;
        text-align: center;
        background: transparent;
        border-radius: 20px;
        color: white;
        font-weight: 650;
    }
    
    /* Loading Spinner */
    .stSpinner {
        background: linear-gradient(135deg, #667eea, #764ba2);
        border-radius: 50%;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% {
            transform: scale(1);
            opacity: 1;
        }
        50% {
            transform: scale(1.05);
            opacity: 0.8;
        }
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea, #764ba2);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #5a67d8, #6b46c1);
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .header h1 {
            font-size: 2.5rem;
        }
        
        .header p {
            font-size: 1rem;
        }
        
        .main > div {
            padding: 1rem;
            margin: 0.5rem;
        }
    }
    
    /* Smooth Transitions */
    * {
        transition: all 0.3s ease;
    }
    
    /* Hide Streamlit Elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# --- Enhanced Header ---
def render_header():
    st.markdown("""
    <div class="header">
        <h1>🎬 PlayPicks</h1>
        <p>Smarter Picks. Happier Flicks.</p>
    </div>
    """, unsafe_allow_html=True)

# --- Enhanced Footer ---
def render_footer():
    st.markdown("""
    <div class="footer">
        <p>🎬 <strong>PlayPicks</strong> – Your Personal Movie Companion</p>
        <p>Discover the best films, track your favorites, and explore curated recommendations tailored just for you.</p>
        <p>©️ 2025 PlayPicks. All rights reserved.</p>
    </div>
    """, unsafe_allow_html=True)

# --- Enhanced Tabs ---
def render_tabs():
    tabs = ["🔍 Search", "🌈 Mood", "🎥 Watchlist"]
    cols = st.columns(len(tabs))
    
    for i, tab in enumerate(tabs):
        with cols[i]:
            if st.button(tab, use_container_width=True, key=f"tab_{tab}"):
                st.session_state.selected_tab = tab.split(' ')[1]  # Get the tab name without emoji
                st.session_state.current_page = "main"  # Reset to main page when switching tabs
                st.rerun()

# --- Session State ---
def init_session_state():
    if "current_page" not in st.session_state:
        st.session_state.current_page = "main"
    if "selected_tab" not in st.session_state:
        st.session_state.selected_tab = "Search"
    if "watchlist" not in st.session_state:
        st.session_state.watchlist = []
    if "search_history" not in st.session_state:
        st.session_state.search_history = []
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(hash(datetime.now()))

# --- Main ---
def main():
    inject_css()
    init_session_state()
    
    # Check if we should show movie details page
    if st.session_state.current_page == "movie_details":
        render_movie_details_page()
    else:
        # Show main app with tabs
        render_header()
        render_tabs()

        if st.session_state.selected_tab == "Search":
            render_search_tab()
        elif st.session_state.selected_tab == "Mood":
            render_mood_tab()
        elif st.session_state.selected_tab == "Watchlist":
            render_watchlist_tab()

        render_footer()

if __name__ == "__main__":
    main()