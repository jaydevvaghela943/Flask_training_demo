from flask import Flask,request
from users.routes import users_bp
from products.routes import products_bp

# Register App
app = Flask(__name__)

# Register Module BluePrint
app.register_blueprint(users_bp)
app.register_blueprint(products_bp)


@app.route('/')
def home():
    return "Home Page"


if __name__ == "__main__":
    app.run(debug=True)