import streamlit as st
import pandas as pd
import plotly.express as px
import io
from datetime import datetime
import os
from app import MovieRecommendationSystem

# Page configuration
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# Custom CSS styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    
    .header h1 {
        font-size: 3rem;
        font-weight: 700;
        margin: 0;
    }
    
    .trailer-btn {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #5a67d8 100%);
        color: white !important;
        padding: 1rem 2rem;
        border-radius: 50px;
        text-decoration: none;
        font-weight: 600;
        font-size: 1.1rem;
        margin-top: 1rem;
        border: none;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .trailer-btn:hover {
        background: linear-gradient(135deg, #5a67d8 0%, #4c51bf 100%);
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
        color: white !important;
    }
    
    .small-trailer-btn {
        background: linear-gradient(135deg, #667eea 0%, #5a67d8 100%);
        color: white !important;
        text-decoration: none;
        padding: 0.75rem;
        border-radius: 10px;
        font-weight: 500;
        text-align: center;
        margin-top: 1rem;
        display: block;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(102, 126, 234, 0.2);
        border: none;
    }
    
    .small-trailer-btn:hover {
        background: linear-gradient(135deg, #5a67d8 0%, #4c51bf 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
        color: white !important;
    }
    
    .movie-card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        transition: all 0.3s;
        border: 1px solid #f0f0f0;
        height: 100%;
        display: flex;
        flex-direction: column;
    }
    
    .movie-card:hover {
        transform: translateY(-5px);
        border-color: #667eea;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.1);
    }
    
    .movie-card h3 {
        font-size: 1.2rem;
        font-weight: 600;
        color: #1a1a1a;
        margin-bottom: 0.75rem;
    }
    
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 500;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
    }
    
    .rating-badge {
        background: #fbbf24;
        color: #1a1a1a;
    }
    
    .lang-badge {
        background: #e5e7eb;
        color: #374151;
    }
    
    .year-badge {
        background: #c7d2fe;
        color: #312e81;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #5a67d8 100%);
        color: white;
        font-weight: 600;
        padding: 0.75rem 2rem;
        border-radius: 12px;
        border: none;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #5a67d8 0%, #4c51bf 100%);
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
    
    .sidebar-content {
        background: #f9fafc;
        padding: 1.5rem;
        border-radius: 16px;
    }
    
    .metric-container {
        background: white;
        padding: 1rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        text-align: center;
        border: 1px solid #f0f0f0;
    }
    
    .metric-label {
        color: #6b7280;
        font-size: 0.9rem;
        margin-bottom: 0.25rem;
    }
    
    .metric-value {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1a1a1a;
    }
    
    .export-section {
        background: linear-gradient(135deg, #667eea10 0%, #764ba210 100%);
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid #667eea30;
        margin-top: 1rem;
    }
    
    /* Burmese movie special styling */
    .burmese-badge {
        background: #ffd966;
        color: #cc0000;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
        margin-left: 0.5rem;
    }
    
    /* Language flag emojis */
    .lang-flag {
        font-size: 1.2rem;
        margin-right: 0.3rem;
    }
    
    /* Cluster meaning card */
    .cluster-meaning {
        background: linear-gradient(135deg, #667eea10 0%, #764ba210 100%);
        padding: 1rem;
        border-radius: 12px;
        border-left: 4px solid #667eea;
        margin-bottom: 1rem;
    }
    
    .cluster-title {
        font-weight: 600;
        color: #1a1a1a;
        margin-bottom: 0.5rem;
    }
    
    .cluster-desc {
        color: #4a5568;
        font-size: 0.95rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <div class="header">
        <h1>🎬 Movie Recommender</h1>
        <p style="opacity: 0.95; margin-top: 0.5rem;">Select a movie • Watch trailer • Get recommendations</p>
    </div>
""", unsafe_allow_html=True)

# TMDB API Key
TMDB_API_KEY = "283873a192677eb1c5be34b0f5741506"

# ===== LIST OF MOVIES TO REMOVE FROM DATASET =====
MOVIES_TO_REMOVE = [
    "Phaint",
    "Pwe", 
    "The Dark Wedding",
    "A Metamorphosis (Aswìn-pyàung-le-kyin ta-khù)",
    "Cold Calling",
    "283873a192677eb1c5be34b0f5741506"
]

# ===== BURMESE MOVIES WITH DIRECT YOUTUBE LINKS (ONLY THE 7 YOU WANT) =====
BURMESE_MOVIE_LINKS = {
    "If My Lover Were A Flower": "https://www.youtube.com/results?search_query=If+My+Lover+Were+A+Flower+trailer",
    "Magical Moe (ပဉ္စလက်မိုး)": "https://www.youtube.com/results?search_query=Magical+Moe+trailer",
    "Kyan Sit Min (ကျန်စစ်မင်း)": "https://www.youtube.com/results?search_query=Kyan+Sit+Min+trailer",
    "Mudras Call": "https://www.youtube.com/results?search_query=Mudras+Call+trailer",
    "Shwe Kyar (ရွှေကြာ)": "https://www.youtube.com/results?search_query=Shwe+Kyar+trailer",
    "The Only Mom (လိပ်ပြာစံအိမ်)": "https://www.youtube.com/results?search_query=The+Only+Mom+trailer",
    "The Last Zawgyi (နောက်ဆုံးဇော်ဂျီ)": "https://www.youtube.com/results?search_query=The+Last+Zawgyi+trailer"
}

# ===== 7 BURMESE MOVIES DATA =====
BURMESE_MOVIES_DATA = [
    {
        'title': 'The Only Mom (လိပ်ပြာစံအိမ်)',
        'genres': 'Horror,Drama',
        'release_year': 2019,
        'vote_average': 7.8,
        'popularity': 85.3,
        'vote_count': 4500,
        'runtime': 115,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A family moves to a colonial house for their autistic daughter, but she becomes possessed by a spirit. Based on true events.',
        'trailer_url': 'https://www.youtube.com/results?search_query=The+Only+Mom+trailer'
    },
    {
        'title': 'Kyan Sit Min (ကျန်စစ်မင်း)',
        'genres': 'History,Action,Drama',
        'release_year': 2018,
        'vote_average': 7.0,
        'popularity': 62.3,
        'vote_count': 2500,
        'runtime': 125,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'Historical epic about King Kyan Sittha of Bagan Dynasty.',
        'trailer_url': 'https://www.youtube.com/results?search_query=Kyan+Sit+Min+trailer'
    },
    {
        'title': 'Mudras Call',
        'genres': 'Horror,Thriller',
        'release_year': 2020,
        'vote_average': 7.1,
        'popularity': 58.9,
        'vote_count': 2100,
        'runtime': 110,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A horror film about ancient curses and supernatural forces.',
        'trailer_url': 'https://www.youtube.com/results?search_query=Mudras+Call+trailer'
    },
    {
        'title': 'Shwe Kyar (ရွှေကြာ)',
        'genres': 'Drama,Romance',
        'release_year': 2019,
        'vote_average': 7.2,
        'popularity': 68.5,
        'vote_count': 2800,
        'runtime': 118,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A romantic drama about love and sacrifice in modern Myanmar.',
        'trailer_url': 'https://www.youtube.com/results?search_query=Shwe+Kyar+trailer'
    },
    {
        'title': 'If My Lover Were A Flower',
        'genres': 'Drama,Romance',
        'release_year': 2025,
        'vote_average': 7.2,
        'popularity': 52.0,
        'vote_count': 200,
        'runtime': 100,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'Myanmar film screened at the ASEAN Film Festival 2025 in Hong Kong.',
        'trailer_url': 'https://www.youtube.com/results?search_query=If+My+Lover+Were+A+Flower+trailer'
    },
    {
        'title': 'Magical Moe (ပဉ္စလက်မိုး)',
        'genres': 'Drama,Romance',
        'release_year': 2025,
        'vote_average': 7.6,
        'popularity': 65.0,
        'vote_count': 400,
        'runtime': 115,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A famous singer comes to Yangon and falls in love, but their parents disapprove due to different social status.',
        'trailer_url': 'https://www.youtube.com/results?search_query=Magical+Moe+trailer'
    },
    {
        'title': 'The Last Zawgyi (နောက်ဆုံးဇော်ဂျီ)',
        'genres': 'Action,Science Fiction',
        'release_year': 2026,
        'vote_average': 7.5,
        'popularity': 75.0,
        'vote_count': 1200,
        'runtime': 120,
        'language': 'Burmese',
        'country': 'Myanmar',
        'is_animation': 0,
        'overview': 'A mysterious alchemist known as Zeragon wages war against APOTECH, a pharmaceutical corporation. Agent Zin discovers their battle is tied to the history of the Mythical Zawgyi.',
        'trailer_url': 'https://www.youtube.com/results?search_query=The+Last+Zawgyi+trailer'
    }
]

# ===== LANGUAGE CLUSTER MEANINGS (UPDATED WITH RENUMBERED CLUSTERS) =====
LANGUAGE_CLUSTER_MEANINGS = {
    'English': {
        0: "Classic Hollywood Dramas (The Godfather, Shawshank Redemption)",
        1: "Action & Blockbusters (Dark Knight, Inception)",
        2: "Sci-Fi & Fantasy (Matrix, Star Wars)",
        3: "Comedy & Romance (Superbad, Bridesmaids)",
        4: "Horror & Thriller (Shining, Silence of Lambs)"
    },
    'Korean': {
        0: "Thrillers & Action (Oldboy, Train to Busan)",
        1: "Dramas & Slice of Life (Parasite, Memories of Murder)",
        2: "Historical & Period Pieces (Masquerade, The Throne)"
    },
    'Japanese': {
        0: "Anime & Animation (Spirited Away, Your Name)",
        1: "Classics & Samurai (Seven Samurai, Ran)",
        2: "Horror & Thriller (Ring, Audition)"
    },
    'Chinese': {
        0: "Martial Arts & Action (Hero, Ip Man)",
        1: "Historical Dramas & Epics (Farewell My Concubine, Crouching Tiger)"
    },
    'Burmese': {
        0: "Horror & Thriller (The Only Mom, Mudras Call)",
        1: "Drama & Romance (Shwe Kyar, Magical Moe)",
        2: "Historical & Action (Kyan Sit Min, The Last Zawgyi)"
    }
}

# Language flag mapping
LANGUAGE_FLAGS = {
    'All': '🌐',
    'English': '🇬🇧',
    'Korean': '🇰🇷',
    'Japanese': '🇯🇵',
    'Chinese': '🇨🇳',
    'Burmese': '🇲🇲'
}

# Load system with movie removal
@st.cache_resource
def load_system():
    system = MovieRecommendationSystem('data/raw/movies.csv', api_key=TMDB_API_KEY)
    try:
        with st.spinner("Loading movies..."):
            system.build_pipeline()
            
        # REMOVE UNWANTED MOVIES FROM DATASET
        if system.df is not None:
            # Remove the unwanted movies if they exist
            for movie_to_remove in MOVIES_TO_REMOVE:
                if movie_to_remove in system.df['title'].values:
                    system.df = system.df[system.df['title'] != movie_to_remove]
                    print(f"✅ Removed '{movie_to_remove}' from dataset")
            
            # Add or update Burmese movies (only the 7 we want)
            for burmese_movie in BURMESE_MOVIES_DATA:
                if burmese_movie['title'] in system.df['title'].values:
                    # Update existing movie
                    system.df.loc[system.df['title'] == burmese_movie['title'], 'trailer_url'] = burmese_movie['trailer_url']
                else:
                    # Add new movie
                    new_movie_df = pd.DataFrame([burmese_movie])
                    system.df = pd.concat([system.df, new_movie_df], ignore_index=True)
            
            print(f"✅ Added/Updated {len(BURMESE_MOVIES_DATA)} Burmese movies in database")
            
        return system
    except Exception as e:
        st.error(f"Error: {e}")
        # Return system with just Burmese movies if main load fails
        system = MovieRecommendationSystem('data/raw/movies.csv', api_key=TMDB_API_KEY)
        system.df = pd.DataFrame(BURMESE_MOVIES_DATA)
        return system

system = load_system()

# Function to get movie trailer URL
def get_movie_trailer_url(movie_title):
    """Get trailer URL for movie - Burmese movies use direct links, others use search"""
    
    # Check if it's a Burmese movie with direct link
    if movie_title in BURMESE_MOVIE_LINKS:
        return BURMESE_MOVIE_LINKS[movie_title]
    
    # For other movies, use TMDB API or YouTube search
    if TMDB_API_KEY and TMDB_API_KEY != "YOUR_API_KEY_HERE":
        if system:
            api_url = system.get_movie_trailer(movie_title)
            if api_url:
                return api_url
    
    # Default: YouTube search
    search = movie_title.replace(' ', '+')
    return f"https://www.youtube.com/results?search_query={search}+official+trailer"

# Get unique languages from dataset
if system and system.df is not None and 'language' in system.df.columns:
    unique_languages = ['All'] + sorted(system.df['language'].unique().tolist())
else:
    unique_languages = ['All', 'English', 'Korean', 'Japanese', 'Chinese', 'Burmese']

# Function to export data to Excel
def export_to_excel(data, sheet_name="Movies", filename="movie_data.xlsx"):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        # Main data sheet
        export_cols = ['title', 'genres', 'release_year', 'vote_average', 'language', 
                       'country', 'runtime', 'is_animation', 'popularity', 'overview']
        if 'cluster' in data.columns:
            export_cols.append('cluster')
        
        available_cols = [col for col in export_cols if col in data.columns]
        data[available_cols].to_excel(writer, sheet_name=sheet_name, index=False)
        
        # Summary sheet
        summary_data = {
            'Metric': ['Export Date', 'Total Movies', 'Languages', 'Animation Movies', 'Avg Rating'],
            'Value': [
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                len(data),
                data['language'].nunique() if 'language' in data.columns else 'N/A',
                len(data[data['is_animation'] == True]) if 'is_animation' in data.columns else 'N/A',
                round(data['vote_average'].mean(), 2) if 'vote_average' in data.columns else 'N/A'
            ]
        }
        summary = pd.DataFrame(summary_data)
        summary.to_excel(writer, sheet_name='Summary', index=False)
        
        # Language distribution
        if 'language' in data.columns:
            lang_dist = data['language'].value_counts().reset_index()
            lang_dist.columns = ['Language', 'Count']
            lang_dist.to_excel(writer, sheet_name='Language Distribution', index=False)
    
    return output.getvalue()

# Sidebar
with st.sidebar:
    st.markdown('<div class="sidebar-content">', unsafe_allow_html=True)
    
    st.markdown("### 🎯 Filters")
    
    # Create language options with flags
    lang_options = {f"{LANGUAGE_FLAGS.get(lang, '')} {lang}": lang for lang in unique_languages}
    selected_lang_display = st.selectbox("Language", list(lang_options.keys()))
    selected_lang = lang_options[selected_lang_display]
    
    anim_only = st.checkbox("Animation only", key="anim_only")
    
    # Number of recommendations slider
    n_recs = st.slider("Number of recommendations", 3, 12, 6, key="n_recs")
    
    # Stats - SHOW ONLY THE SELECTED LANGUAGE COUNT
    if system and system.df is not None:
        st.markdown("---")
        
        # Get count for selected language
        if selected_lang == 'All':
            total_movies = len(system.df)
            st.metric("Total Movies", total_movies)
        else:
            lang_count = len(system.df[system.df['language'] == selected_lang])
            flag = LANGUAGE_FLAGS.get(selected_lang, '')
            st.metric(f"{flag} {selected_lang} Movies", lang_count)
        
        # Show language breakdown only when 'All' is selected
        if selected_lang == 'All':
            st.markdown("---")
            st.markdown("### 📊 Languages")
            
            # Get language counts
            lang_counts = system.df['language'].value_counts()
            
            # Create columns for language stats
            lang_cols = st.columns(2)
            lang_items = list(lang_counts.items())
            
            for i, (lang, count) in enumerate(lang_items):
                with lang_cols[i % 2]:
                    flag = LANGUAGE_FLAGS.get(lang, '🎬')
                    st.metric(f"{flag} {lang}", count)
    
    # ========== EXPORT FEATURE ==========
    st.markdown("---")
    st.markdown("### 📥 Export Data")
    st.markdown('<div class="export-section">', unsafe_allow_html=True)
    
    # Create filtered dataframe for export
    if system and system.df is not None:
        export_df = system.df.copy()
        if selected_lang != 'All' and 'language' in export_df.columns:
            export_df = export_df[export_df['language'] == selected_lang]
        if anim_only and 'is_animation' in export_df.columns:
            export_df = export_df[export_df['is_animation'] == True]
        
        # Export options
        export_type = st.radio(
            "Select export type",
            ["Current Filtered Movies", "All Movies", "Recommendations"],
            key="export_type"
        )
        
        if export_type == "Current Filtered Movies":
            if st.button("📊 Export Filtered Movies"):
                excel_data = export_to_excel(
                    export_df, 
                    "Filtered Movies", 
                    f"filtered_movies_{selected_lang}_{datetime.now().strftime('%Y%m%d')}.xlsx"
                )
                st.download_button(
                    label="📥 Download Excel",
                    data=excel_data,
                    file_name=f"filtered_movies_{selected_lang}_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    key="download_filtered"
                )
        
        elif export_type == "All Movies":
            if st.button("📚 Export All Movies"):
                excel_data = export_to_excel(
                    system.df, 
                    "All Movies", 
                    f"all_movies_{datetime.now().strftime('%Y%m%d')}.xlsx"
                )
                st.download_button(
                    label="📥 Download All Movies",
                    data=excel_data,
                    file_name=f"all_movies_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    key="download_all"
                )
        
        elif export_type == "Recommendations":
            if 'recommendations' in st.session_state and st.session_state['recommendations'] is not None:
                if st.button("🎯 Export Recommendations"):
                    recs = st.session_state['recommendations']
                    excel_data = export_to_excel(
                        recs, 
                        "Recommendations", 
                        f"recommendations_{datetime.now().strftime('%Y%m%d')}.xlsx"
                    )
                    st.download_button(
                        label="📥 Download Recommendations",
                        data=excel_data,
                        file_name=f"recommendations_{datetime.now().strftime('%Y%m%d')}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        key="download_recs"
                    )
            else:
                st.info("Get recommendations first")
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Main content
if system and system.df is not None and not system.df.empty:
    
    # Filter movies for dropdown - FILTERED BY LANGUAGE
    display_df = system.df.copy()
    if selected_lang != 'All' and 'language' in display_df.columns:
        display_df = display_df[display_df['language'] == selected_lang]
    if anim_only and 'is_animation' in display_df.columns:
        display_df = display_df[display_df['is_animation'] == True]
    
    movie_list = display_df['title'].tolist() if 'title' in display_df.columns else []
    
    if not movie_list:
        st.warning(f"No {selected_lang if selected_lang != 'All' else ''} movies match your filters")
    else:
        # Movie selection
        col1, col2 = st.columns([3, 1])
        with col1:
            selected_movie = st.selectbox("🎯 Select a movie", movie_list, key="movie_select")
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            get_recs = st.button("🎬 Get Recommendations", key="get_recs")
        
        if selected_movie:
            # Get movie details
            movie_data = display_df[display_df['title'] == selected_movie].iloc[0]
            
            # Check if it's a Burmese movie
            is_burmese = movie_data.get('language', '') == 'Burmese'
            
            # Selected Movie Section
            st.markdown("---")
            
            # Show language flag in title
            lang_flag = LANGUAGE_FLAGS.get(movie_data.get('language', ''), '🎬')
            st.markdown(f"### 🎬 Selected Movie {lang_flag}")
            
            if is_burmese:
                st.markdown('<span class="burmese-badge">🇲🇲 မြန်မာဇာတ်ကား</span>', unsafe_allow_html=True)
            
            # Movie metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.markdown(f"""
                    <div class="metric-container">
                        <div class="metric-label">Language</div>
                        <div class="metric-value">{movie_data.get('language', 'N/A')}</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                    <div class="metric-container">
                        <div class="metric-label">Rating</div>
                        <div class="metric-value">{movie_data.get('vote_average', 'N/A')}/10</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                    <div class="metric-container">
                        <div class="metric-label">Year</div>
                        <div class="metric-value">{int(movie_data.get('release_year', 'N/A'))}</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col4:
                is_anim = movie_data.get('is_animation', False)
                st.markdown(f"""
                    <div class="metric-container">
                        <div class="metric-label">Type</div>
                        <div class="metric-value">{'Animation' if is_anim else 'Live Action'}</div>
                    </div>
                """, unsafe_allow_html=True)
            
            # Movie overview
            if 'overview' in movie_data and pd.notna(movie_data['overview']):
                st.markdown(f"**Overview:** {movie_data['overview']}")
            
            # Get trailer URL
            trailer_url = get_movie_trailer_url(selected_movie)
            
            # Show trailer button with white text
            st.markdown(f"""
                <div style="text-align: center; margin: 2rem 0;">
                    <a href="{trailer_url}" target="_blank" class="trailer-btn">
                        ▶️ WATCH TRAILER
                    </a>
                </div>
            """, unsafe_allow_html=True)
            
            # Recommendations
            if get_recs:
                with st.spinner("Finding similar movies..."):
                    
                    # Use popularity method only
                    recs = system.get_recommendations(
                        method='popularity',
                        n=n_recs * 3,
                        language=selected_lang if selected_lang != 'All' else None,
                        animation_only=anim_only
                    )
                    
                    if selected_lang != 'All' and recs is not None and 'language' in recs.columns:
                        recs = recs[recs['language'] == selected_lang]
                    
                    if recs is not None and not recs.empty:
                        recs = recs.head(min(n_recs, len(recs)))
                    
                    st.session_state['recommendations'] = recs
            
            # Show recommendations
            if 'recommendations' in st.session_state:
                st.markdown("---")
                st.markdown("### 📽️ Recommended Movies")
                
                recs = st.session_state['recommendations']
                
                if recs is not None and not recs.empty:
                    cols = st.columns(3)
                    
                    for idx, (_, movie) in enumerate(recs.iterrows()):
                        with cols[idx % 3]:
                            title = movie.get('title', 'Unknown')
                            rating = movie.get('vote_average', 'N/A')
                            language = movie.get('language', 'N/A')
                            year = int(movie.get('release_year', 0)) if 'release_year' in movie else 'N/A'
                            genres = str(movie.get('genres', ''))[:50]
                            
                            # Get trailer URL for recommendation
                            rec_trailer = get_movie_trailer_url(title)
                            
                            # Movie card with white text button
                            st.markdown(f"""
                                <div class="movie-card">
                                    <h3>{title}</h3>
                                    <div>
                                        <span class="badge rating-badge">⭐ {rating}</span>
                                        <span class="badge lang-badge">{language}</span>
                                        <span class="badge year-badge">{year}</span>
                                    </div>
                                    <p style="color: #6b7280; font-size: 0.9rem; margin: 0.5rem 0;">
                                        {genres}...
                                    </p>
                                    <a href="{rec_trailer}" target="_blank" class="small-trailer-btn">
                                        ▶️ Watch Trailer
                                    </a>
                                </div>
                            """, unsafe_allow_html=True)
                else:
                    st.info("No recommendations found")
    
    # ===== VIEW MOVIE CLUSTERS WITH RENUMBERED CLUSTERS =====
    with st.expander("📊 View Movie Clusters", expanded=False):
        if hasattr(system, 'df') and 'cluster' in system.df.columns:
            
            # Use filtered dataframe for clusters
            cluster_display_df = display_df.copy() if len(display_df) > 0 else system.df.copy()
            
            if len(cluster_display_df) > 0 and 'cluster' in cluster_display_df.columns:
                st.subheader(f"Movie Clusters Overview {LANGUAGE_FLAGS.get(selected_lang, '')}")
                
                # ===== RENUMBER CLUSTERS TO BE 0,1,2,3... =====
                # Get unique clusters and create mapping to 0,1,2...
                unique_clusters = sorted(cluster_display_df['cluster'].unique())
                cluster_mapping = {old_cluster: new_cluster for new_cluster, old_cluster in enumerate(unique_clusters)}
                
                # Create a new column with renumbered clusters
                cluster_display_df = cluster_display_df.copy()
                cluster_display_df['cluster_renumbered'] = cluster_display_df['cluster'].map(cluster_mapping)
                
                # Simple metrics based on filtered data
                col1, col2, col3 = st.columns(3)
                with col1:
                    if selected_lang == 'All':
                        st.metric("Total Movies", len(cluster_display_df))
                    else:
                        st.metric(f"{selected_lang} Movies", len(cluster_display_df))
                with col2:
                    st.metric("Number of Clusters", len(unique_clusters))
                with col3:
                    avg_per_cluster = round(len(cluster_display_df) / len(unique_clusters), 1) if len(unique_clusters) > 0 else 0
                    st.metric("Avg per Cluster", avg_per_cluster)
                
                # Show Cluster Meanings with renumbered clusters
                if selected_lang != 'All' and selected_lang in LANGUAGE_CLUSTER_MEANINGS:
                    st.markdown("---")
                    st.markdown(f"### 🎯 {selected_lang} Movie Types")
                    
                    meanings = LANGUAGE_CLUSTER_MEANINGS[selected_lang]
                    
                    # Create columns for better display (2 columns)
                    cols = st.columns(2)
                    for i, old_cluster in enumerate(unique_clusters):
                        new_cluster = cluster_mapping[old_cluster]
                        with cols[i % 2]:
                            if new_cluster in meanings:  # Use new_cluster to lookup meaning
                                # Extract type and examples
                                meaning_text = meanings[new_cluster]
                                if '(' in meaning_text:
                                    type_parts = meaning_text.split('(')
                                    movie_type = type_parts[0].strip()
                                    examples = type_parts[1].replace(')', '') if len(type_parts) > 1 else ""
                                else:
                                    movie_type = meaning_text
                                    examples = ""
                                
                                # Count movies in this cluster for this language
                                cluster_count = len(cluster_display_df[cluster_display_df['cluster'] == old_cluster])
                                
                                st.markdown(f"""
                                    <div style="background: linear-gradient(135deg, #667eea10 0%, #764ba210 100%); 
                                              padding: 1rem; 
                                              border-radius: 12px; 
                                              border-left: 4px solid #667eea;
                                              margin-bottom: 1rem;">
                                        <div style="font-weight: 600; color: #1a1a1a; margin-bottom: 0.5rem;">
                                            🎬 Cluster {new_cluster} - {movie_type}
                                            <span style="background: #667eea; color: white; padding: 0.2rem 0.5rem; border-radius: 20px; font-size: 0.8rem; margin-left: 0.5rem;">
                                                {cluster_count} movies
                                            </span>
                                        </div>
                                        <div style="color: #4a5568; font-size: 0.95rem;">
                                            {examples}
                                        </div>
                                    </div>
                                """, unsafe_allow_html=True)
                            else:
                                st.info(f"Cluster {new_cluster}: No description available")
                
                # Simple bar chart with renumbered clusters
                if len(cluster_display_df) > 0:
                    st.markdown("---")
                    st.subheader("📊 Cluster Distribution")
                    
                    # Use renumbered clusters for chart
                    cluster_counts = cluster_display_df['cluster_renumbered'].value_counts().sort_index()
                    st.bar_chart(cluster_counts)
                    
                    # Simple table with renumbered clusters
                    st.caption(f"Cluster Distribution ({selected_lang} Movies)")
                    
                    # Create table with renumbered clusters
                    cluster_data = []
                    for old_cluster in unique_clusters:
                        new_cluster = cluster_mapping[old_cluster]
                        count = len(cluster_display_df[cluster_display_df['cluster'] == old_cluster])
                        cluster_data.append({
                            'Cluster': new_cluster,
                            'Movies': count
                        })
                    
                    cluster_table = pd.DataFrame(cluster_data)
                    cluster_table = cluster_table.sort_values('Cluster')
                    st.dataframe(cluster_table, use_container_width=True, hide_index=True)
                    
                    # Optional: Show original mapping for reference (can be removed)
                    with st.expander("📋 Original Cluster Numbers", expanded=False):
                        mapping_data = []
                        for old_cluster in unique_clusters:
                            new_cluster = cluster_mapping[old_cluster]
                            mapping_data.append({
                                'Original Cluster': old_cluster,
                                'Displayed as': new_cluster
                            })
                        st.dataframe(pd.DataFrame(mapping_data), use_container_width=True, hide_index=True)
                else:
                    st.info(f"No cluster data available for {selected_lang} movies")
            else:
                st.info(f"No cluster data available for {selected_lang} movies")

else:
    st.error("❌ Could not load movies")

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #6b7280; padding: 1rem;">
        <p>Select a movie → Watch trailer → Get recommendations</p>
        <p style="font-size: 0.8rem;">✨ 7 Burmese Movies: If My Lover Were A Flower • Magical Moe • The Only Mom • Kyan Sit Min • Mudras Call • Shwe Kyar • The Last Zawgyi ✨</p>
    </div>
""", unsafe_allow_html=True)