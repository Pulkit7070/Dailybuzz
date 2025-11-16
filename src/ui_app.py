"""
Streamlit UI for DailyBuzz application.
Main user interface for viewing news and jobs.
"""
import streamlit as st
import sys
import os
from datetime import datetime

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import Database
from src.fetch_news import NewsFetcher
from src.fetch_jobs import JobFetcher


# Page configuration - white theme
st.set_page_config(
    page_title="DailyBuzz - News & Jobs Aggregator",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Set white theme using custom CSS
st.markdown("""
    <style>
        .main {
            background-color: #ffffff;
        }
        .stApp {
            background-color: #ffffff;
        }
        .stSidebar {
            background-color: #f8f9fa;
        }
        h1, h2, h3, h4, h5, h6 {
            color: #000000 !important;
        }
        p, span, div {
            color: #000000 !important;
        }
        .stMarkdown, .stMarkdown p, .stMarkdown span, .stMarkdown div {
            color: #000000 !important;
        }
        .stText, .stText p, .stText span {
            color: #000000 !important;
        }
        .stCaption {
            color: #000000 !important;
        }
        .stInfo, .stInfo p {
            color: #000000 !important;
        }
        .stSuccess, .stSuccess p {
            color: #000000 !important;
        }
        .stError, .stError p {
            color: #000000 !important;
        }
        .stWarning, .stWarning p {
            color: #000000 !important;
        }
        div[data-testid="stText"], div[data-testid="stText"] p {
            color: #000000 !important;
        }
        div[data-testid="stMarkdownContainer"], div[data-testid="stMarkdownContainer"] p {
            color: #000000 !important;
        }
        label {
            color: #000000 !important;
        }
        .stSelectbox label, .stTextInput label {
            color: #000000 !important;
        }
        .element-container {
            color: #000000 !important;
        }
        .stRadio label {
            color: #000000 !important;
        }
        .stHeader {
            color: #000000 !important;
        }
    </style>
""", unsafe_allow_html=True)

# Get the project root directory (parent of src/)
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(project_root, "data")

# Initialize session state
if 'db' not in st.session_state:
    st.session_state.db = Database(db_type="csv", db_path=data_path)
if 'news_fetcher' not in st.session_state:
    st.session_state.news_fetcher = NewsFetcher()
if 'job_fetcher' not in st.session_state:
    st.session_state.job_fetcher = JobFetcher()


def main():
    """Main application function."""
    # Header
    st.title("DailyBuzz")
    st.markdown("News & Job Updates")
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("Navigation")
        page = st.radio(
            "Choose a page:",
            ["News Feed", "Job Listings"],
            index=0
        )
        
        st.markdown("---")
        st.header("Settings")
        
        # Database type selection
        db_type = st.selectbox(
            "Storage Type:",
            ["CSV", "SQLite"],
            index=0
        )
        
        if db_type != st.session_state.db.db_type:
            st.session_state.db = Database(db_type=db_type.lower(), db_path=data_path)
    
    # Main content area
    if page == "News Feed":
        show_news_page()
    elif page == "Job Listings":
        show_jobs_page()


def show_news_page():
    """Display news feed page."""
    st.header("Latest News")
    
    # Filters and search
    col1, col2, col3 = st.columns([2, 2, 1])
    
    with col1:
        search_query = st.text_input("Search news", placeholder="Enter keywords")
    
    with col2:
        category = st.selectbox(
            "Category",
            ["All", "General", "Education", "Sports", "Technology"]
        )
    
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Refresh News", use_container_width=True):
            with st.spinner("Fetching latest news..."):
                fetch_and_save_news()
                st.success("News updated!")
                st.rerun()
    
    st.markdown("---")
    
    # Get filtered news
    category_filter = None if category == "All" else category
    news_items = st.session_state.db.get_news(
        category=category_filter,
        search_query=search_query if search_query else None
    )
    
    # Display news
    if not news_items:
        st.info("No news found. Click 'Refresh News' to fetch latest updates.")
    else:
        st.write(f"Found {len(news_items)} news articles")
        
        for idx, news in enumerate(news_items):
            with st.container():
                st.markdown(f"### [{news.get('category', 'General')}] {news.get('title', 'No Title')}")
                
                # Description
                description = news.get('description', 'No description available')
                if len(description) > 200:
                    description = description[:200] + "..."
                st.markdown(f"{description}")
                
                # Metadata
                col_meta1, col_meta2, col_meta3 = st.columns(3)
                with col_meta1:
                    date_str = news.get('date', 'Unknown date')[:10] if len(news.get('date', '')) > 10 else news.get('date', 'Unknown date')
                    st.caption(f"Date: {date_str}")
                with col_meta2:
                    st.caption(f"Source: {news.get('source', 'Unknown source')}")
                with col_meta3:
                    if news.get('link'):
                        st.markdown(f"[Read More]({news.get('link')})")
                
                st.markdown("---")


def show_jobs_page():
    """Display job listings page."""
    st.header("Job Listings")
    
    # Filters and search
    col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
    
    with col1:
        search_query = st.text_input("Search jobs", placeholder="Enter keywords", key="job_search")
    
    with col2:
        job_type = st.selectbox(
            "Job Type",
            ["All", "Full-time", "Part-time", "Internship", "Government"]
        )
    
    with col3:
        location = st.text_input("Location", placeholder="e.g., Bangalore", key="job_location")
    
    with col4:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Refresh Jobs", use_container_width=True):
            with st.spinner("Fetching latest jobs..."):
                fetch_and_save_jobs()
                st.success("Jobs updated!")
                st.rerun()
    
    st.markdown("---")
    
    # Get filtered jobs
    job_type_filter = None if job_type == "All" else job_type
    location_filter = None if not location else location
    job_items = st.session_state.db.get_jobs(
        job_type=job_type_filter,
        location=location_filter,
        search_query=search_query if search_query else None
    )
    
    # Display jobs
    if not job_items:
        st.info("No jobs found. Click 'Refresh Jobs' to fetch latest listings.")
    else:
        st.write(f"Found {len(job_items)} job listings")
        
        for idx, job in enumerate(job_items):
            with st.container():
                st.markdown(f"### {job.get('title', 'No Title')}")
                st.markdown(f"**Company:** {job.get('company', 'Unknown')} | **Location:** {job.get('location', 'Not specified')}")
                
                # Description
                description = job.get('description', 'No description available')
                if len(description) > 200:
                    description = description[:200] + "..."
                st.markdown(f"{description}")
                
                # Deadline
                deadline = job.get('deadline', 'Not specified')
                if deadline and deadline != 'Not specified':
                    st.caption(f"Deadline: {deadline}")
                
                # Link
                if job.get('link'):
                    st.markdown(f"[View Details]({job.get('link')})")
                
                st.markdown("---")


def fetch_and_save_news():
    """Fetch news and save to database."""
    try:
        categories = ["general", "education", "sports", "technology"]
        all_news = st.session_state.news_fetcher.fetch_news(categories)
        
        if all_news:
            st.session_state.db.save_news(all_news)
            return len(all_news)
        return 0
    except Exception as e:
        st.error(f"Error fetching news: {e}")
        return 0


def fetch_and_save_jobs():
    """Fetch jobs and save to database."""
    try:
        all_jobs = st.session_state.job_fetcher.fetch_jobs()
        
        if all_jobs:
            st.session_state.db.save_jobs(all_jobs)
            return len(all_jobs)
        return 0
    except Exception as e:
        st.error(f"Error fetching jobs: {e}")
        return 0


if __name__ == "__main__":
    main()

