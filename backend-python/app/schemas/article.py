from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional

class ArticleBase(BaseModel):
    title: str
    url: HttpUrl
    summary: Optional[str] = None
    insight: Optional[str] = None
    published_at: Optional[datetime] = None

class ArticleCreate(ArticleBase):
    pass

class ArticleResponse(ArticleBase):
    id: int
    scraped_at: datetime
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

class ScrapeResponse(BaseModel):
    message: str
    new_articles: int
    skipped_articles: int
