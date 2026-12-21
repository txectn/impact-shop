# Getting Started

This guide explains the requirements, installation process, and setup options for running the Django Backend Starter Template locally.

## 1. Requirements

Keep your existing requirements table here:

- Python 3.12+
- pip
- PostgreSQL
- Redis or Memurai
- Git
- Docker Desktop (optional)

## 2. Installation

### Clone the repository

Keep your existing Git clone command and project directory instructions here.

### Create a virtual environment

Keep your existing virtual environment creation and activation instructions for Windows, Linux, and macOS here.

### Install dependencies

Keep your existing pip upgrade and requirements installation commands here.

## 3. Setup

Choose one of the following setup methods:

- **Option 1 — Traditional Setup:** Install PostgreSQL and Redis/Memurai separately, then run Django and Celery locally.
- **Option 2 — Full Docker Setup:** Run the complete application stack using Docker Compose.

---

## Option 1: Traditional Setup

Move your existing traditional setup instructions here:

1. Install PostgreSQL.
2. Install Redis or Memurai.
3. Configure environment variables.
4. Run database migrations.
5. Create a superuser.
6. Start Django.
7. Start Celery Worker.
8. Start Celery Beat.
9. JWT Token Maintenance.

---

## Option 2: Full Docker Setup

Move your existing Docker setup instructions here:

1. Create Dockerfile.
2. Create `.dockerignore`.
3. Create `compose.yaml`.
4. Configure environment variables.
5. Build and start all services.
6. Create a superuser.
7. Monitor Celery.
8. JWT Token Maintenance.
9. Stop all services.

---

## AI Development Guidelines

This repository includes documentation to guide AI assistants in understanding and following the project's established architecture, coding conventions, and development workflow.

### Core Principles

- **Follow Existing Architecture:** AI assistants should follow the project's established structure and conventions.
- **Use Official Documentation:** Prefer official Django and third-party package documentation when implementing features.
- **Avoid Unnecessary Dependencies:** Do not introduce additional packages without approval.
- **Explain Architectural Decisions:** Explain non-obvious logic and architectural choices before implementing them.
- **Maintain Consistency:** Reuse existing patterns instead of introducing unfamiliar approaches.
- **Request Approval:** Get approval before making significant structural changes or introducing new technologies.