from typing import List, Optional
from app.repositories.article_repository import ArticleRepository
from app.db.models import Article

class ArticleService:
    def __init__(self, article_repository: ArticleRepository) -> None:
        self.article_repository = article_repository

    def get_articles(self, search: Optional[str] = None) -> List[Article]:
        return self.article_repository.get_all(search=search)
