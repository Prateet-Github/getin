# Ticket Booking System

- Architected a relational booking backend in FastAPI and SQLAlchemy with PostgreSQL and Alembic
migrations for version controlled schema evolution.

- Designed transactional seat/ticket state transitions and row-level locking to prevent double-booking under con-
current requests.

- Planned asynchronous hold expiration and payment workflows with Redis, Celery and Stripe integration.
