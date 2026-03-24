# TerraEnergy Intelligence Hub - Technical Test

This repository contains the solution for the TerraEnergy Senior Developer technical test. It is a microservices-based application designed to scrape public blog data, generate insights using Artificial Intelligence, and serve the data through a cached proxy layer to a React frontend.

## Architecture Overview

The system is structured as a monorepo containing three main applications, supported by PostgreSQL and Redis.

1. **`backend-python`**: The core data engine (FastAPI, SQLAlchemy, BeautifulSoup, OpenAI). Responsible for scraping data from the TerraEnergy blog, generating AI insights, and persisting data in PostgreSQL.
2. **`proxy-laravel`**: A Backend-for-Frontend (BFF) built with Laravel 11. It consumes the Python API and implements a 5-minute Redis caching layer to optimize data delivery to the frontend.
3. **`frontend-react`**: The user interface built with React, Vite, and Tailwind CSS. It allows users to view articles, trigger the scraping process, and search through the results.

### Detailed Documentation
For deep dives into the architecture, data flows, and specific technical decisions for each application, please refer to the `docs/` folder:
- [Backend Python Architecture](./docs/backend-python.md)
- [Laravel Proxy Architecture](./docs/proxy-laravel.md)
- [Frontend React Architecture](./docs/frontend-react.md)

---

## Deployment & Execution

The entire stack is orchestrated using Docker Compose for a frictionless developer experience. 

### Prerequisites
- Docker and Docker Compose installed on your machine.
- An OpenAI API Key (A dummy key is provided by default for structural testing, but actual AI generation requires a valid key).

### Step-by-step Setup

**1. Clone the repository and navigate to it:**
```bash
# Assuming you have already unzipped/cloned the provided source code
cd terraenergy
```

**2. Configure Environment Variables:**
The `.env.example` files have already been mapped in the `docker-compose.yml`, but if you want real OpenAI insights, you must edit the Python environment file:
```bash
# Edit backend-python/.env and add your real OPENAI_API_KEY
cp backend-python/.env.example backend-python/.env
```

**3. Build and Start the Containers:**
Run the following command from the root directory to build the images and start all 5 services (`db`, `redis`, `backend`, `proxy`, `frontend`):
```bash
docker-compose up -d --build
```

**4. Install Laravel Dependencies:**
Since the Laravel source code is mounted dynamically, you need to install its Composer dependencies inside the running container:
```bash
docker-compose exec proxy composer install
```

**5. Run Database Migrations (Python):**
Create the necessary tables in the PostgreSQL database using Alembic:
```bash
docker-compose exec backend alembic upgrade head
```

---

## Accessing the Applications

Once everything is up and running, you can access the different layers of the stack at the following URLs:

- **Frontend (React UI)**: [http://localhost:5173](http://localhost:5173)
  - *Use this to interact with the application, view articles, and trigger the scraper.*
- **Laravel Proxy API**: [http://localhost:8001/api/articles](http://localhost:8001/api/articles)
  - *The cached endpoints consumed by the frontend.*
- **Python Backend Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
  - *Interactive documentation for the core scraping and AI microservice.*

## Technical Decisions & Considerations
- **Python**: FastAPI was chosen over Flask/Django for its native async support, speed, and automatic OpenAPI documentation. Alembic migrations are explicitly defined (not auto-generated) adhering to strict database safety rules.
- **Laravel**: Built as a minimal "API-only" application in Laravel 11, relying on Redis for robust, high-performance caching.
- **React**: Vite is used for an ultra-fast development server. Tailwind CSS is used to provide a clean UI without the overhead of heavy component libraries.

## Stopping the environment
To stop all containers and preserve data:
```bash
docker-compose stop
```

To tear down the containers and delete the database volume (data loss):
```bash
docker-compose down -v
```