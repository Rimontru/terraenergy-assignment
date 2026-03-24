from typing import Dict, Any
from fastapi import HTTPException
from app.scraper.blog_scraper import BlogScraper
from app.processing.article_processor import ArticleProcessor

class ScrapeService:
    def __init__(self, blog_scraper: BlogScraper, article_processor: ArticleProcessor) -> None:
        self.blog_scraper = blog_scraper
        self.article_processor = article_processor

    def execute_scrape(self) -> Dict[str, Any]:
        scraped_data = self.blog_scraper.scrape()
        
        if not scraped_data:
            raise HTTPException(status_code=500, detail="Failed to scrape articles or no articles found.")

        new_count, skipped_count = self.article_processor.process(scraped_data)

        return {
            "message": "Scraping completed successfully",
            "new_articles": new_count,
            "skipped_articles": skipped_count
        }
