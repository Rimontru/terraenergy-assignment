import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Any, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class BlogScraper:
    BASE_URL = "https://terraenergy.io/our-blog"

    def __init__(self) -> None:
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrapes the TerraEnergy blog for articles.
        Returns a list of dictionaries containing title, url, summary, and published_at.
        """
        try:
            response = requests.get(self.BASE_URL, headers=self.headers, timeout=10)
            response.raise_for_status()
        except requests.RequestException as e:
            logger.error(f"Error fetching the blog page: {e}")
            return []

        soup = BeautifulSoup(response.content, "html.parser")
        articles_data = []

        article_elements = soup.find_all("article")
        
        if not article_elements:
            article_elements = soup.select(".post, .blog-post, .article, .blog-item, .blog-box")

        for element in article_elements:
            title = self._extract_title(element)
            url = self._extract_url(element)
            summary = self._extract_summary(element)
            published_at = self._extract_date(element)

            if title and url:
                articles_data.append({
                    "title": title.strip(),
                    "url": url if url.startswith("http") else f"https://terraenergy.io{url}",
                    "summary": summary.strip() if summary else "",
                    "published_at": published_at
                })

        return articles_data

    def _extract_title(self, element: BeautifulSoup) -> Optional[str]:
        title_tag = element.find(["h1", "h2", "h3"]) or element.find(class_=lambda c: c and "title" in c.lower())
        return title_tag.get_text() if title_tag else None

    def _extract_url(self, element: BeautifulSoup) -> Optional[str]:
        title_tag = element.find(["h1", "h2", "h3"])
        if title_tag:
            a_tag = title_tag.find("a")
            if a_tag and a_tag.get("href"):
                return a_tag["href"]
                
        a_tag = element.find("a")
        return a_tag["href"] if a_tag and a_tag.get("href") else None

    def _extract_summary(self, element: BeautifulSoup) -> Optional[str]:
        summary_tag = element.find(class_=lambda c: c and ("summary" in c.lower() or "excerpt" in c.lower()))
        if summary_tag:
            return summary_tag.get_text()
            
        p_tag = element.find("p")
        return p_tag.get_text() if p_tag else None

    def _extract_date(self, element: BeautifulSoup) -> Optional[datetime]:
        time_tag = element.find("time")
        date_str = None
        
        if time_tag and time_tag.get("datetime"):
            date_str = time_tag["datetime"]
        elif time_tag:
            date_str = time_tag.get_text()
        else:
            date_tag = element.find(class_=lambda c: c and "date" in c.lower())
            if date_tag:
                date_str = date_tag.get_text()
                
        if date_str:
            try:
                return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            except ValueError:
                return None
                
        return None
