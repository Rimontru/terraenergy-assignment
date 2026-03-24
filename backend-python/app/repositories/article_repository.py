from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional, Dict, Any
from app.db.models import Article

class ArticleRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_url(self, url: str) -> Optional[Article]:
        return self.db.query(Article).filter(Article.url == url).first()

    def create(self, article_data: Dict[str, Any]) -> Article:
        article = Article(**article_data)
        self.db.add(article)
        self.db.flush()
        return article

    def get_all(self, search: Optional[str] = None) -> List[Article]:
        query = self.db.query(Article)
        
        if search:
            search_pattern = f"%{search}%"
            query = query.filter(
                or_(
                    Article.title.ilike(search_pattern),
                    Article.summary.ilike(search_pattern)
                )
            )
            
        return query.order_by(Article.scraped_at.desc()).all()

    def commit(self) -> None:
        self.db.commit()
