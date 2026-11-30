from flask import Flask,request,jsonify
from flask_sqlalchemy import SQLAlchemy

# Register App
app = Flask(__name__)

#Setup Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///app.db"

db = SQLAlchemy(app)

# model create
class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(100),nullable=False)
    email = db.Column(db.String(120),nullable=False)
    age = db.Column(db.Integer)


@app.route('/')
def home():
    return "Flask + SQLite + SQLAlchemy"

@app.route('/create_user1',methods=['GET'])
def create_user_get():
    user = User(
        name="Raj",
        email="jay@gmail.com",
        age=25
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({"message":"User Created Successfully"})

@app.route('/create_user',methods=['POST'])
def create_user():
    data = request.get_json()
    name = data.get('name') 
    email= data.get('email')
    age  = data.get('age')

    user = User(name=name,email=email,age=age)

    db.session.add(user)
    db.session.commit()
    return jsonify({"message":"User Created Successfully","user_id":user.id})


@app.route('/users',methods=['GET'])
def all_users():
    # User.query.all() :
    users = db.session.execute(
        db.select(User)
    ).scalars().all()
    
    return jsonify([
        {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
        for user in users
    ]), 200

@app.route('/users/<int:id>',methods=['GET'])
def one_users(id):
    user = db.session.get(User,id)
    if not user:
        return jsonify({"message":"User not found"}),404
    
    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email
    }), 200

@app.route('/users/<int:id>',methods=['DELETE'])
def delete_user(id):
    user = db.session.get(User,id)
    if not user:
        return jsonify({"message":"User not found"}),404

    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted successfully"}), 200


@app.route('/users/<int:id>',methods=['PATCH'])
def update_user(id):
    data = request.get_json()
    user = db.session.get(User, id)
    if "name" in data:
        user.name = data.get("name")
    
    if "email" in data:
        user.email = data.get("email")

    if "age" in data:
            user.age = data.get("age")

    db.session.commit()
    return jsonify({"message": "User updated successfully"}), 200


if __name__ == "__main__":
    # Create all tables
    with app.app_context():
        db.create_all()
    app.run(debug=True)