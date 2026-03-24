import pytest
from fastapi.testclient import TestClient

def test_health_check(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_get_articles_empty(client: TestClient):
    # Initially the database is empty
    response = client.get("/api/v1/articles")
    assert response.status_code == 200
    assert response.json() == []

def test_trigger_scrape_and_get_articles(client: TestClient, mocker):
    # Mock the dependencies that call external services
    # We do not want to actually hit the website or OpenAI in this test
    
    mock_scrape_data = [
        {
            "title": "Test Article 1",
            "url": "https://terraenergy.io/test-1",
            "summary": "Summary 1",
            "published_at": "2023-10-01T00:00:00Z"
        }
    ]
    
    # Mock the scraper
    mocker.patch(
        "app.scraper.blog_scraper.BlogScraper.scrape",
        return_value=mock_scrape_data
    )
    
    # Mock the insight generator
    mocker.patch(
        "app.services.insight_service.InsightService.generate_insight",
        return_value="Mocked AI insight"
    )

    # 1. Trigger the scrape
    response = client.post("/api/v1/scrape")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Scraping completed",
        "new_articles": 1,
        "skipped_articles": 0
    }

    # 2. Get the articles to verify they were inserted
    response_get = client.get("/api/v1/articles")
    assert response_get.status_code == 200
    
    articles = response_get.json()
    assert len(articles) == 1
    
    article = articles[0]
    assert article["title"] == "Test Article 1"
    assert article["url"] == "https://terraenergy.io/test-1"
    assert article["summary"] == "Summary 1"
    assert article["insight"] == "Mocked AI insight"
    assert "id" in article
    assert "created_at" in article

def test_get_articles_with_search(client: TestClient, mocker):
    # Prepare mock data
    mock_scrape_data = [
        {
            "title": "Solar Energy Guide",
            "url": "https://terraenergy.io/solar",
            "summary": "Learn about solar energy",
            "published_at": "2023-10-01T00:00:00Z"
        },
        {
            "title": "Wind Power Basics",
            "url": "https://terraenergy.io/wind",
            "summary": "Learn about wind energy",
            "published_at": "2023-10-02T00:00:00Z"
        }
    ]
    
    # Mock external calls
    mocker.patch("app.scraper.blog_scraper.BlogScraper.scrape", return_value=mock_scrape_data)
    mocker.patch("app.services.insight_service.InsightService.generate_insight", return_value="Insight")
    
    # Insert articles
    client.post("/api/v1/scrape")

    # Search for "Solar"
    response_solar = client.get("/api/v1/articles?search=Solar")
    assert response_solar.status_code == 200
    assert len(response_solar.json()) == 1
    assert response_solar.json()[0]["title"] == "Solar Energy Guide"

    # Search for "Wind"
    response_wind = client.get("/api/v1/articles?search=Wind")
    assert response_wind.status_code == 200
    assert len(response_wind.json()) == 1
    assert response_wind.json()[0]["title"] == "Wind Power Basics"
