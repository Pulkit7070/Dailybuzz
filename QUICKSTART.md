# 🚀 Quick Start Guide

## Installation (5 minutes)

### Step 1: Install Python
Make sure you have Python 3.7 or higher installed.
```bash
python --version
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the App

**Windows:**
```bash
# Option 1: Double-click run.bat
# Option 2: Run in terminal
streamlit run src/ui_app.py
```

**Mac/Linux:**
```bash
# Option 1: Run script
chmod +x run.sh
./run.sh

# Option 2: Run directly
streamlit run src/ui_app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## First Time Setup

1. **Get NewsAPI Key (Optional but Recommended)**
   - Go to https://newsapi.org
   - Sign up (free)
   - Copy your API key
   - Paste it in the sidebar when the app opens

2. **Fetch Your First News**
   - Click "📰 News Feed" in sidebar
   - Click "🔄 Refresh News" button
   - Wait a few seconds for news to load

3. **Browse Jobs**
   - Click "💼 Job Listings" in sidebar
   - Click "🔄 Refresh Jobs" button
   - Use filters to find jobs you like

## Troubleshooting

**Problem:** App won't start
- **Solution:** Make sure Streamlit is installed: `pip install streamlit`

**Problem:** No news showing
- **Solution:** Click "Refresh News" button. Check internet connection.

**Problem:** Import errors
- **Solution:** Make sure you're in the `dailybuzz` directory when running

## Need Help?

Check the full README.md for detailed documentation.

