"""
Database module for storing and retrieving news and jobs data.
Supports both CSV and SQLite storage.
"""
import csv
import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional


class Database:
    """Handles data storage and retrieval for news and jobs."""
    
    def __init__(self, db_type: str = "csv", db_path: str = "data"):
        """
        Initialize database.
        
        Args:
            db_type: "csv" or "sqlite"
            db_path: Path to data directory
        """
        self.db_type = db_type
        self.db_path = db_path
        self.news_file = os.path.join(db_path, "news.csv")
        self.jobs_file = os.path.join(db_path, "jobs.csv")
        self.db_file = os.path.join(db_path, "dailybuzz.db")
        
        # Create data directory if it doesn't exist
        os.makedirs(db_path, exist_ok=True)
        
        if db_type == "sqlite":
            self._init_sqlite()
        else:
            self._init_csv()
    
    def _init_csv(self):
        """Initialize CSV files with headers if they don't exist."""
        # Initialize news CSV
        if not os.path.exists(self.news_file):
            with open(self.news_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['id', 'title', 'category', 'date', 'source', 'link', 'description'])
        
        # Initialize jobs CSV
        if not os.path.exists(self.jobs_file):
            with open(self.jobs_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['id', 'title', 'company', 'location', 'job_type', 'deadline', 'link', 'description'])
    
    def _init_sqlite(self):
        """Initialize SQLite database with tables."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        # Create news table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS news (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                category TEXT,
                date TEXT,
                source TEXT,
                link TEXT,
                description TEXT
            )
        ''')
        
        # Create jobs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                company TEXT,
                location TEXT,
                job_type TEXT,
                deadline TEXT,
                link TEXT,
                description TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_news(self, news_items: List[Dict]):
        """
        Save news items to database.
        
        Args:
            news_items: List of dictionaries with news data
        """
        if self.db_type == "csv":
            self._save_news_csv(news_items)
        else:
            self._save_news_sqlite(news_items)
    
    def _save_news_csv(self, news_items: List[Dict]):
        """Save news to CSV file."""
        # Read existing IDs to avoid duplicates
        existing_ids = set()
        if os.path.exists(self.news_file):
            with open(self.news_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                existing_ids = {row['id'] for row in reader if 'id' in row}
        
        # Append new items
        with open(self.news_file, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            for item in news_items:
                news_id = item.get('id', f"news_{datetime.now().timestamp()}")
                if news_id not in existing_ids:
                    writer.writerow([
                        news_id,
                        item.get('title', ''),
                        item.get('category', 'General'),
                        item.get('date', ''),
                        item.get('source', ''),
                        item.get('link', ''),
                        item.get('description', '')
                    ])
                    existing_ids.add(news_id)
    
    def _save_news_sqlite(self, news_items: List[Dict]):
        """Save news to SQLite database."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        for item in news_items:
            cursor.execute('''
                INSERT OR IGNORE INTO news (title, category, date, source, link, description)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                item.get('title', ''),
                item.get('category', 'General'),
                item.get('date', ''),
                item.get('source', ''),
                item.get('link', ''),
                item.get('description', '')
            ))
        
        conn.commit()
        conn.close()
    
    def save_jobs(self, job_items: List[Dict]):
        """
        Save job items to database.
        
        Args:
            job_items: List of dictionaries with job data
        """
        if self.db_type == "csv":
            self._save_jobs_csv(job_items)
        else:
            self._save_jobs_sqlite(job_items)
    
    def _save_jobs_csv(self, job_items: List[Dict]):
        """Save jobs to CSV file."""
        existing_ids = set()
        if os.path.exists(self.jobs_file):
            with open(self.jobs_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                existing_ids = {row['id'] for row in reader if 'id' in row}
        
        with open(self.jobs_file, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            for item in job_items:
                job_id = item.get('id', f"job_{datetime.now().timestamp()}")
                if job_id not in existing_ids:
                    writer.writerow([
                        job_id,
                        item.get('title', ''),
                        item.get('company', ''),
                        item.get('location', ''),
                        item.get('job_type', 'Full-time'),
                        item.get('deadline', ''),
                        item.get('link', ''),
                        item.get('description', '')
                    ])
                    existing_ids.add(job_id)
    
    def _save_jobs_sqlite(self, job_items: List[Dict]):
        """Save jobs to SQLite database."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        for item in job_items:
            cursor.execute('''
                INSERT OR IGNORE INTO jobs (title, company, location, job_type, deadline, link, description)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                item.get('title', ''),
                item.get('company', ''),
                item.get('location', ''),
                item.get('job_type', 'Full-time'),
                item.get('deadline', ''),
                item.get('link', ''),
                item.get('description', '')
            ))
        
        conn.commit()
        conn.close()
    
    def get_news(self, category: Optional[str] = None, search_query: Optional[str] = None) -> List[Dict]:
        """
        Retrieve news items with optional filtering.
        
        Args:
            category: Filter by category
            search_query: Search in title and description
        
        Returns:
            List of news dictionaries
        """
        if self.db_type == "csv":
            return self._get_news_csv(category, search_query)
        else:
            return self._get_news_sqlite(category, search_query)
    
    def _get_news_csv(self, category: Optional[str], search_query: Optional[str]) -> List[Dict]:
        """Get news from CSV file."""
        if not os.path.exists(self.news_file):
            return []
        
        news_items = []
        with open(self.news_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Filter by category
                if category and row.get('category', '').lower() != category.lower():
                    continue
                
                # Filter by search query
                if search_query:
                    query_lower = search_query.lower()
                    title = row.get('title', '').lower()
                    desc = row.get('description', '').lower()
                    if query_lower not in title and query_lower not in desc:
                        continue
                
                news_items.append(dict(row))
        
        return news_items
    
    def _get_news_sqlite(self, category: Optional[str], search_query: Optional[str]) -> List[Dict]:
        """Get news from SQLite database."""
        conn = sqlite3.connect(self.db_file)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        query = "SELECT * FROM news WHERE 1=1"
        params = []
        
        if category:
            query += " AND category = ?"
            params.append(category)
        
        if search_query:
            query += " AND (title LIKE ? OR description LIKE ?)"
            params.extend([f"%{search_query}%", f"%{search_query}%"])
        
        query += " ORDER BY date DESC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        news_items = [dict(row) for row in rows]
        
        conn.close()
        return news_items
    
    def get_jobs(self, job_type: Optional[str] = None, location: Optional[str] = None, 
                 search_query: Optional[str] = None) -> List[Dict]:
        """
        Retrieve job items with optional filtering.
        
        Args:
            job_type: Filter by job type
            location: Filter by location
            search_query: Search in title and description
        
        Returns:
            List of job dictionaries
        """
        if self.db_type == "csv":
            return self._get_jobs_csv(job_type, location, search_query)
        else:
            return self._get_jobs_sqlite(job_type, location, search_query)
    
    def _get_jobs_csv(self, job_type: Optional[str], location: Optional[str], 
                     search_query: Optional[str]) -> List[Dict]:
        """Get jobs from CSV file."""
        if not os.path.exists(self.jobs_file):
            return []
        
        job_items = []
        with open(self.jobs_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Filter by job type
                if job_type and row.get('job_type', '').lower() != job_type.lower():
                    continue
                
                # Filter by location
                if location and location.lower() not in row.get('location', '').lower():
                    continue
                
                # Filter by search query
                if search_query:
                    query_lower = search_query.lower()
                    title = row.get('title', '').lower()
                    desc = row.get('description', '').lower()
                    if query_lower not in title and query_lower not in desc:
                        continue
                
                job_items.append(dict(row))
        
        return job_items
    
    def _get_jobs_sqlite(self, job_type: Optional[str], location: Optional[str], 
                        search_query: Optional[str]) -> List[Dict]:
        """Get jobs from SQLite database."""
        conn = sqlite3.connect(self.db_file)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        query = "SELECT * FROM jobs WHERE 1=1"
        params = []
        
        if job_type:
            query += " AND job_type = ?"
            params.append(job_type)
        
        if location:
            query += " AND location LIKE ?"
            params.append(f"%{location}%")
        
        if search_query:
            query += " AND (title LIKE ? OR description LIKE ?)"
            params.extend([f"%{search_query}%", f"%{search_query}%"])
        
        query += " ORDER BY deadline ASC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        job_items = [dict(row) for row in rows]
        
        conn.close()
        return job_items
    
    def clear_news(self):
        """Clear all news from database."""
        if self.db_type == "csv":
            if os.path.exists(self.news_file):
                with open(self.news_file, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(['id', 'title', 'category', 'date', 'source', 'link', 'description'])
        else:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM news")
            conn.commit()
            conn.close()
    
    def clear_jobs(self):
        """Clear all jobs from database."""
        if self.db_type == "csv":
            if os.path.exists(self.jobs_file):
                with open(self.jobs_file, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(['id', 'title', 'company', 'location', 'job_type', 'deadline', 'link', 'description'])
        else:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM jobs")
            conn.commit()
            conn.close()

