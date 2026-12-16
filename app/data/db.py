"""Database access. This package is the only place SQL is allowed."""

import psycopg
from flask import current_app


def connect():
    cfg = current_app.config
    return psycopg.connect(
        host=cfg["DB_HOST"],
        dbname=cfg["DB_NAME"],
        user=cfg["DB_USER"],
        password=cfg["DB_PASSWORD"],
        connect_timeout=3,
    )


def ping():
    """Raise psycopg.Error if the database cannot answer a query."""
    with connect() as conn:
        conn.execute("SELECT 1")
