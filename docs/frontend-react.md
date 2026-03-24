# Frontend React - Architecture & Components

## Overview
The `frontend-react` application serves as the user interface for the TerraEnergy Intelligence Hub. Built with React, initialized via Vite, and styled with Tailwind CSS, it provides a clean, responsive, and intuitive way to interact with the underlying scraping and AI generation services.

## Architecture

The frontend follows a classic Single Page Application (SPA) architecture, focusing on component reusability and clear separation of concerns between UI rendering and API interactions.

1. **State Management**: Uses React's built-in hooks (`useState`, `useEffect`) within the main container component to manage application state (loading states, errors, article data).
2. **API Layer (`src/services/api.js`)**: Encapsulates all network requests using `axios`. This decouples the components from the HTTP implementation details and centralizes the configuration of base URLs pointing to the Laravel Proxy.
3. **Styling**: Utilizes Tailwind CSS utility classes directly within JSX. This allows for rapid UI development without writing custom CSS files, maintaining a consistent design language.

## Components Structure (Flowchart)

The component tree is intentionally kept shallow for this technical assignment to favor clarity over premature optimization.

```mermaid
graph TD
    App[App.jsx <br/> State Manager & Container] --> Header[Header UI]
    Header --> SearchForm[Search Form]
    Header --> ScrapeBtn[Trigger Scrape Button]
    
    App --> ApiService[api.js <br/> Axios Service]
    ApiService <-->|HTTP Requests| LaravelProxy[Laravel BFF API]
    
    App --> StateCheck{State Evaluation}
    StateCheck -->|loading: true| Loader[Loading Skeleton]
    StateCheck -->|error: true| ErrorMsg[Error Alert Banner]
    StateCheck -->|articles: []| EmptyState[Empty State View]
    StateCheck -->|articles: data| Grid[CSS Grid Container]
    
    Grid --> Card1[ArticleCard]
    Grid --> Card2[ArticleCard]
    Grid --> CardN[ArticleCard]
    
    subgraph ArticleCard [ArticleCard.jsx]
        Title[Title & Date]
        Summary[Truncated Summary]
        Insight[AI Insight Badge]
    end
```

## Deployment

The React application is integrated into the project's root `docker-compose.yml` to enable seamless development alongside the backend services.

### Prerequisites
- Docker & Docker Compose
- The `proxy` container must be running, as the frontend relies on its API.

### Local Execution (Docker)
1. The service is defined in `docker-compose.yml` as `frontend`.
2. It uses a `node:20-alpine` Dockerfile.
3. The Vite development server runs inside the container and is mapped to port `5173` on the host machine.
4. Hot Module Replacement (HMR) is enabled by mapping the local `./frontend-react` directory to the container.

**Command to start:**
```bash
# Run from the root directory
docker-compose up -d frontend
```

The application will be accessible in your browser at `http://localhost:5173`.

### Dependency Installation
The Docker configuration is set up to automatically run `npm install` before starting the Vite server (`npm run dev -- --host`). If you need to manually install new packages:

```bash
docker-compose exec frontend npm install <package-name>
```