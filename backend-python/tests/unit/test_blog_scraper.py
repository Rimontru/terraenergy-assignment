import pytest
from bs4 import BeautifulSoup
from unittest.mock import patch, Mock
import requests
from datetime import datetime, timezone

from app.scraper.blog_scraper import BlogScraper

@pytest.fixture
def scraper():
    return BlogScraper()

def test_extract_title(scraper):
    html = '<article><h2 class="post-title"><a href="/post-1">Test Title</a></h2></article>'
    soup = BeautifulSoup(html, "html.parser").find("article")
    assert scraper._extract_title(soup) == "Test Title"

def test_extract_url_from_title(scraper):
    html = '<article><h2 class="post-title"><a href="/post-1">Test Title</a></h2></article>'
    soup = BeautifulSoup(html, "html.parser").find("article")
    assert scraper._extract_url(soup) == "/post-1"

def test_extract_summary(scraper):
    html = '<article><div class="post-summary">This is a summary.</div></article>'
    soup = BeautifulSoup(html, "html.parser").find("article")
    assert scraper._extract_summary(soup) == "This is a summary."

def test_extract_date(scraper):
    html = '<article><time datetime="2023-10-01T12:00:00Z">Oct 1, 2023</time></article>'
    soup = BeautifulSoup(html, "html.parser").find("article")
    
    extracted_date = scraper._extract_date(soup)
    assert extracted_date is not None
    assert extracted_date.year == 2023
    assert extracted_date.month == 10
    assert extracted_date.day == 1

@patch("app.scraper.blog_scraper.requests.get")
def test_scrape_success(mock_get, scraper):
    # Mock the HTTP response
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.content = """
    <html>
        <body>
            <article class="blog-post">
                <h2><a href="/post-1">First Post</a></h2>
                <p class="summary">First summary</p>
                <time datetime="2023-10-01T00:00:00Z">Oct 1</time>
            </article>
            <article class="blog-post">
                <h2><a href="/post-2">Second Post</a></h2>
                <p class="summary">Second summary</p>
                <time datetime="2023-10-02T00:00:00Z">Oct 2</time>
            </article>
        </body>
    </html>
    """
    mock_get.return_value = mock_response

    results = scraper.scrape()
    
    assert len(results) == 2
    
    assert results[0]["title"] == "First Post"
    assert results[0]["url"] == "https://terraenergy.io/post-1"
    assert results[0]["summary"] == "First summary"
    
    assert results[1]["title"] == "Second Post"
    assert results[1]["url"] == "https://terraenergy.io/post-2"

@patch("app.scraper.blog_scraper.requests.get")
def test_scrape_http_error(mock_get, scraper):
    # Simulate an HTTP error (e.g. 404 Not Found or timeout)
    mock_get.side_effect = requests.RequestException("Timeout Error")
    
    results = scraper.scrape()
    assert results == []
