"""HeistBoard application factory."""

from flask import Flask

from app.config import load_config
from app.routes.health import health_bp


def create_app(config=None):
    """Build the app. Tests pass their own config; otherwise read the environment."""
    app = Flask(__name__)
    app.config.update(load_config() if config is None else config)
    app.register_blueprint(health_bp)
    return app
