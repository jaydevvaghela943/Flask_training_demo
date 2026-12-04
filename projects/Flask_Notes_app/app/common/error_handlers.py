from flask import render_template, current_app
from sqlalchemy.exc import SQLAlchemyError
from app.extensions import db

#Routes → Controller → Service → Repository → Model
def register_error_handlers(app):

    @app.errorhandler(400)
    def bad_request(error):
        return render_template("errors/400.html"), 400

    @app.errorhandler(403)
    def forbidden(error):
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def not_found(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        current_app.logger.exception("Unexpected application error")
        return render_template("errors/500.html"), 500

    @app.errorhandler(SQLAlchemyError)
    def database_error(error):
        current_app.logger.exception(
            "Database operation failed"
        )
        return render_template("errors/500.html"), 500