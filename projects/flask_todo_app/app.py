from flask import Flask,jsonify,request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# DB CONNECTION STRING
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///todo.db"
app.config['SQLALCHEMY_TRACK_NOTIFICATIONS'] = False

# Initialise DB in SQLAlchemy
db = SQLAlchemy(app)

# Models
class Todo(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    title = db.Column(db.String(200),nullable=False)
    completed = db.Column(db.Boolean,default=False)
    def __repr__(self):
        return f"<Todo {self.title}>"

#Create Database
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return jsonify({
        "message":"Todo App is running fine!"
    })


#add Task
@app.route("/todos",methods=['POST'])
def add():
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    
    if not title:
        return jsonify({"message":"Title is required"}),404
    
    todo = Todo(title=title)
    db.session.add(todo)
    db.session.commit()
    
    return jsonify({"message":"Task added successfully"})

# Update Task
@app.route("/todos/<int:todo_id>",methods=["PUT"])
def update_todo(todo_id):
    todo = db.session.get(Todo,todo_id)
    if not todo:
        return jsonify({"message":"Record not found"})

    data = request.get_json(silent=True) or {}
    title = data.get("title").strip()
    completed = data.get("completed")
    
    if title is not None:
        if not title:
            return jsonify({"message":"Title is required"})
    
    if completed is not None:
        if not isinstance(completed,bool):
            return jsonify({"message":"Completed is not be True or False"}) 
    
    todo.title = title
    todo.completed = completed

    db.session.commit()
    return jsonify({"message":"Todo updated successfully"})

#Delete 
@app.route("/todos/<int:todo_id>",methods=['DELETE'])
def delete_task(todo_id):
    todo = db.session.get(Todo,todo_id)
    if not todo:
        return jsonify({"message":"Todo data not found"})
    
    db.session.delete(todo)
    db.session.commit()
    
    return jsonify({"message":"Todo record is deleted successfully"})

if __name__ == "__main__":
    app.run(debug=True)