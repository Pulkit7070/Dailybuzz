"""
Job fetching module.
Fetches jobs from RSS feeds and can load from CSV.
"""
import feedparser
import csv
import os
from datetime import datetime
from typing import List, Dict


class JobFetcher:
    """Fetches job listings from various sources."""
    
    def __init__(self):
        """Initialize job fetcher."""
        self.sample_jobs = self._get_sample_jobs()
    
    def _get_sample_jobs(self) -> List[Dict]:
        """
        Get sample job listings.
        These can be replaced with actual API/RSS feeds.
        
        Returns:
            List of sample job dictionaries
        """
        return [
            {
                "id": "job_001",
                "title": "Software Engineer - Python Developer",
                "company": "Tech Solutions Inc.",
                "location": "Bangalore, Karnataka",
                "job_type": "Full-time",
                "deadline": "2025-12-31",
                "link": "https://example.com/job/001",
                "description": "Looking for an experienced Python developer with 2+ years of experience in web development."
            },
            {
                "id": "job_002",
                "title": "Data Science Intern",
                "company": "AI Innovations",
                "location": "Mumbai, Maharashtra",
                "job_type": "Internship",
                "deadline": "2025-11-30",
                "link": "https://example.com/job/002",
                "description": "Internship opportunity for students interested in machine learning and data analysis."
            },
            {
                "id": "job_003",
                "title": "Government Clerk Position",
                "company": "State Government",
                "location": "Delhi",
                "job_type": "Government",
                "deadline": "2025-12-15",
                "link": "https://example.com/job/003",
                "description": "Government job opening for clerk position. Minimum qualification: Graduation."
            },
            {
                "id": "job_004",
                "title": "Frontend Developer",
                "company": "WebTech Solutions",
                "location": "Hyderabad, Telangana",
                "job_type": "Full-time",
                "deadline": "2025-12-20",
                "link": "https://example.com/job/004",
                "description": "React.js developer needed for frontend development projects."
            },
            {
                "id": "job_005",
                "title": "Research Assistant - Education",
                "company": "University Research Center",
                "location": "Pune, Maharashtra",
                "job_type": "Part-time",
                "deadline": "2025-11-25",
                "link": "https://example.com/job/005",
                "description": "Part-time research assistant position for education research projects."
            },
            {
                "id": "job_006",
                "title": "Marketing Intern",
                "company": "Digital Marketing Agency",
                "location": "Chennai, Tamil Nadu",
                "job_type": "Internship",
                "deadline": "2025-12-10",
                "link": "https://example.com/job/006",
                "description": "Internship for marketing students interested in digital marketing."
            },
            {
                "id": "job_007",
                "title": "Bank PO Recruitment",
                "company": "Public Sector Bank",
                "location": "All India",
                "job_type": "Government",
                "deadline": "2025-12-05",
                "link": "https://example.com/job/007",
                "description": "Probationary Officer recruitment drive. Age limit: 21-30 years."
            },
            {
                "id": "job_008",
                "title": "Backend Developer - Node.js",
                "company": "StartupXYZ",
                "location": "Remote",
                "job_type": "Full-time",
                "deadline": "2025-12-28",
                "link": "https://example.com/job/008",
                "description": "Remote position for Node.js backend developer. Work from anywhere."
            },
            {
                "id": "job_009",
                "title": "Content Writing Intern",
                "company": "Media House",
                "location": "Kolkata, West Bengal",
                "job_type": "Internship",
                "deadline": "2025-11-20",
                "link": "https://example.com/job/009",
                "description": "Content writing internship for students with good writing skills."
            },
            {
                "id": "job_010",
                "title": "SSC CGL Recruitment",
                "company": "Staff Selection Commission",
                "location": "All India",
                "job_type": "Government",
                "deadline": "2025-12-12",
                "link": "https://example.com/job/010",
                "description": "Combined Graduate Level examination notification. Multiple vacancies."
            }
        ]
    
    def fetch_from_rss(self) -> List[Dict]:
        """
        Fetch jobs from RSS feeds.
        Note: Most job portals don't provide public RSS feeds,
        so this is a placeholder for when feeds are available.
        
        Returns:
            List of job dictionaries
        """
        # Example RSS feeds (replace with actual job portal RSS if available)
        rss_feeds = [
            # Add actual job portal RSS feeds here when available
        ]
        
        all_jobs = []
        
        for feed_url in rss_feeds:
            try:
                feed = feedparser.parse(feed_url)
                
                for entry in feed.entries:
                    if entry.get("title") and entry.get("link"):
                        all_jobs.append({
                            "id": f"rss_job_{hash(entry.get('link', ''))}",
                            "title": entry.get("title", "").strip(),
                            "company": entry.get("author", "Unknown Company"),
                            "location": self._extract_location(entry.get("description", "")),
                            "job_type": self._extract_job_type(entry.get("title", "")),
                            "deadline": entry.get("updated", ""),
                            "link": entry.get("link", ""),
                            "description": entry.get("description", "").strip()
                        })
            
            except Exception as e:
                print(f"Error fetching job RSS feed {feed_url}: {e}")
                continue
        
        return all_jobs
    
    def _extract_location(self, text: str) -> str:
        """Extract location from text (simple implementation)."""
        # Common Indian cities
        cities = ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai", 
                 "Kolkata", "Pune", "Ahmedabad", "Jaipur"]
        for city in cities:
            if city.lower() in text.lower():
                return city
        return "Not specified"
    
    def _extract_job_type(self, title: str) -> str:
        """Extract job type from title."""
        title_lower = title.lower()
        if "intern" in title_lower:
            return "Internship"
        elif "govt" in title_lower or "government" in title_lower or "ssc" in title_lower or "bank" in title_lower:
            return "Government"
        elif "part-time" in title_lower or "part time" in title_lower:
            return "Part-time"
        else:
            return "Full-time"
    
    def fetch_sample_jobs(self) -> List[Dict]:
        """
        Return sample job listings.
        In production, this would fetch from actual sources.
        
        Returns:
            List of sample job dictionaries
        """
        return self.sample_jobs.copy()
    
    def load_from_csv(self, csv_path: str) -> List[Dict]:
        """
        Load jobs from a CSV file.
        
        Args:
            csv_path: Path to CSV file
        
        Returns:
            List of job dictionaries
        """
        if not os.path.exists(csv_path):
            return []
        
        jobs = []
        try:
            with open(csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    jobs.append(dict(row))
        except Exception as e:
            print(f"Error loading jobs from CSV: {e}")
        
        return jobs
    
    def fetch_jobs(self) -> List[Dict]:
        """
        Fetch jobs from all available sources.
        
        Returns:
            List of all job dictionaries
        """
        all_jobs = []
        
        # Try RSS feeds first
        rss_jobs = self.fetch_from_rss()
        all_jobs.extend(rss_jobs)
        
        # If no RSS jobs, use sample data
        if not all_jobs:
            all_jobs = self.fetch_sample_jobs()
        
        return all_jobs


if __name__ == "__main__":
    # Test the job fetcher
    fetcher = JobFetcher()
    print("Fetching jobs...")
    jobs = fetcher.fetch_jobs()
    print(f"Fetched {len(jobs)} job listings")
    for job in jobs[:3]:
        print(f"- {job['title']} at {job['company']} ({job['job_type']})")

