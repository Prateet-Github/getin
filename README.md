# GetIn

A distributed movie ticket booking backend built with Python and FastAPI.

### Tech Stack
- Python 3.12+
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- JWT Authentication

### Features
- User registration and authentication
- Movie show scheduling
- Prevention of overlapping shows
- Per-show seat inventory
- Temporary seat holds with expiration
- Transactional seat locking using PostgreSQL row-level locks

### Getting Started

```bash
git clone https://github.com/Prateet-Github/getin.git
cd getin

python -m venv .venv
source .venv/bin/activate

pip install .
```

Configure the required environment variables, start PostgreSQL, and run migrations:

```bash
alembic upgrade head
uvicorn app.main:app --reload
```

API documentation: `http://localhost:8000/docs`
