
from flask import Blueprint

from app.modules.auth.controller import AuthController


auth_bp = Blueprint(
    "auth",
    __name__
)


auth_bp.add_url_rule(
    "/register",
    view_func=AuthController.register,
    methods=["GET", "POST"]
)

auth_bp.add_url_rule(
    "/login",
    view_func=AuthController.login,
    methods=["GET", "POST"]
)

auth_bp.add_url_rule(
    "/dashboard",
    view_func=AuthController.dashboard,
    methods=["GET"]
)

auth_bp.add_url_rule(
    "/logout",
    view_func=AuthController.logout,
    methods=["POST"]
)
