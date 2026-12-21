<!-- # Django Backend Starter Template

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

# ==========================================================
# Clerk
# ==========================================================
CLERK_SECRET_KEY=your-clerk-secret-key
CLERK_AUTHORIZED_PARTIES=http://localhost:3000,http://127.0.0.1:3000
ABSOLUTE_SESSION_LIFETIME_DAYS=30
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

# ==========================================================
# Clerk
# ==========================================================
CLERK_SECRET_KEY=your-clerk-secret-key
CLERK_AUTHORIZED_PARTIES=http://localhost:3000,http://127.0.0.1:3000
ABSOLUTE_SESSION_LIFETIME_DAYS=30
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

# API Documentation

## 1. Accounts

- **Name:** `accounts`

The `accounts` app authenticates users via a registered identity provider (`clerk` for production, or `test` for local mock testing), issues versioned JWT access and rotating refresh tokens (with a 30-day default absolute session lifetime), and manages authenticated customer profiles and saved addresses.

---

### 1.1. Authentication

- **Endpoint:** `/api/auth/`
- **Providers:** Clerk (`clerk`), Test mock (`test`)
- **HTTP Method:** `POST`
- **Authentication:** Public (`AllowAny`)

#### Request Data Format

**Headers:**

```http
Content-Type: application/json
```

**Request Body:**

```json
{
    "provider": "clerk",
    "token": "<clerk_session_token>"
}
```

#### Request Fields

| Field | Type | Required | Description |
|---|---|---|---|
| `provider` | String | Yes | Registered identity provider key (`clerk` or `test`, loaded dynamically from `PROVIDERS`). |
| `token` | String | Yes | Provider-issued session token (write-only, max length `8192`, whitespace preserved). |

#### Response

On successful authentication (`200 OK`), the backend returns the authenticated user's profile along with versioned backend JWT access and refresh tokens.

```json
{
    "profile": {
        "id": 1,
        "email": "test@example.com",
        "is_verified": true,
        "first_name": "Test",
        "last_name": "User",
        "phone_number": "",
        "profile_image": null,
        "created_at": "2026-12-17T12:00:00+06:00",
        "updated_at": "2026-12-17T12:00:00+06:00"
    },
    "access_token": "<access_token>",
    "refresh_token": "<refresh_token>"
}
```

#### Response Fields

| Field | Type | Description |
|---|---|---|
| `profile` | Object | Authenticated user's profile representation. |
| `profile.id` | Integer | Unique identifier of the profile. |
| `profile.email` | String \| null | Verified account email address, or `null` if unavailable/unverified. |
| `profile.is_verified` | Boolean | Indicates whether the user's identity email has been verified by the provider. |
| `profile.first_name` | String | User's first name. |
| `profile.last_name` | String | User's last name. |
| `profile.phone_number` | String | User's phone number. |
| `profile.profile_image` | String \| null | URL of the uploaded profile image, or `null` if not set. |
| `profile.created_at` | String | ISO 8601 timestamp when the profile was created. |
| `profile.updated_at` | String | ISO 8601 timestamp when the profile was last updated. |
| `access_token` | String | Versioned JWT access token. |
| `refresh_token` | String | Versioned JWT refresh token. |

#### Error Responses

- `400 Bad Request`: Invalid or missing `provider` / `token` fields.
- `401 Unauthorized`: Invalid or rejected provider session token (`ProviderAuthenticationError`).
- `409 Conflict`: Verified identity conflicts with an existing user account (`IdentityConflictError`).
- `503 Service Unavailable`: Missing provider configuration (`ProviderConfigurationError`) or provider verification service unreachable (`ProviderUnavailableError`).

#### Testing Instructions (`test` Mock Provider)

For local testing of `POST /api/auth/` without live Clerk session tokens, use the built-in `test` mock provider.

**How it works:**

- Registered under the `"test"` key in `accounts/core/registry.py` (`PROVIDERS`) and implemented by `TestProvider` in `accounts/core/providers/test.py`.
- `AuthSerializer` derives valid `provider` choices dynamically from `list(PROVIDERS.keys())`.
- `TestProvider.validate_token(token)` compares the supplied `token` against the hardcoded `EXPECTED_TOKEN = "test-token-123"`:
  - **Match:** returns a hardcoded `ProviderIdentity` (`provider_uid="user_mock_123test"`, `email="test@example.com"`, `email_verified=True`, `first_name="Test"`, `last_name="User"`), and `AuthService` creates/links the user and profile and returns JWT `access_token` and `refresh_token` (`200 OK`).
  - **Mismatch:** raises `ProviderAuthenticationError` (`401 Unauthorized`).

**Example test request:**

```json
{
    "provider": "test",
    "token": "test-token-123"
}
```

**How to delete and unregister the `test` provider cleanly:**

To remove the mock provider before production without breaking `/api/auth/` or `clerk`:

1. **Unregister in `accounts/core/registry.py`:** Remove `from accounts.core.providers.test import TestProvider` and remove `"test": TestProvider` from `PROVIDERS`. (`AuthSerializer` reads `PROVIDERS.keys()` dynamically, so `/api/auth/` automatically stops accepting `"test"` with `400 Bad Request` while `"clerk"` keeps working with no serializer or view changes.)
2. **Delete the provider file:** Remove `accounts/core/providers/test.py`.
3. **Remove its tests:**
   - Remove `TestProvider` import and `TestProviderTests` from `accounts/tests/test_providers.py`.
   - Remove `test_test_provider_authenticates_valid_token_and_rejects_invalid_token` from `accounts/tests/test_api.py`.
4. **Unregister in `graph.json`:** Remove `"providers/test.py"` from `apps.accounts.core.folder_structure.files` and `apps.accounts.core.files`, and remove `"test"` from `registry.py` and `purpose.endpoints.auth.input`.
5. **Clean up & verify:** Optionally delete any local test user (`provider_uid="user_mock_123test"`) from the database, then run `python manage.py check` and `python manage.py test accounts`.

---

### 1.2. Refresh Token

- **Endpoint:** `/api/auth/refresh/`
- **HTTP Method:** `POST`
- **Authentication:** Public (`AllowAny`)

#### Request Data Format

**Headers:**

```http
Content-Type: application/json
```

**Request Body:**

```json
{
    "refresh_token": "<refresh_token>"
}
```

#### Request Fields

| Field | Type | Required | Description |
|---|---|---|---|
| `refresh_token` | String | Yes | Active JWT refresh token used to issue a new rotated token pair (write-only, max length `8192`, whitespace preserved). |

#### Response

On successful token refresh (`200 OK`), the backend blacklists the previous refresh token, enforces `token_version` and `ABSOLUTE_SESSION_LIFETIME` (default 30 days from original `iat`), and returns a new access and rotated refresh token pair.

```json
{
    "access_token": "<new_access_token>",
    "refresh_token": "<new_refresh_token>"
}
```

#### Response Fields

| Field | Type | Description |
|---|---|---|
| `access_token` | String | New versioned JWT access token. |
| `refresh_token` | String | New rotated versioned JWT refresh token (with `exp` capped at the session's absolute expiration). |

#### Error Responses

- `400 Bad Request`: Missing or invalid `refresh_token` input.
- `401 Unauthorized`: Invalid, expired, reused, blacklisted, version-mismatched, or over-age refresh token (`InvalidRefreshToken`).

---

### 1.3. Logout All

- **Endpoint:** `/api/auth/logout-all/`
- **HTTP Method:** `POST`
- **Authentication:** Required (`IsAuthenticated`)

#### Request Data Format

**Headers:**

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Bearer access_token:** Valid JWT access token of the authenticated user.

**Request Body:**

No request body is required.

#### Response

On successful logout (`200 OK`), the backend increments the user's `token_version` (immediately invalidating existing access tokens) and blacklists all unexpired outstanding refresh tokens for the user.

```json
{
    "detail": "Logged out from all devices."
}
```

#### Response Fields

| Field | Type | Description |
|---|---|---|
| `detail` | String | Confirmation message (`"Logged out from all devices."`). |

---

### 1.4. Profile

- **Name:** `account-profile`

#### 1.4.1. Get Profile

- **Endpoint:** `/api/account/profile/`
- **HTTP Method:** `GET`
- **Authentication:** Required (`IsAuthenticated`)

This endpoint always returns the authenticated user's own profile. The profile update endpoint also rejects attempts to target another user's profile with `403 Forbidden`.

##### Request Data Format

**Headers:**

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Bearer access_token:** Valid JWT access token of the authenticated user.

**Request Body:**

No request body is required.

##### Response

On successful retrieval (`200 OK`), the backend returns the authenticated user's profile information.

```json
{
    "id": 1,
    "email": "test@example.com",
    "is_verified": true,
    "first_name": "Test",
    "last_name": "User",
    "phone_number": "+8801930282768",
    "profile_image": null,
    "created_at": "2026-12-17T12:00:00+06:00",
    "updated_at": "2026-12-17T12:05:00+06:00"
}
```

##### Response Fields

| Field | Type | Description |
|---|---|---|
| `id` | Integer | Unique identifier of the profile. |
| `email` | String \| null | User's email address (read-only). |
| `is_verified` | Boolean | Whether the user's email is verified (read-only). |
| `first_name` | String | User's first name. |
| `last_name` | String | User's last name. |
| `phone_number` | String | User's phone number in normalized E.164 format (or empty string `""` if unset). |
| `profile_image` | String \| null | URL of the user's profile image, or `null` if not set. |
| `created_at` | String | ISO 8601 timestamp when the profile was created. |
| `updated_at` | String | ISO 8601 timestamp when the profile was last updated. |

---

#### 1.4.2. Update Profile

- **Endpoint:** `/api/account/profile/`
- **HTTP Method:** `PATCH`
- **Authentication:** Required (`IsAuthenticated`)

##### Request Data Format

**Headers:**

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

> **Note:** `multipart/form-data` and `application/x-www-form-urlencoded` are also accepted (use `multipart/form-data` when uploading `profile_image`).

**Request Body:**

```json
{
    "first_name": "Updated",
    "last_name": "Customer",
    "phone_number": "01930282768"
}
```

##### Request Fields

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | String | No | Updated first name (max length `150`; synced to `User.first_name`). |
| `last_name` | String | No | Updated last name (max length `150`; synced to `User.last_name`). |
| `phone_number` | String | No | Updated phone number (max length `32`). Must be a valid international E.164 phone number (e.g., `+8801930282768`) or `""` to clear; arbitrary strings and non-phone characters are rejected (`400 Bad Request`). |
| `profile_image` | File \| null | No | Profile image file uploaded to `profiles/` (requires `multipart/form-data`). |

> Read-only fields (`id`, `email`, `is_verified`, `created_at`, `updated_at`) cannot be modified through this endpoint.

##### Response

On successful update (`200 OK`), returns the updated profile object.

```json
{
    "id": 1,
    "email": "test@example.com",
    "is_verified": true,
    "first_name": "Updated",
    "last_name": "Customer",
    "phone_number": "+8801930282768",
    "profile_image": null,
    "created_at": "2026-12-17T12:00:00+06:00",
    "updated_at": "2026-12-17T12:10:00+06:00"
}
```

##### Response Fields

Same fields as `1.4.1. Get Profile`.

---

### 1.5. Addresses

- **Name:** `account-address`

#### 1.5.1. List Addresses

- **Endpoint:** `/api/account/addresses/`
- **HTTP Method:** `GET`
- **Authentication:** Required (`IsAuthenticated`)

##### Request Data Format

**Headers:**

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**

No request body is required.

##### Response

On successful retrieval (`200 OK`), returns all saved addresses belonging to the authenticated user's profile, ordered by most recently updated (`-updated_at`, `-pk`).

```json
[
    {
        "id": 1,
        "label": "Home",
        "recipient_name": "Test User",
        "phone_number": "+8801930282768",
        "address_line1": "1 Main Street",
        "address_line2": "",
        "city": "Dhaka",
        "region": "",
        "postal_code": "1000",
        "country": "BD",
        "is_default_shipping": true,
        "is_default_billing": true,
        "created_at": "2026-12-17T12:00:00+06:00",
        "updated_at": "2026-12-17T12:00:00+06:00"
    }
]
```

##### Response Fields

| Field | Type | Description |
|---|---|---|
| `id` | Integer | Unique identifier of the address. |
| `label` | String | Address label (e.g., `"Home"`, `"Office"`). |
| `recipient_name` | String | Full name of the recipient. |
| `phone_number` | String | Contact phone number stored in normalized E.164 format (e.g., `+8801930282768`). |
| `address_line1` | String | Primary street address line. |
| `address_line2` | String | Secondary street address line (apartment, suite, etc.). |
| `city` | String | City name. |
| `region` | String | State, province, or region. |
| `postal_code` | String | Postal or ZIP code. |
| `country` | String | Two-letter uppercase ISO 3166-1 alpha-2 country code (e.g., `BD`, `US`). |
| `is_default_shipping` | Boolean | Whether this is the default shipping address for the profile. |
| `is_default_billing` | Boolean | Whether this is the default billing address for the profile. |
| `created_at` | String | ISO 8601 timestamp when the address was created. |
| `updated_at` | String | ISO 8601 timestamp when the address was last updated. |

---

#### 1.5.2. Create Address

- **Endpoint:** `/api/account/addresses/`
- **HTTP Method:** `POST`
- **Authentication:** Required (`IsAuthenticated`)

##### Request Data Format

**Headers:**

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**

```json
{
    "label": "Home",
    "recipient_name": "Test User",
    "phone_number": "+8801930282768",
    "address_line1": "1 Main Street",
    "address_line2": "Apt 4B",
    "city": "Dhaka",
    "region": "Dhaka",
    "postal_code": "1000",
    "country": "BD",
    "is_default_shipping": true,
    "is_default_billing": false
}
```

##### Request Fields

| Field | Type | Required | Description |
|---|---|---|---|
| `label` | String | Yes | Address label (max length `50`). |
| `recipient_name` | String | Yes | Recipient's full name (max length `150`). |
| `phone_number` | String | Yes | Contact phone number (max length `32`). Validated with `phonenumbers` as a real phone number matching `country` (accepts national format like `01930282768` for `BD` or E.164 like `+8801930282768`, rejects invalid strings or mismatched-country numbers, and normalizes to E.164). |
| `address_line1` | String | Yes | Primary street address (max length `255`). |
| `address_line2` | String | No | Secondary street address (max length `255`, optional). |
| `city` | String | Yes | Trimmed city name (max length `100`); must contain a letter and may contain letters, digits, spaces, and common address punctuation. |
| `region` | String | No | Optional state, province, or region (max length `100`); when non-blank, validated like `city`. |
| `postal_code` | String | Yes | Trimmed postal or ZIP code (max length `20`); format is validated for `country` (for example, Bangladesh `BD` requires four digits such as `1000`). |
| `country` | String | Yes | Uppercase, supported ISO 3166-1 alpha-2 country code (for example, `BD`); lowercase and unsupported codes are rejected. |
| `is_default_shipping` | Boolean | No | Set as default shipping address (default `false`; clears any previous default shipping address atomically). |
| `is_default_billing` | Boolean | No | Set as default billing address (default `false`; clears any previous default billing address atomically). |

Invalid city, region, postal code, or country values return `400 Bad Request`. The address is always assigned to the authenticated user's profile; clients cannot choose another profile.

##### Response

On successful creation (`201 Created`), returns the newly created address object.

```json
{
    "id": 1,
    "label": "Home",
    "recipient_name": "Test User",
    "phone_number": "+8801930282768",
    "address_line1": "1 Main Street",
    "address_line2": "Apt 4B",
    "city": "Dhaka",
    "region": "Dhaka",
    "postal_code": "1000",
    "country": "BD",
    "is_default_shipping": true,
    "is_default_billing": false,
    "created_at": "2026-12-17T12:00:00+06:00",
    "updated_at": "2026-12-17T12:00:00+06:00"
}
```

##### Response Fields

Same fields as `1.5.1. List Addresses`.

---

#### 1.5.3. Retrieve Address

- **Endpoint:** `/api/account/addresses/{id}/`
- **HTTP Method:** `GET`
- **Authentication:** Required (`IsAuthenticated`)

##### Request Data Format

**Headers:**

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**

No request body is required.

##### Response

On success (`200 OK`), returns the address object if it belongs to the authenticated user's profile. Attempting to retrieve another user's address raises the ownership exception and returns `403 Forbidden`.

```json
{
    "id": 1,
    "label": "Home",
    "recipient_name": "Test User",
    "phone_number": "+8801930282768",
    "address_line1": "1 Main Street",
    "address_line2": "Apt 4B",
    "city": "Dhaka",
    "region": "Dhaka",
    "postal_code": "1000",
    "country": "BD",
    "is_default_shipping": true,
    "is_default_billing": false,
    "created_at": "2026-12-17T12:00:00+06:00",
    "updated_at": "2026-12-17T12:00:00+06:00"
}
```

##### Response Fields

Same fields as `1.5.1. List Addresses`.

---

#### 1.5.4. Update Address

- **Endpoint:** `/api/account/addresses/{id}/`
- **HTTP Method:** `PATCH` (or `PUT` for full replacement)
- **Authentication:** Required (`IsAuthenticated`)

##### Request Data Format

**Headers:**

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**

```json
{
    "label": "Office",
    "is_default_shipping": true
}
```

##### Request Fields

Accepts any writable fields from `1.5.2. Create Address`. City, region, postal code, and country are validated on both create and partial update; postal code is checked against the resulting country. Updating either `phone_number` or `country` validates that the resulting phone number is a real number matching the resulting country (`400 Bad Request` on mismatch) and normalizes `phone_number` to E.164. If `is_default_shipping` or `is_default_billing` is set to `true`, any previous default flag on another address of the same profile is cleared atomically.

##### Response

On success (`200 OK`), returns the updated address object. Attempting to update an address owned by another user raises the ownership exception and returns `403 Forbidden`.

```json
{
    "id": 1,
    "label": "Office",
    "recipient_name": "Test User",
    "phone_number": "+8801930282768",
    "address_line1": "1 Main Street",
    "address_line2": "Apt 4B",
    "city": "Dhaka",
    "region": "Dhaka",
    "postal_code": "1000",
    "country": "BD",
    "is_default_shipping": true,
    "is_default_billing": false,
    "created_at": "2026-12-17T12:00:00+06:00",
    "updated_at": "2026-12-17T12:15:00+06:00"
}
```

##### Response Fields

Same fields as `1.5.1. List Addresses`.

---

#### 1.5.5. Delete Address

- **Endpoint:** `/api/account/addresses/{id}/`
- **HTTP Method:** `DELETE`
- **Authentication:** Required (`IsAuthenticated`)

##### Request Data Format

**Headers:**

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**

No request body is required.

##### Response

On success (`204 No Content`), deletes the owned address and returns an empty body. Attempting to delete an address owned by another user raises the ownership exception and returns `403 Forbidden`.

---

# Admin Dashboard

The `accounts` app registers its models with Django's admin site using **Django Unfold** for an improved admin interface. The admin is available at `/admin/`.

---

### Registered Models

| Model | Admin Class | Notes |
|---|---|---|
| `User` | `CustomUserAdmin` | Extends `DjangoUserAdmin` + Unfold `ModelAdmin` |
| `Profile` | `ProfileAdmin` | Extends Unfold `ModelAdmin` |
| `Group` | `CustomGroupAdmin` | Default `Group` admin re-registered with Unfold styling |
| `Address` | *(not registered standalone)* | Viewable only as an inline on `Profile` |

---

### User Admin

**List display:** `email`, `first_name`, `last_name`, `is_verified`, `is_staff`, `is_active`
**Ordering:** `email`
**Search fields:** `email`, `provider_uid`, `first_name`, `last_name`

**Edit fieldsets:**

| Section | Fields |
|---|---|
| Account | `email`, `password` |
| Personal info | `first_name`, `last_name` |
| Permissions | `is_active`, `is_staff`, `is_superuser`, `is_verified`, `groups`, `user_permissions` |
| Provider identity | `provider_uid`, `token_version` |
| Important dates | `last_login`, `date_joined` |
| Record timestamps | `created_at`, `updated_at` |

**Add fields:** `email`, `password1`, `password2`, `is_staff`, `is_superuser`

**Read-only fields:** `created_at`, `updated_at`, `token_version`

**Custom forms:**

- `CustomUserChangeForm` — extends Unfold's `UserChangeForm`, exposes all `User` fields.
- `CustomUserCreationForm` — extends Unfold's `UserCreationForm`, only asks for `email` (password is set via `password1`/`password2`).
- `AdminPasswordChangeForm` — Unfold's password-change form, wired via `change_password_form`.

**What you can do:**

- Search users by email, provider UID, or name.
- Edit personal info (`first_name`, `last_name`).
- Toggle `is_active`, `is_staff`, `is_superuser`, and `is_verified`.
- Assign groups and user permissions.
- Change user passwords.
- Inspect `provider_uid`, `token_version`, and timestamps (all read-only where applicable).

---

### Group Admin

Re-registers Django's built-in `Group` admin with Unfold's `ModelAdmin` mixin so the default Group admin uses the Unfold UI. No custom behavior beyond the base `GroupAdmin`.

---

### Profile Admin

**List display:** `user`, `first_name`, `last_name`, `phone_number`
**Search fields:** `user__email`, `first_name`, `last_name`, `phone_number`
**Read-only fields:** `created_at`, `updated_at`
**Inline:** `AddressInline` (read-only)

**What you can do:**

- Browse profiles by user email, name, or phone number.
- Edit `first_name`, `last_name`, and `phone_number`.
- View the profile's addresses inline (read-only).

---

### Address Inline (on Profile)

`AddressInline` is a `TabularInline` with `extra = 0`. It is intentionally locked down:

- `has_add_permission` → `False`
- `has_change_permission` → `False`
- `has_delete_permission` → `False`
- `can_delete = False`
- `show_change_link = False`
- `readonly_fields = ("created_at", "updated_at")`

Addresses are **view-only** inside the Profile admin. There is no standalone `Address` admin registration, so addresses cannot currently be created, edited, or deleted from the admin UI.

---

### Notes

- `token_version` is read-only in admin — it is managed by `JwtService` (incremented on logout-all).
- `is_verified` and `provider_uid` are editable in admin; confirm this is intended since both are normally provider-driven.
- No `list_filter` or `date_hierarchy` is configured on any admin; filters on `is_verified`, `is_staff`, `is_active` (User) and `user` (Profile) could be added if needed.
- `Address` has no standalone admin — registering an `AddressAdmin` or relaxing the inline permissions would enable address management from the admin.

---

# License

Any use of this code is prohibited without permission.






 -->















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

## Documentation

| Document | Description |
|---|---|
| [Getting Started](docs/getting-started.md) | Requirements, installation, environment configuration, and running the project. |
| [API Documentation](docs/api.md) | API endpoints, authentication, request formats, responses, and errors. |
| [Admin Documentation](docs/admin.md) | Admin dashboard, registered models, and management options. |

## License

See the [LICENSE](LICENSE) file for license information.

