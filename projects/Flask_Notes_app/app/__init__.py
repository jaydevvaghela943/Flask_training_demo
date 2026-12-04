from flask import Flask,jsonify, render_template
from sqlalchemy import text
from app.config import Config
from app.extensions import db, migrate,csrf

from app.common.logging_config import configure_logging
from app.common.error_handlers import register_error_handlers

def create_app(config_class=Config):
    app = Flask(__name__)

     # Load configuration
    app.config.from_object(config_class)

    #Logging configuration
    configure_logging(app)
    

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    # Import models to register them with SQLAlchemy
    from app.modules.auth.model import User
    from app.modules.notes.model import Note

    # Register blueprints
    from app.modules.auth.routes import auth_bp
    from app.modules.notes.routes import notes_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(notes_bp, url_prefix='/notes')

    register_error_handlers(app)

    app.logger.info("Flask Notes App initialized")

    # Register home route
    @app.route('/')
    def home():
        return render_template('home.html')

    @app.route("/health",methods=["GET"])
    def health_check():
         return jsonify({
            "success": True,
            "message": "Notes App is running",
            "status": "healthy"
        }), 200

    @app.route('/health/db', methods=['GET'])
    def health_check_db():
        try:
            # Try to execute a simple query to check database connectivity
            with db.engine.connect() as connection:
                connection.execute(text("SELECT 1"))

            return jsonify({
                "success": True,
                "message": "Database connection is healthy",
                "status": "healthy"
            }), 200
        except Exception as e:
            return jsonify({
                "success": False,
                "message": f"Database connection failed: {str(e)}",
                "status": "unhealthy"
            }), 500
        
    return app