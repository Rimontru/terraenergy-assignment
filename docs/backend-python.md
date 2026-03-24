# Backend Python - Architecture & Data Flow

## Overview
The `backend-python` application is the core data processing microservice of the TerraEnergy ecosystem. Built with FastAPI and SQLAlchemy, it is responsible for extracting public blog data via web scraping, enriching that data using Artificial Intelligence (OpenAI), and securely persisting it in a PostgreSQL database.

## Architecture

The service follows a layered architecture, strictly adhering to the Single Responsibility Principle (SRP) to keep the codebase maintainable and testable:

1. **API Layer (`app/api/routes.py`)**: Handles incoming HTTP requests (`GET /articles`, `POST /scrape`), orchestrates the service calls, and defines the response structures.
2. **Services Layer (`app/services/`)**: Contains the core business logic.
   - `ScraperService`: Manages HTTP requests to the target website and parses HTML using `BeautifulSoup`.
   - `OpenAIService`: Integrates with the official `openai` Python SDK to generate a "short insight" for each article.
3. **Data Access Layer (`app/db/`)**: 
   - `database.py`: Manages the SQLAlchemy Engine and session lifecycles (Dependency Injection via `yield`).
   - `models.py`: Defines the SQLAlchemy ORM models mapped to the database tables.
4. **Validation Layer (`app/schemas/`)**: Pydantic models that strictly define and validate the data structures entering and leaving the API.

## Data Flow (Flowchart)

The following diagram illustrates the primary data flow when a scraping job is triggered:

```mermaid
graph TD
    Client[Client / Laravel Proxy] -->|POST /scrape| API[FastAPI Route Handler]
    
    subgraph backend-python [Backend Python Microservice]
        API -->|1. Request Scraping| Scraper[ScraperService]
        Scraper -->|2. HTTP GET| WebSite[terraenergy.io/our-blog]
        Scraper -->|3. Parse HTML| BS4[BeautifulSoup4]
        Scraper -->|4. Return Raw Articles| API
        
        API -->|5. Request Insight per Article| OpenAI_Srv[OpenAIService]
        OpenAI_Srv -->|6. API Call| OpenAI_API[OpenAI Cloud API]
        OpenAI_Srv -->|7. Return Insight| API
        
        API -->|8. Validate & Format| Schemas[Pydantic Schemas]
        API -->|9. Persist Data| DB_Session[SQLAlchemy Session]
    end
    
    DB_Session <-->|10. SQL Operations| DB[(PostgreSQL)]
    
    API -->|11. Return Success Status| Client
```

## Deployment

The backend application is fully dockerized and integrated into the global `docker-compose.yml`.

### Prerequisites
- Docker & Docker Compose
- An `.env` file must exist in the `backend-python` directory based on `.env.example`.

### Local Execution (Docker)
1. The service is defined in the root `docker-compose.yml` under the `backend` service.
2. It depends on the `db` (PostgreSQL) service being healthy.
3. The Dockerfile maps the local `./backend-python` directory to `/app` inside the container for hot-reloading.

**Command to start:**
```bash
# Run from the root directory
docker-compose up -d backend
```

The API will be exposed on `http://localhost:8000`. You can access the auto-generated Swagger documentation at `http://localhost:8000/docs`.

### Database Migrations
We use Alembic for structural database migrations. Migrations run manually to avoid unintended destructive auto-generation in production environments.

To apply migrations on the running container:
```bash
docker-compose exec backend alembic upgrade head
```