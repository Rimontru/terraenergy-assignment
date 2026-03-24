from fastapi import APIRouter, Depends, Query
from typing import List, Optional

from app.schemas.article import ArticleResponse, ScrapeResponse
from app.services.article_service import ArticleService
from app.services.scrape_service import ScrapeService
from app.api.dependencies import get_scrape_service, get_article_service

router = APIRouter()

@router.post("/scrape", response_model=ScrapeResponse)
def trigger_scrape(scrape_service: ScrapeService = Depends(get_scrape_service)) -> ScrapeResponse:
    """
    Manually triggers the scraping process.
    Fetches articles from the blog, generates insights, and saves them to the database.
    """
    return scrape_service.execute_scrape()

@router.get("/articles", response_model=List[ArticleResponse])
def get_articles(
    search: Optional[str] = Query(None, description="Search term for title or summary"),
    article_service: ArticleService = Depends(get_article_service)
) -> List[ArticleResponse]:
    """
    Retrieves the list of articles from the database.
    Supports optional search filtering.
    """
    return article_service.get_articles(search=search)
