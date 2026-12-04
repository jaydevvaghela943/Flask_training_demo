import os
from pathlib import Path

class Config:
    
    # Secret key for session management and CSRF protection
    SECRET_KEY = os.getenv("SECRET_KEY", "your_default_secret_key")

    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///notes.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    WTF_CSRF_ENABLED = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv(
        "COOKIE_SECURE", "False"
    ).lower() == "true"

    PERMANENT_SESSION_LIFETIME = 3600

    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SECURE = SESSION_COOKIE_SECURE
    REMEMBER_COOKIE_SAMESITE = "Lax"

    MAX_CONTENT_LENGTH = 2 * 1024 * 1024  # 2 MB

    # Other configurations can be added here as needed
    DEBUG = os.getenv("FLASK_DEBUG", "False").lower() == "true"
