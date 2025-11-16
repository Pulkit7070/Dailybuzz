# 📰 DailyBuzz - News & Jobs Aggregator

A simple Python-based desktop application that helps students and job-seekers stay updated with latest educational news, exam notifications, scholarships, and job & internship listings.

## 🎯 Features

- **📰 News Aggregation**
  - Fetch news from NewsAPI and RSS feeds
  - Categories: General, Education, Sports, Technology
  - Search and filter functionality
  - Click to read full articles

- **💼 Job Listings**
  - Browse job opportunities
  - Filter by job type (Full-time, Part-time, Internship, Government)
  - Filter by location
  - Search by keywords
  - View job details and deadlines

- **💾 Data Storage**
  - Store data locally in CSV or SQLite
  - No external database required
  - Fast and reliable

- **🎨 Clean Interface**
  - Simple and intuitive UI built with Streamlit
  - Easy navigation
  - Responsive design

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**

2. **Navigate to the project directory**
   ```bash
   cd dailybuzz
   ```

3. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

4. **Activate virtual environment**
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

5. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

**Option 1: Using main.py**
```bash
python main.py
```

**Option 2: Direct Streamlit command**
```bash
streamlit run src/ui_app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📋 Configuration

### NewsAPI Setup (Optional but Recommended)

1. Visit [NewsAPI.org](https://newsapi.org)
2. Sign up for a free account
3. Get your API key from the dashboard
4. Enter the API key in the sidebar settings when running the app

**Note:** Without NewsAPI key, the app will use RSS feeds which may have limited content.

## 📁 Project Structure

```
dailybuzz/
│
├── data/                  # Data storage directory
│   ├── news.csv          # News data (CSV format)
│   ├── jobs.csv          # Jobs data (CSV format)
│   └── dailybuzz.db      # SQLite database (if using SQLite)
│
├── src/                   # Source code
│   ├── database.py       # Database operations (CSV/SQLite)
│   ├── fetch_news.py     # News fetching from APIs/RSS
│   ├── fetch_jobs.py     # Job listings fetching
│   └── ui_app.py         # Streamlit UI application
│
├── main.py               # Application entry point
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🎮 How to Use

### 1. Fetch News

- Click on **"📰 News Feed"** in the sidebar
- Click **"🔄 Refresh News"** button to fetch latest news
- Use the search bar to find specific news
- Filter by category (General, Education, Sports, Technology)
- Click **"🔗 Read More"** to open full article in browser

### 2. Browse Jobs

- Click on **"💼 Job Listings"** in the sidebar
- Click **"🔄 Refresh Jobs"** button to fetch latest job listings
- Use filters to narrow down:
  - Job Type: Full-time, Part-time, Internship, Government
  - Location: Enter city or state
- Search by keywords
- Click **"🔗 View Details"** to see job details

### 3. Settings

- **Storage Type:** Choose between CSV or SQLite
- **NewsAPI Key:** Enter your API key for better news coverage

## 🛠️ Technical Details

### Technology Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.7+ |
| UI Framework | Streamlit |
| Data Storage | CSV / SQLite |
| Data Fetching | NewsAPI, RSS feeds |
| HTTP Requests | Requests library |
| RSS Parsing | Feedparser |

### Database Options

**CSV (Default)**
- Simple file-based storage
- Easy to view and edit
- Files: `data/news.csv`, `data/jobs.csv`

**SQLite**
- Relational database
- Better for larger datasets
- File: `data/dailybuzz.db`

### Data Sources

**News:**
- NewsAPI (requires API key)
- RSS feeds from:
  - Times of India
  - The Hindu
  - NDTV Education

**Jobs:**
- Sample job listings (included)
- RSS feeds (when available)
- CSV import support

## 📝 Development

### Adding Custom News Sources

Edit `src/fetch_news.py` and add RSS feed URLs to the `rss_feeds` dictionary.

### Adding Custom Job Sources

Edit `src/fetch_jobs.py` and:
- Add RSS feed URLs to `fetch_from_rss()` method
- Or modify `_get_sample_jobs()` to add more sample data
- Or create a CSV file and use `load_from_csv()` method

### Customizing UI

Edit `src/ui_app.py` to modify:
- Page layout
- Colors and styling
- Additional filters
- Display format

## 🐛 Troubleshooting

### Issue: "No news found"
- **Solution:** Click "Refresh News" button. If still empty, check your NewsAPI key or internet connection.

### Issue: "Module not found"
- **Solution:** Make sure all dependencies are installed: `pip install -r requirements.txt`

### Issue: "Port already in use"
- **Solution:** Streamlit will automatically use the next available port, or stop other Streamlit instances.

### Issue: RSS feeds not working
- **Solution:** Some RSS feeds may be temporarily unavailable. The app will try multiple sources.

## 🔮 Future Enhancements

- [ ] Daily notification pop-ups
- [ ] Save favorite jobs/news
- [ ] Dark mode
- [ ] AI-based recommendations
- [ ] Keyword alerts
- [ ] Resume builder integration
- [ ] Mobile app version (Kivy)
- [ ] Push notifications

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 👨‍💻 Author

Built for students and job seekers who want to stay updated with news and opportunities.

## 📞 Support

For issues, questions, or suggestions, please open an issue on the repository.

---

**Made with ❤️ for students and job seekers**

**Happy job hunting! 🎓💼**

