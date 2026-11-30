from flask import Flask,request,render_template,url_for, redirect,flash

app = Flask(__name__)

app.secret_key = "flash_msg_key"

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"),404

@app.errorhandler(500)
def internal_server_error(error):
    return render_template("500.html"),404

@app.route("/test-500")
def test500():
    result = 10/0
    return str(result)

@app.route("/")
def home():
    return render_template("template.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/contact')
def contact():
    return render_template("contact.html")


#@app.post('/contact')
@app.route('/contact',methods=["POST"])
def contact_data():
    name = request.form.get("name","").strip()
    email = request.form.get("email").strip()
    msg = request.form.get("message").strip()

    if not name:
        flash("Name is required","danger")
        return redirect(url_for("contact"))
    if not email:
        flash("Email is required","danger")
        return redirect(url_for("contact"))
    
    print(f"{name} ============== {email} ======================{msg}")
    flash("Registration successfull","success")

    return render_template("contact.html")
    #return redirect(url_for("home"))

    
@app.route("/condition")
def conditions():
    is_logged_in = False
    marks = 82
    course = ["Flask","python","FastAPI"]
    student = {"name":"jay","course":"PHP","city":"Ahmedabad"}
    return render_template("condition.html",is_logged_in=is_logged_in,marks=marks,courses=course,students=student)

@app.route("/users/<string:name>/<float:amount>")
def users(name,amount):
    # Path variable or parameter
    return f"Hello Id : {name}, {amount}"

@app.route("/search")
def search():
    # Query Param
    name = request.args.get("name")
    course = request.args.get("course")
    return f"{name} is learning {course}"


@app.route("/home")
def template():
    # first_name = "Jay"
    # last_name = "Vaghela"
    # course = ["Flask","python","FastAPI"]
    # city = "Ahmedabad"
    context = {
        "first_name":"Jay",
        "last_name":"Vaghela",
        "course":["Flask","python","FastAPI"],
        "city":"Ahmedabad"
    }
    #return render_template("index.html",first_name=first_name,last_name=last_name,course=course,city=city)
    return render_template("index.html",**context)

if __name__ == "__main__":
    app.run(debug=True)