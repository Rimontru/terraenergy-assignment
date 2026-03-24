from typing import List, Dict, Any, Tuple
from app.services.insight_service import InsightService
from app.repositories.article_repository import ArticleRepository

class ArticleProcessor:
    def __init__(self, insight_service: InsightService, article_repository: ArticleRepository) -> None:
        self.insight_service = insight_service
        self.article_repository = article_repository

    def process(self, articles_data: List[Dict[str, Any]]) -> Tuple[int, int]:
        new_articles_count = 0
        updated_articles_count = 0

        for item in articles_data:
            existing_article = self.article_repository.get_by_url(item["url"])
            
            if existing_article:
                updated_articles_count += 1
                continue
                
            insight = self.insight_service.generate_insight(item.get("summary", ""))

            article_data = {
                "title": item["title"],
                "url": item["url"],
                "summary": item["summary"],
                "insight": insight,
                "published_at": item["published_at"]
            }
            
            self.article_repository.create(article_data)
            new_articles_count += 1

        self.article_repository.commit()

        return new_articles_count, updated_articles_count
