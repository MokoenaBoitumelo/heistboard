"""Health check: is the app up, and can it reach the database?"""

import psycopg
from flask import Blueprint, current_app, jsonify

from app.data import db

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health():
    try:
        db.ping()
    except psycopg.Error:
        # Full detail goes to our logs; the caller learns only that we are unhealthy.
        current_app.logger.exception("Health check could not reach the database")
        return jsonify(status="unavailable"), 503
    return jsonify(status="ok")
