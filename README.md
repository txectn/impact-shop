# Django Backend Starter Template

A reusable Django REST Framework backend starter template designed to serve as the foundation for multiple website projects.

It provides a consistent project structure, reusable configurations, and standardized development guidelines to make backend development easier to understand, maintain, and extend.

## Features

- **Reusable Architecture:** A common foundation for different website backends.
- **Modular Settings:** Organized Django configuration with separate settings modules.
- **REST API:** Preconfigured Django REST Framework.
- **JWT Authentication:** SimpleJWT integration with access and refresh tokens.
- **Token Security:** Refresh-token rotation, blacklisting, and password-change token revocation.
- **Database:** Environment-based PostgreSQL configuration.
- **Caching:** Redis integration for application caching.
- **Background Tasks:** Celery integration with Redis as the message broker.
- **Admin Dashboard:** Django Unfold integration for an improved admin interface.
- **Static Files:** WhiteNoise integration for static file serving.
- **File Management:** Automatic cleanup of files associated with deleted or replaced model instances using `django-cleanup`.
- **CORS and CSRF:** Environment-based cross-origin and CSRF configuration.
- **AI Development Guidelines:** Instructions for AI assistants to follow established project patterns and conventions.

---

# Getting Started

## 1. Requirements

Before getting started, make sure you have the following installed:

| Requirement | Purpose |
|---|---|
| Python 3.12+ | Backend development |
| pip | Python package installation |
| PostgreSQL | Primary database |
| Redis or Memurai | Caching and Celery message broker |
| Git | Version control |
| Docker Desktop (optional) | Running the entire application in containers |

Make sure your installed Python version is supported by the project's dependencies.

## 2. Installation

### Clone the repository

```bash
git clone https://github.com/txectn/starter-backend.git
```

Navigate into the project directory:

```bash
cd starter-backend
```

### Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Install dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## 3. Setup

Choose one of the following setup methods.

- **Option 1 — Traditional Setup:** Install PostgreSQL and Redis/Memurai separately, then run Django and Celery locally.
- **Option 2 — Full Docker Setup:** Run the complete application stack using Docker Compose.

---

# Option 1: Traditional Setup

In this approach, PostgreSQL and Redis run as separately installed services on your operating system. Django, Celery Worker, and Celery Beat run as local Python processes.

For Windows, Memurai can be used as a Redis-compatible server.

**Note:** If you need help with any of the following setup steps, you can use an AI assistant for guidance. Follow an instruction-based approach: ask for explanations and step-by-step instructions, understand each step, and perform the setup yourself rather than asking AI to make changes automatically.

## 1. Install PostgreSQL

Install PostgreSQL on your operating system.

Make sure its service is running.

Create a database using pgAdmin or the PostgreSQL command-line utility.

Connect to PostgreSQL:

```powershell
psql -U postgres
```

Create a database:

```sql
CREATE DATABASE starter_db;
```

Exit PostgreSQL:

```sql
\q
```

Remember your PostgreSQL username, password, and database name.

## 2. Install Redis

Install Redis on your operating system.

For Windows, you can use [Memurai](https://www.memurai.com/) as a Redis-compatible server.

Make sure the Redis or Memurai service is running.

The default connection address is:

```text
127.0.0.1:6379
```

Check whether the service is reachable:

```powershell
Test-NetConnection 127.0.0.1 -Port 6379
```

If you have a compatible Redis CLI installed, test the connection:

```powershell
redis-cli ping
```

Expected response:

```text
PONG
```

## 3. Configure Environment Variables

Create a `.env` file in the project root directory.

You can use the provided `.env.example` file as a starting point.

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Configure the environment variables for your local services:

```env
# ==========================================================
# Environment
# ==========================================================
ENV=development

# ==========================================================
# Django
# ==========================================================
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# ==========================================================
# Database
# ==========================================================
DATABASE_URL=postgresql://postgres:your-password@127.0.0.1:5432/starter_db

# ==========================================================
# Redis
# ==========================================================
CELERY_BROKER_URL=redis://127.0.0.1:6379/0
REDIS_CACHE_URL=redis://127.0.0.1:6379/1

# ==========================================================
# CORS
# ==========================================================
CORS_ALLOWED_ORIGINS=http://localhost:3000
CORS_ALLOW_CREDENTIALS=True

# ==========================================================
# CSRF
# ==========================================================
CSRF_TRUSTED_ORIGINS=http://localhost:3000

# ==========================================================
# JWT
# ==========================================================
JWT_SIGNING_KEY=your-separate-jwt-signing-key

ACCESS_TOKEN_LIFETIME_MINUTES=15
REFRESH_TOKEN_LIFETIME_DAYS=7

ROTATE_REFRESH_TOKENS=True
BLACKLIST_AFTER_ROTATION=True
CHECK_REVOKE_TOKEN=True

AUTH_HEADER_TYPES=Bearer
```

Replace the example values with your actual configuration.

**Security considerations:**

- Generate a strong, unique Django `SECRET_KEY`.
- Generate a separate strong JWT signing key.
- Never commit your `.env` file to version control.
- Set `DEBUG=False` and configure production security before deployment.
- Configure CORS and CSRF origins according to your frontend.

## 4. Run Database Migrations

Make sure PostgreSQL and Redis are running.

Run:

```powershell
python manage.py makemigrations
python manage.py migrate
```

## 5. Create a Superuser

```powershell
python manage.py createsuperuser
```

## 6. Start Django

```powershell
python manage.py runserver
```

The backend will be available at:

```text
http://127.0.0.1:8000/
```

## 7. Start Celery Worker

Open another terminal, activate the virtual environment, and run:

```powershell
celery -A config worker -l INFO --pool=solo
```

The worker retrieves background tasks from Redis and executes them.

The `--pool=solo` option is useful for local Windows development.

## 8. Start Celery Beat

Open another terminal, activate the virtual environment, and run:

```powershell
celery -A config beat -l INFO
```

Celery Beat schedules recurring tasks according to the project's `CELERY_BEAT_SCHEDULE` configuration.

**Important:** Celery Worker and Celery Beat are separate processes. Both must be running for scheduled background tasks to execute.

## 9. JWT Token Maintenance

The SimpleJWT blacklist application stores outstanding and blacklisted refresh tokens in PostgreSQL.

Remove expired token records using:

```powershell
python manage.py flushexpiredtokens
```

For production environments, schedule this command to run daily.

---

# Option 2: Full Docker Setup

In this approach, Docker manages the entire application stack.

You do not need to install PostgreSQL, Redis, or Memurai separately on your operating system.

Docker Compose manages:

- PostgreSQL database
- Redis server
- Django application
- Celery Worker
- Celery Beat

You only need Docker Desktop installed and running.

**Note:** If you need help with any of the following setup steps, you can use an AI assistant for guidance. Follow an instruction-based approach: ask for explanations and step-by-step instructions, understand each step, and perform the setup yourself rather than asking AI to make changes automatically.

## 1. Create Dockerfile

Create a `Dockerfile` in the project root directory:

```dockerfile
FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

This Dockerfile creates the Python environment, installs project dependencies, copies the application files, and starts Django using Gunicorn.

## 2. Create .dockerignore

Create a `.dockerignore` file in the project root directory:

```text
venv/
.venv/
env/

__pycache__/
*.py[cod]

.git/
.gitignore

.env
.env.*

.pytest_cache/
.mypy_cache/

staticfiles/
media/
logs/

*.log
```

This prevents unnecessary local files and environment secrets from being copied into the Docker image.

## 3. Create compose.yaml

Create a `compose.yaml` file in the project root directory:

```yaml
services:

  # PostgreSQL database
  postgres:
    image: postgres:17
    restart: unless-stopped
    environment:
      POSTGRES_DB: starter_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d starter_db"]
      interval: 5s
      timeout: 5s
      retries: 5

  # Redis server
  redis:
    image: redis:7.4-alpine
    restart: unless-stopped
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5

  # Django application
  web:
    build: .
    restart: unless-stopped
    command: >
      sh -c "python manage.py makemigrations && python manage.py migrate &&
             gunicorn config.wsgi:application --bind 0.0.0.0:8000"
    env_file:
      - .env
    ports:
      - "8000:8000"
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

  # Celery worker
  celery_worker:
    build: .
    restart: unless-stopped
    command: celery -A config worker -l INFO
    env_file:
      - .env
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

  # Celery Beat
  celery_beat:
    build: .
    restart: unless-stopped
    command: celery -A config beat -l INFO
    env_file:
      - .env
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

volumes:
  postgres_data:
  redis_data:
```

**How Docker networking works:**

Docker Compose automatically creates a network for the services.

Each service can communicate with another using its service name.

For example:

- Django connects to PostgreSQL using `postgres`.
- Django connects to Redis using `redis`.
- Celery Worker connects to Redis using `redis`.

You do not need to expose PostgreSQL or Redis ports to your host machine unless you want to access them externally for development or administration.

## 4. Configure Environment Variables

Create a separate `.env` file for the Docker setup.

You can start with `.env.example`:

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Configure it for Docker networking:

```env
# ==========================================================
# Environment
# ==========================================================
ENV=development

# ==========================================================
# Django
# ==========================================================
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,web

# ==========================================================
# PostgreSQL
# ==========================================================
POSTGRES_PASSWORD=change-this-password

DATABASE_URL=postgresql://postgres:change-this-password@postgres:5432/starter_db

# ==========================================================
# Redis
# ==========================================================
CELERY_BROKER_URL=redis://redis:6379/0
REDIS_CACHE_URL=redis://redis:6379/1

# ==========================================================
# CORS
# ==========================================================
CORS_ALLOWED_ORIGINS=http://localhost:3000
CORS_ALLOW_CREDENTIALS=True

# ==========================================================
# CSRF
# ==========================================================
CSRF_TRUSTED_ORIGINS=http://localhost:3000

# ==========================================================
# JWT
# ==========================================================
JWT_SIGNING_KEY=your-separate-jwt-signing-key

ACCESS_TOKEN_LIFETIME_MINUTES=15
REFRESH_TOKEN_LIFETIME_DAYS=7

ROTATE_REFRESH_TOKENS=True
BLACKLIST_AFTER_ROTATION=True
CHECK_REVOKE_TOKEN=True

AUTH_HEADER_TYPES=Bearer
```

Make sure `POSTGRES_PASSWORD` and the password inside `DATABASE_URL` are identical.

The PostgreSQL and Redis hostnames must remain `postgres` and `redis` because these are the Docker Compose service names.

## 5. Build and Start All Services

Run:

```powershell
docker compose up -d --build
```

Docker will build the Django image and start all five services.

Check their status:

```powershell
docker compose ps
```

View all service logs:

```powershell
docker compose logs -f
```

The backend will be available at:

```text
http://localhost:8000/
```

## 6. Create a Superuser

```powershell
docker compose exec web python manage.py createsuperuser
```

## 7. Monitor Celery

View Celery Worker logs:

```powershell
docker compose logs -f celery_worker
```

View Celery Beat logs:

```powershell
docker compose logs -f celery_beat
```

## 8. JWT Token Maintenance

Remove expired SimpleJWT token records:

```powershell
docker compose exec web python manage.py flushexpiredtokens
```

For production environments, schedule this command to run daily.

## 9. Stop All Services

Stop and remove the containers:

```powershell
docker compose down
```

The PostgreSQL and Redis data remain stored in their Docker volumes.

To remove the containers and all associated persistent volumes:

```powershell
docker compose down -v
```

**Warning:** The `-v` option permanently deletes the PostgreSQL and Redis data stored in those volumes.

---

## AI Development Guidelines

This repository includes documentation to guide AI assistants in understanding and following the project's established architecture, coding conventions, and development workflow.

The goal is to maintain consistency across implementations so developers can easily understand, maintain, and extend the codebase.

### Core Principles

- **Follow Existing Architecture:** AI assistants should follow the project's established structure and conventions.
- **Use Official Documentation:** Prefer official Django and third-party package documentation when implementing features.
- **Avoid Unnecessary Dependencies:** Do not introduce additional packages without approval.
- **Explain Architectural Decisions:** Explain non-obvious logic and architectural choices before implementing them.
- **Maintain Consistency:** Reuse existing patterns instead of introducing unfamiliar approaches.
- **Request Approval:** Get approval before making significant structural changes or introducing new technologies.

Detailed AI development guidelines and workflows will be documented here.

## Accounts and Authentication

The `accounts` application uses Clerk session tokens to create or retrieve
customer accounts. The backend issues its own access and rotating refresh JWTs;
both carry a token version so logout-all immediately invalidates existing
sessions. Refresh sessions have a 30-day absolute lifetime by default, even
when the refresh token is rotated.

Customer data is stored in a one-to-one profile with first and last name, phone
number, and an uploaded profile image. Customers can keep multiple saved
addresses, with at most one default shipping and one default billing address.
Profile and address endpoints are scoped to the authenticated customer.

Configure `CLERK_SECRET_KEY` and `CLERK_AUTHORIZED_PARTIES` in `.env` using
values from your Clerk Dashboard and frontend origins. The API accepts only
Clerk session tokens. To automatically seed profile names or link accounts by
email, configure the Clerk session token template to include `first_name`,
`last_name`, `email`, and `email_verified` claims. Email-based linking is
allowed only when the verified-email claim is `true`. If these optional claims
are absent, customers can fill in their profile through the profile endpoint.

### Accounts API

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/auth/` | Exchange a Clerk session token for profile and backend JWTs |
| POST | `/api/auth/refresh/` | Rotate a refresh token |
| POST | `/api/auth/logout-all/` | Revoke all sessions for the authenticated customer |
| GET, PATCH | `/api/account/profile/` | Read or update the authenticated customer's profile |
| GET, POST | `/api/account/addresses/` | List or save addresses |
| GET, PATCH, DELETE | `/api/account/addresses/{id}/` | Read, update, or remove an owned address |

Send authentication input as JSON:

```json
{
  "provider": "clerk",
  "token": "<Clerk session token>"
}
```

Address country values use uppercase two-letter ISO 3166-1 codes (for example,
`US`).

---

## License

License information has not yet been specified.