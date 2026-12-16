 <div align="center">

# Scalable URL Shortener & Analytics Platform

**Backend Engineering · REST API Design · Distributed Caching · URL Analytics · Dockerized Deployment**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/Redis-Caching-DC382D?logo=redis&logoColor=white)](https://redis.io/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![Pytest](https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org/)

*A containerized backend platform for generating short URLs, handling redirects, caching URL mappings, and tracking click analytics.*

</div>

---

## Project Overview

This project implements a URL shortening service using FastAPI, PostgreSQL, and Redis. It provides RESTful APIs for creating short URLs, resolving redirects, retrieving click analytics, and deleting URL mappings.

The platform combines persistent database storage with Redis caching to reduce repeated database lookups during URL redirection. It also incorporates secure random short-code generation, custom aliases, request validation, automated testing, and Docker-based deployment.

The project demonstrates practical backend engineering concepts, including API development, database integration, caching strategies, data consistency, and containerized service orchestration.

## Architecture

```text
                 Client
                   |
                   v
            FastAPI Application
                   |
                   v
               Redis Cache
                   |
              Cache Miss
                   |
                   v
               PostgreSQL
                   |
                   v
          URL Mapping & Analytics
```

**Core Components**

- **FastAPI:** Handles URL creation, redirection, analytics, deletion, and request validation.
- **PostgreSQL:** Provides persistent storage for URL mappings and click counts.
- **Redis:** Caches code-to-URL mappings to accelerate repeated lookups.
- **In-Process TTL Cache:** Provides a local fallback when Redis is unavailable.
- **Docker Compose:** Orchestrates the API, Redis, and PostgreSQL services.

## Key Features

- **Short URL Generation:** Generates random short codes using Python's `secrets` module.
- **Custom Aliases:** Supports user-defined aliases for shortened URLs.
- **URL Redirection:** Resolves short codes and redirects users to their original destinations.
- **Click Analytics:** Tracks URL click counts and provides analytics endpoints.
- **Redis Caching:** Reduces repeated database lookups through cached URL mappings.
- **Persistent Storage:** Stores URL mappings and analytics data in PostgreSQL.
- **URL Management:** Supports retrieving analytics and deleting URL mappings.
- **Input Validation:** Validates incoming API requests.
- **Containerized Deployment:** Runs application services through Docker Compose.
- **Automated Testing:** Includes API tests using SQLite and Pytest.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Database | PostgreSQL |
| Caching | Redis |
| Local Cache | In-Process TTL Cache |
| ORM / Data Layer | SQLAlchemy |
| Containerization | Docker, Docker Compose |
| Testing | Pytest, SQLite |
| API Documentation | Swagger UI, OpenAPI |
| Version Control | Git, GitHub |

## Getting Started

### Prerequisites

- Python 3.10+
- Docker Desktop
- Docker Compose
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Rahul29999/Scalable-URL-Shortener-Analytics-Platform.git

cd Scalable-URL-Shortener-Analytics-Platform
```

### 2. Configure Environment Variables

Create your environment file using the provided example:

```bash
Copy-Item .env.example .env
```

Configure the required environment variables according to your local setup.

### 3. Start the Application

```bash
docker compose up --build
```

Docker Compose starts the API, Redis, and PostgreSQL services.

### 4. Access API Documentation

Open the interactive Swagger documentation:

**http://localhost:8001/docs**

## API Usage

### 1. Create a Short URL

**Endpoint:** `POST /api/urls`

```bash
curl -X POST http://localhost:8001/api/urls \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/",
    "custom_alias": "myportfolio"
  }'
```

Creates a shortened URL using the supplied original URL and custom alias.

### 2. Redirect to Original URL

**Endpoint:** `GET /{code}`

Visit:

```text
http://localhost:8001/myportfolio
```

The application resolves the short code and redirects to the original URL.

### 3. Retrieve URL Analytics

**Endpoint:** `GET /api/urls/{code}`

```bash
curl http://localhost:8001/api/urls/myportfolio
```

Retrieves the stored URL information and click analytics.

### 4. Delete a Short URL

**Endpoint:** `DELETE /api/urls/{code}`

```bash
curl -X DELETE http://localhost:8001/api/urls/myportfolio
```

Deletes the corresponding short URL mapping.

## Running Tests

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Execute the test suite:

```bash
pytest -q
```

The API tests use SQLite and do not require Redis or PostgreSQL to be running.

## Engineering Notes & Design Decisions

- **Collision Resistance:** Random short codes are generated using Python's `secrets` module. Database uniqueness constraints provide the final collision guard. Production implementations should retry when generated codes collide.
- **Caching Strategy:** Redis acts as the shared cache for URL mappings. An in-process TTL cache is available as a fallback for development and testing.
- **Analytics Processing:** Click counts are updated synchronously to keep the implementation straightforward. For high-traffic workloads, click events can be moved to a durable queue and aggregated asynchronously.
- **Cache Consistency:** The in-process cache is local to each application process and is not shared across instances. Redis provides the shared caching layer when available.
- **Production Considerations:** Additional capabilities such as authentication, authorization, abuse prevention, URL safety checks, database migrations, retention policies, and distributed rate limiting would be required for a production deployment.

## Future Improvements

- Asynchronous click-event processing.
- Distributed rate limiting.
- Authentication and role-based access control.
- Advanced analytics and reporting.
- Database migration management.
- Monitoring, logging, and observability.
- High-availability Redis and PostgreSQL configurations.

---

<div align="center">

**Built with Python, FastAPI, PostgreSQL, Redis & Docker**

</div>
