from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

from sqlalchemy import event
from sqlalchemy.engine import Engine

from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()

@event.listens_for(Engine, "connect")
def enable_sqlite_foreign_keys(connection, connection_record):
    """Enable foreign key support for SQLite."""
    if connection.__class__.__module__.startswith("sqlite3"):
        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

# Create Database Run Command
#flask --app run.py db init