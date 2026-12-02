from flask import Flask,request,jsonify,session
from pymongo import MongoClient
from bson.objectid import ObjectId
import os
from functools import wraps

#password Hash
from werkzeug.security import generate_password_hash,check_password_hash

app = Flask(__name__)

#Connection URL
client = MongoClient("mongodb://localhost:27017")

# Check Database Connection
try:
    client.admin.command("ping")
    print("Mongodb Database Connected")
except Exception as e:
    print("Fail to connect MongoDB===Error",str(e))

# Connect Database & Select Collection : Werkzeug : for password hashing
db = client['flask_db']
users = db['users']

#login Decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args,**kwargs):
        if "user_id" not in session:
            return jsonify({
                "message":"Please login first"
            }),401
        
        return f(*args, **kwargs)
    return decorated_function

# Secret Key : Password
app.secret_key = os.environ.get("SECRET_KEY","Dev-only-change")

@app.route("/")
def home():
    return "Home Page"

@app.route("/register",methods=["POST"])
def register():
    data = request.get_json(silent=True)
    if not isinstance(data,dict):
        return jsonify({"message":"Json is not valid"}),400
    
    name     = data.get("name")
    email    = data.get("email")
    password = data.get("password")   

    #validation
    if not all(isinstance(value,str) and value.strip()
        for value in [name,email,password]   
    ):
        return jsonify({"message":"Name, Email and Password field are required"}),400

    name = name.strip()
    email= email.strip().lower()
    print("email ====",email.rsplit("@",1)[-1])
    
    if "@" not in email or "." not in email.rsplit("@",1)[-1]:
        return jsonify({"message":"Email format is not valid."}),400
    
    if len(password)<8:
        return jsonify({"message":"Password length greater than 8 characters."})
    
    existing_user = users.find_one({"email":email})
    if existing_user:
        return jsonify({"message":"Email already registered"})
    
    password_hash = generate_password_hash(password)
    
    result = users.insert_one({"name":name,"email":email,"password":password_hash,"city":"Ahmedabad"})
    
    return jsonify({"message":"User registered successfully","user_id":str(result.inserted_id)}),201

@app.route("/login",methods=['POST'])
def login():
    data = request.get_json(silent=True) or {}
    email = data.get("email","").strip().lower()
    password = data.get("password","")
    
    if not email or not password:
        return jsonify({"message":"Email and Password are required"})
    
    user = users.find_one({"email":email})
    if not user or not check_password_hash(user.get("password",""),password):
        return jsonify({
            "message":"Invalid email or password"
        }),401
    
    session.clear()
    session['user_id'] = str(user['_id'])
    session['user_name'] =  user.get('name')
    
    return jsonify({"message":"User login success","user_id":str(user['_id'])}),200

@app.route("/user_profile",methods=['GET'])
@login_required
def user_profile():
    print("session==",session)
    if "user_id" not in session:
        return jsonify({"message":"User not logged-In"})
    
    return jsonify({
        "message":"Profile fetch successfully",
        "user":{
            "id":str(session['user_id']),
            "name":session.get("user_name","")
        }
    }),200

@app.route("/logout",methods=['POST'])
@login_required
def logout():
    session.clear()
    return jsonify({"message":"Logout successfully"}),200
    


if __name__ == "__main__":
    app.run(debug=True)