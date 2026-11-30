from flask import Flask,request,jsonify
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

# Users Model
class User(db.Model):
    __tablename__ = "users"
    
    id      = db.Column(db.Integer,primary_key=True,autoincrement=True)
    name    = db.Column(db.String(100),nullable=False)
    email   = db.Column(db.String(100),nullable=False)
    age     = db.Column(db.Integer)

    # Relationship 
    orders = db.relationship("Order",backref="user",lazy=True)

# Order Model
class Order(db.Model):
    __tablename__ = "orders"

    id          = db.Column(db.Integer,primary_key=True)
    product     = db.Column(db.String(100),nullable=False)
    amount      = db.Column(db.Float,nullable=False)
    user_id     = db.Column(db.Integer,db.ForeignKey("users.id"),nullable=False)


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

@app.route("/order",methods=['POST'])
def create_order():
    data = request.get_json()
    product = data.get("product")
    amount  = data.get("amount")
    user_id = data.get("user_id")

    order = Order(product=product,amount=amount,user_id=user_id)
    db.session.add(order)
    db.session.commit()
    return jsonify({"message":"Order Created Successfully","order_id":order.id})

@app.route('/users/<int:user_id>/orders',methods=['GET'])
def ger_users_orders(user_id):
    user    = db.session.get(User,user_id)
    orders  = user.orders
    order_data = []
    for order in orders:
        order_data.append({
            "order_id":order.id,
            "product":order.product,
            "amount":order.amount
        })
    return jsonify({
        "user":user.name,
        "orders":order_data
    })

# SQL ALCHEMY QUERY RELATED FILTER | Condition Operator | Like
@app.route('/users/filter',methods=['GET'])
def users_filter():
    age = request.args.get("age",type=int)
    #users = User.query.filter(User.age >= age, User.name == "John").all()
    #users = User.query.filter(User.name.like("b%")).all()
    #users = User.query.filter(User.email.like("%gmail.com")).all()
    #user = User.query.filter(User.age >= age).first()
    #count = User.query.filter(User.age >= age).count()
    users = User.query.filter(User.age >= age).order_by(User.age.desc()).all()

    user_data = []
    for user in users:
        user_data.append({
            "id":user.id,
            "name":user.name,
            "age":user.age
        })
    return jsonify({"message":"Users data","data":user_data})

@app.route('/users/orders',methods=['GET'])
def users_orders():
    page = request.args.get('page', 1, type=int)
    per_page = 3

    result = db.session.query(
        User.name,
        Order.product,
        Order.amount
    ).join(
        Order,
        User.id == Order.user_id
    ).order_by(
        User.name.desc()
    ).paginate(
        page=page, per_page=per_page
    )


    data = []
    for name,product,amount in result:
        data.append({
            "user":name,
            "product":product,
            "amount":amount
        })

    return jsonify({
        "message":"Fetch users Orders",
        "page":result.page,
        "per_page":result.per_page,
        "total":result.total,
        "pages":result.pages,
        "users":data
    })

if __name__ == "__main__":
    app.run(debug=True)