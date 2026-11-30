from flask import Blueprint

# Url prefix means Default Route
users_bp = Blueprint("users",__name__,url_prefix="/users")

@users_bp.route('/')
def users():
    return "Users Page"

# Route = users/profile
@users_bp.route('/profile')
def profile():
    return "User profile Page"