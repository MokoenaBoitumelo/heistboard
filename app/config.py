"""Configuration comes from the environment, never from source code."""

import os

REQUIRED = ("DB_HOST", "DB_NAME", "DB_USER", "DB_PASSWORD")


def load_config():
    """Return the settings, or refuse to start if any are missing (fail securely)."""
    missing = [name for name in REQUIRED if not os.environ.get(name)]
    if missing:
        raise RuntimeError(f"Missing environment variables: {', '.join(missing)}")
    return {name: os.environ[name] for name in REQUIRED}
