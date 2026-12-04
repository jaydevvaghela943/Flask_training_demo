from werkzeug.security import generate_password_hash, check_password_hash
from app.modules.auth.model import User
from app.modules.auth.repository import AuthRepository


class AuthService:
    @staticmethod
    def register(name: str, email: str, password: str):
        name = name.strip()
        email = email.strip().lower()

        print("step==1")

        if not name or not email or not password:
            raise ValueError("Name, email, and password are required.")
        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters long.")

        print("step==2==",email)
        existing_user = AuthRepository.get_user_by_email(email)
        print("step==3==",existing_user)
        if existing_user:
            raise ValueError("Email already registered.")

        print("step==4")
        password_hash = generate_password_hash(password)

        print("step==5")
        user = User(username=name, email=email, password_hash=password_hash)
        print("step==6")
        try:
            print("step==7")
            return AuthRepository.create_user(user)
        except Exception as e:
            print("step==8")
            from app.extensions import db
            db.session.rollback()
            raise
    
    @staticmethod
    def login(email: str, password: str):
        email = email.strip().lower()

        if not email or not password:
            raise ValueError("Email and password are required.")

        user = AuthRepository.get_user_by_email(email)
        if not user or not check_password_hash(user.password_hash, password):
            raise ValueError("Invalid email or password.")

        return user