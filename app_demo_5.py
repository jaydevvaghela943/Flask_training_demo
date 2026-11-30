from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from dotenv import load_dotenv
import os

load_dotenv()

# Register App
app = Flask(__name__)

# Load DB Variables
DB_USERNAME = os.getenv("DB_USERNAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# DB URL : mysql+pymysql://root:pass@localhost:3306/db_name
DATABASE_URL = (
    f"mysql+pymysql://"
    f"{DB_USERNAME}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

#DB CONNECTION
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
db = SQLAlchemy(app)


@app.route('/')
def home():
    return "Flask + MYSql + SQLAlchemy"

@app.route('/db_test')
def dbtest():
    result = db.session.execute(
        text("SELECT 1")
    )
    value = result.scalar()
    return f"MYSQL Connected Fine! Result: {value}"

if __name__ == "__main__":
    app.run(debug=True)