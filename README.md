# OTE Database

Central database repository for the **Zefir** home application, part of the OTE project suite.

## Overview

**OTE Database** contains database schema definitions, SQLAlchemy models, and Alembic migrations for the Zefir home application:

- **ote-database** (this repository) - Defines database structure, SQLAlchemy models, and Alembic migrations
- **ote-backend** - Backend application for database management, provides API and business logic
- **ote-etl** - ETL tool for populating the database with data from various sources

## Project Structure

```
database/
├── core/              # Database configuration
├── models/            # SQLAlchemy model definitions
│   ├── building_models.py   # Building-related models
│   ├── user_models.py       # User models
│   └── metadata.py          # Metadata models
alembic/
├── versions/          # Database migration scripts
└── env.py             # Alembic configuration
```

## Requirements

- Python 3.9+
- Poetry (for dependency management)
- PostgreSQL (or other supported database)

## Installation

1. Clone the repository:

2. Install dependencies:
```bash
pip install .
```

3. Configure environment variables (create `.env` file):
```bash
DATABASE_URL=postgresql://user:password@localhost/ote_db
```

## Database Migrations

The project uses Alembic for migration management. To run migrations:

```bash
alembic upgrade head
```

To create new migrations:

```bash
alembic revision --autogenerate -m "Description of changes"
```

## Docker

The project includes a `docker-compose.yml` file for easy database setup:

```bash
docker-compose up -d
```

## License

See [LICENSE.txt](LICENSE.txt)
