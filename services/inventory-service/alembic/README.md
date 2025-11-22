Alembic scaffold for DB migrations.
To generate and run migrations:
- Install alembic in your env: pip install alembic
- Configure sqlalchemy.url in alembic.ini or use env var
- Run: alembic revision --autogenerate -m "init"; alembic upgrade head
