from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.repositories.article_repository import ArticleRepository
from app.services.article_service import ArticleService
from app.services.scrape_service import ScrapeService
from app.scraper.blog_scraper import BlogScraper
from app.processing.article_processor import ArticleProcessor
from app.services.insight_service import InsightService

def get_article_repository(db: Session = Depends(get_db)) -> ArticleRepository:
    return ArticleRepository(db)

def get_scrape_service(repository: ArticleRepository = Depends(get_article_repository)) -> ScrapeService:
    insight_service = InsightService()
    processor = ArticleProcessor(insight_service, repository)
    scraper = BlogScraper()
    return ScrapeService(scraper, processor)

def get_article_service(repository: ArticleRepository = Depends(get_article_repository)) -> ArticleService:
    return ArticleService(repository)
