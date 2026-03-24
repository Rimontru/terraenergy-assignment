# Laravel Proxy - Architecture & Data Flow

## Overview
The `proxy-laravel` application is a lightweight Backend-for-Frontend (BFF) built with Laravel 11. Its primary responsibilities are acting as an intermediary between the React Frontend and the Python Backend, controlling API traffic, and providing a robust caching layer using Redis to reduce load on the main Python service.

## Architecture

This application employs a simplified, API-only Laravel 11 architecture, intentionally stripping away unnecessary components like Views or Blade templates.

1. **Routing (`routes/api.php`)**: Exposes two main endpoints to the frontend (`/articles` and `/scrape`), bypassing CSRF constraints for frictionless API interactions.
2. **Controllers (`app/Http/Controllers/ArticleController.php`)**: Acts as the traffic controller. It determines whether to serve data from the cache or to request fresh data from the Python API.
3. **Services (`app/Services/PythonApiService.php`)**: Encapsulates all external HTTP requests made to the Python microservice using Laravel's `Http` facade. It handles timeouts, error logging, and payload formatting.
4. **Caching Layer (Redis)**: Integrated via Laravel's Cache facade (`Cache::remember`), it automatically stores successful responses from the Python backend for 5 minutes. 

## Data Flow (Flowchart)

The following diagram illustrates the flow of data when a user requests the article list. It highlights the caching mechanism which is central to this service:

```mermaid
graph TD
    Frontend[React Frontend] -->|GET /api/articles| API[Laravel API Route]
    
    subgraph proxy-laravel [Laravel Proxy]
        API --> Controller[ArticleController]
        
        Controller -->|1. Request Data| CacheCheck{Cache contains data?}
        
        CacheCheck -->|Yes: Cache Hit| RedisStore[(Redis Cache)]
        RedisStore -->|Return Cached Data| Controller
        
        CacheCheck -->|No: Cache Miss| PythonService[PythonApiService]
        PythonService -->|2. HTTP Request| ExternalBackend[Python Backend :8000]
        ExternalBackend -->|3. JSON Response| PythonService
        
        PythonService -->|4. Save to Cache| RedisStore
        PythonService -->|Return Fresh Data| Controller
    end
    
    Controller -->|JSON Response| Frontend
```

*Note: For the `POST /scrape` endpoint, the flow bypasses the cache retrieval, directly triggers the Python scraper via `PythonApiService`, and immediately flushes the Redis cache to ensure the next `GET` request retrieves the newly scraped data.*

## Deployment

The Laravel proxy is fully dockerized to ensure a seamless developer experience alongside the rest of the stack.

### Prerequisites
- Docker & Docker Compose
- The `redis` and `backend` (Python) containers must be running, as the proxy depends on them.

### Local Execution (Docker)
1. The service is defined in `docker-compose.yml` as `proxy`.
2. It builds from a custom `Dockerfile` based on `php:8.2-cli` with the Redis PHP extension installed.
3. For simplicity in this development test, the container utilizes PHP's built-in server (`php artisan serve`).

**Command to start:**
```bash
# Run from the root directory
docker-compose up -d proxy
```

The Proxy API will be exposed on `http://localhost:8001`.

### Managing Dependencies
Because the source code is mounted as a volume, you need to install Composer dependencies once the container is created:

```bash
docker-compose exec proxy composer install
```