from flask import Flask,request,jsonify,render_template,url_for,redirect,flash,abort
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_,select
from sqlalchemy.exc import IntegrityError
from datetime import datetime,timezone
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///student.db"
app.config['SQLALCHEMY_TRACK_NOTIFICATIONS'] = False

app.config['SECRET_KEY']="test-key"

db =SQLAlchemy(app)

#Student Model
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100),nullable=True)
    email = db.Column(db.String(100),nullable=True)
    course = db.Column(db.String(100),nullable=True)
    phone = db.Column(db.String(20),nullable=True)
    created_at = db.Column(db.DateTime,default=lambda:datetime.now(timezone.utc),nullable=False)

#Table create in database
with app.app_context():
    db.create_all()


# Validation & Normalization form data
def get_student_data():
    name = request.form.get("name","").strip()
    email = request.form.get("email","").strip()
    course = request.form.get("course","").strip()
    phone = request.form.get("phone","").strip()
    
    if not all([name,phone,email,course]):
        return jsonify({"message":"Name,Email,Phone and Course are required"})
    
    if len(name)>100:
        return jsonify({"message":"Name not greater than 100 characters"})
    
    if len(phone)>20:
        return jsonify({"message":"Phone not greater than 100 characters"})
    
    if "@" not in email or "." not in email.rsplit("@",1)[-1]:
            return jsonify({"message":"Invalid email format"})
    
    return {"name":name,"email":email,"phone":phone,"course":course},None


# List | Search | pagination
@app.route("/")
def index():
    return redirect(url_for("list_students"))

@app.route("/students")
def list_students():
    q = request.args.get("q","").strip()
    page = request.args.get("page",1,type=int)
    per_page = 5
    
    if page is None or page < 1:
        page = 1

    smt = select(Student)
    if q:
        pattern = f"%{q}%"
        smt = smt.where(
            or_(
                Student.name.ilike(pattern),
                Student.email.ilike(pattern),
                Student.course.ilike(pattern)
            )
        )
    
    
    smt = smt.order_by(Student.id.desc())
    
    pagination = db.paginate(smt,page=page,per_page=per_page,error_out=False)
    return render_template("students.html",pagination=pagination,students = pagination.items,q=q)

#Create Students
@app.route("/students/add",methods=['GET','POST'])
def add_student():
    if request.method == "POST":
        data,error = get_student_data()
        if error:
            flash(error,"danger")
            return render_template("student_form.html",student=None)
        
        print("step===1")
        student = Student(**data)
        print("step===2")
        db.session.add(student)
        
        try:
            db.session.commit()
        except IntegrityError:
            print("step===3")
            db.session.rollback()
            flash("Email id already registered","danger")
            print("step===4")
            return render_template("student_form.html",student=None)
        
        print("step===5")
        flash("Student added successfully")
        print("step===6")
        return redirect(url_for("list_students"))
    
    print("step===7")
    return render_template("student_form.html",student=None)
    
#Update student
@app.route("/students/<int:student_id>/edit",methods=['GET','POST'])
def edit_student(student_id):
    student = db.session.get(Student,student_id)
    if not student:
        abort(404, description="Student not found")
    
    if request.method == "POST":
        data,error = get_student_data()
        if error:
            flash(error,'danger')
            return render_template("student_form.html",student=student)
        
        for key,value in data.items():
            setattr(student,key,value)
                
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash("Email id already registered","danger")
            return render_template("student_form.html",student=student)
        
        flash("Student Update successfully")        
        return redirect(url_for("list_students"))
    return render_template("student_form.html",student=student)   

#Delete 
@app.route("/students/<int:student_id>/delete",methods=['POST'])
def delete_student(student_id):
    student = db.session.get(Student,student_id)
    if not student:
        abort(404, description="Student not found")

    db.session.delete(student)
    db.session.commit()
    flash("Student deleted successdully","success")
    return redirect(url_for("list_students"))

if __name__ == "__main__":
    app.run(debug=True)