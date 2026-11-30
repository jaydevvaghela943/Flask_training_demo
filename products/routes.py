from flask import Blueprint

# Url prefix means Default Route
products_bp = Blueprint("products",__name__,url_prefix="/products")

@products_bp.route('/')
def products():
    return "Products Page"

# Route = products/1
@products_bp.route('/1')
def one_product_page():
    return "Product single Page"