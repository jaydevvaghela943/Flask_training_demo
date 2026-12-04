from flask import Flask, jsonify, request,session,url_for, redirect,flash,render_template
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

from functools import wraps # Decorator for login required

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your_secret_key'

db = SQLAlchemy(app)

# Model for the Book
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

    notes = db.relationship('Note', backref='author',cascade="all, delete-orphan")

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now())


# run database
with app.app_context():
    db.create_all()


# Custom Login Decorator
def login_required(view_function):
    @wraps(view_function)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('login'))
        return view_function(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('notes'))
    
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name','').strip()
        email = request.form.get('email','').strip()
        password = request.form.get('password','').strip()

        if not all([name, email, password]):
            flash('Please fill out all fields.', 'danger')
            return render_template('register.html')

        # Check if the email already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('Email already registered. Please log in.', 'danger')
            return render_template('register.html')

        # Create a new user
        new_user = User(name=name, email=email, password_hash=generate_password_hash(password))
        db.session.add(new_user)
        db.session.commit()

        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('notes'))
     
    if request.method == 'POST':
        email = request.form.get('email','').strip()
        password = request.form.get('password','').strip()

        if not all([email, password]):
            flash('Please fill out all fields.', 'danger')
            return render_template('login.html')

        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            session.clear()  # Clear any existing session data
            session['user_id'] = user.id
            flash('Welcome back!', 'success')
            return redirect(url_for('notes'))
        else:
            flash('Invalid email or password.', 'danger')

    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    session.clear()  # Clear the session data
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))

@app.route('/notes')
@login_required
def notes():
    search = request.args.get('q', '').strip()
    category = request.args.get('category', '').strip()

    query = Note.query.filter_by(user_id=session['user_id'])
    if search:
        pattern = f"%{search}%"
        query = query.filter(
            db.or_(
                Note.title.ilike(pattern),
                Note.content.ilike(pattern)    
            )
        )

    if category:
        query = query.filter(Note.category == category)

    all_category = [
        row[0]
        for row in db.session.query(Note.category).filter_by(user_id=session['user_id']).distinct().all()
    ]
    user_notes = query.order_by(Note.created_at.desc()).all()

    return render_template('notes.html', notes=user_notes, search=search, category=category,categories=all_category)

@app.route('/notes/add', methods=['GET', 'POST'])
@login_required
def add_note():
    if request.method == 'POST':
        title = request.form.get('title','').strip()
        content = request.form.get('content','').strip()
        category = request.form.get('category','').strip()

        if not all([title, content, category]):
            flash('Please fill out all fields.', 'danger')
            return render_template('note_form.html')

        new_note = Note(title=title, content=content, category=category, user_id=session['user_id'])
        db.session.add(new_note)
        db.session.commit()

        flash('Note added successfully!', 'success')
        return redirect(url_for('notes'))

    return render_template('note_form.html')

@app.route('/notes/edit/<int:note_id>', methods=['GET', 'POST'])
@login_required
def edit_note(note_id):
    note = Note.query.get_or_404(note_id)

    if note.user_id != session['user_id']:
        flash('You do not have permission to edit this note.', 'danger')
        return redirect(url_for('notes'))

    if request.method == 'POST':
        title = request.form.get('title','').strip()
        content = request.form.get('content','').strip()
        category = request.form.get('category','').strip()

        if not all([title, content, category]):
            flash('Please fill out all fields.', 'danger')
            return render_template('note_form.html', note=note)

        note.title = title
        note.content = content
        note.category = category
        db.session.commit()

        flash('Note updated successfully!', 'success')
        return redirect(url_for('notes'))

    return render_template('note_form.html', note=note)

@app.route('/notes/delete/<int:note_id>', methods=['POST'])
@login_required
def delete_note(note_id):
    note = Note.query.get_or_404(note_id)

    if note.user_id != session['user_id']:
        flash('You do not have permission to delete this note.', 'danger')
        return redirect(url_for('notes'))

    db.session.delete(note)
    db.session.commit()

    flash('Note deleted successfully!', 'success')
    return redirect(url_for('notes'))

if __name__ == '__main__':
    app.run(debug=True)