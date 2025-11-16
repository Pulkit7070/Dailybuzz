"""
News fetching module.
Fetches news from NewsAPI and RSS feeds.
"""
import requests
import feedparser
from datetime import datetime
from typing import List, Dict
import os


class NewsFetcher:
    """Fetches news from various sources."""
    
    def __init__(self, newsapi_key: str = None):
        """
        Initialize news fetcher.
        
        Args:
            newsapi_key: NewsAPI API key (optional, can use RSS if not provided)
        """
        self.newsapi_key = newsapi_key or os.getenv('NEWSAPI_KEY', '')
        self.newsapi_base = "https://newsapi.org/v2"
    
    def fetch_from_newsapi(self, category: str = "general", country: str = "in", 
                          page_size: int = 20) -> List[Dict]:
        """
        Fetch news from NewsAPI.
        
        Args:
            category: News category (general, education, sports, technology)
            country: Country code (default: in for India)
            page_size: Number of articles to fetch
        
        Returns:
            List of news dictionaries
        """
        if not self.newsapi_key:
            return []
        
        try:
            # Map category to NewsAPI category
            category_map = {
                "general": "general",
                "education": "general",  # NewsAPI doesn't have education category
                "sports": "sports",
                "technology": "technology"
            }
            
            api_category = category_map.get(category.lower(), "general")
            
            url = f"{self.newsapi_base}/top-headlines"
            params = {
                "country": country,
                "category": api_category,
                "pageSize": page_size,
                "apiKey": self.newsapi_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            news_items = []
            for article in data.get("articles", []):
                if article.get("title") and article.get("url"):
                    news_items.append({
                        "id": f"newsapi_{hash(article.get('url', ''))}",
                        "title": article.get("title", "").strip(),
                        "category": category.capitalize(),
                        "date": article.get("publishedAt", datetime.now().isoformat()),
                        "source": article.get("source", {}).get("name", "Unknown"),
                        "link": article.get("url", ""),
                        "description": article.get("description", "").strip() or "No description available"
                    })
            
            return news_items
        
        except Exception as e:
            print(f"Error fetching from NewsAPI: {e}")
            return []
    
    def fetch_from_rss(self, category: str = "general") -> List[Dict]:
        """
        Fetch news from RSS feeds.
        
        Args:
            category: News category
        
        Returns:
            List of news dictionaries
        """
        # RSS feed URLs for different categories
        rss_feeds = {
            "general": [
                "https://timesofindia.indiatimes.com/rssfeeds/-2128838597.cms",
                "https://www.thehindu.com/news/feeder/default.rss"
            ],
            "education": [
                "https://www.thehindu.com/news/national/feeder/default.rss",
                "https://www.ndtv.com/education/rss"
            ],
            "sports": [
                "https://timesofindia.indiatimes.com/rssfeeds/4719148.cms",
                "https://www.thehindu.com/sport/feeder/default.rss"
            ],
            "technology": [
                "https://timesofindia.indiatimes.com/rssfeeds/66949542.cms",
                "https://www.thehindu.com/sci-tech/technology/feeder/default.rss"
            ]
        }
        
        feeds = rss_feeds.get(category.lower(), rss_feeds["general"])
        all_news = []
        
        for feed_url in feeds:
            try:
                feed = feedparser.parse(feed_url)
                
                for entry in feed.entries[:10]:  # Limit to 10 per feed
                    if entry.get("title") and entry.get("link"):
                        # Parse date
                        date_str = ""
                        if hasattr(entry, "published"):
                            date_str = entry.published
                        elif hasattr(entry, "updated"):
                            date_str = entry.updated
                        else:
                            date_str = datetime.now().isoformat()
                        
                        all_news.append({
                            "id": f"rss_{hash(entry.get('link', ''))}",
                            "title": entry.get("title", "").strip(),
                            "category": category.capitalize(),
                            "date": date_str,
                            "source": feed.feed.get("title", "RSS Feed"),
                            "link": entry.get("link", ""),
                            "description": entry.get("description", "").strip() or "No description available"
                        })
            
            except Exception as e:
                print(f"Error fetching RSS feed {feed_url}: {e}")
                continue
        
        return all_news
    
    def fetch_news(self, categories: List[str] = None) -> List[Dict]:
        """
        Fetch news from all sources for given categories.
        
        Args:
            categories: List of categories to fetch (default: all)
        
        Returns:
            List of all news items
        """
        if categories is None:
            categories = ["general", "education", "sports", "technology"]
        
        all_news = []
        
        for category in categories:
            # Try NewsAPI first if key is available
            if self.newsapi_key:
                news_items = self.fetch_from_newsapi(category)
                if news_items:
                    all_news.extend(news_items)
                    continue  # Skip RSS if NewsAPI works
            
            # Fallback to RSS
            news_items = self.fetch_from_rss(category)
            all_news.extend(news_items)
        
        return all_news
    
    def fetch_education_news(self) -> List[Dict]:
        """Fetch education-specific news."""
        return self.fetch_news(["education"])
    
    def fetch_exam_notifications(self) -> List[Dict]:
        """Fetch exam notifications (using education category)."""
        # This can be enhanced with specific RSS feeds for exams
        return self.fetch_news(["education"])


if __name__ == "__main__":
    # Test the news fetcher
    fetcher = NewsFetcher()
    print("Fetching news...")
    news = fetcher.fetch_news(["general", "technology"])
    print(f"Fetched {len(news)} news items")
    for item in news[:3]:
        print(f"- {item['title']} ({item['category']})")

