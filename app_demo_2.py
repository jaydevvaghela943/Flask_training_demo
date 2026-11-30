from flask import Flask,request,render_template,url_for, redirect,flash,session
import os
from werkzeug.utils import secure_filename

from dotenv import load_dotenv

from users.routes import user_blueprint

load_dotenv()

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}


app = Flask(__name__)

# For Flash Session Need Secret Key
app.secret_key = os.getenv("SECRET_KEY")

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# Limit max upload size to 16 MB (raises 413 RequestEntityTooLarge if exceeded)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/")
def home():
    app_name = os.getenv("APP_NAME")
    return f"Home to {app_name}"

#Create session
@app.route("/login")
def login():
    session['username'] = "Mohit"
    return "Login Successfully"

#Read session
@app.route("/dashboard")
def dashboard():
    username = session.get("username")
    if not username:
        return "Please login first"
    
    return f"Welcome, {username}"

#Remove session
@app.route("/logout")
def logout():
    session.pop("username",None)
    return "Logged Out"

@app.route("/upload",methods=['GET','POST'])
def upload():
    if request.method == "POST":
        file = request.files.get("file")
        if not file:
            return "Please select file"
        if file.filename == "":
            return "Please select file"

        filename = secure_filename(file.filename)
        file.save(os.path.join(UPLOAD_FOLDER,filename))
        return "File uploaded successfully"
    else:
        return render_template("upload.html")


if __name__ == "__main__":
    app.run(debug=os.getenv("DEBUG"))