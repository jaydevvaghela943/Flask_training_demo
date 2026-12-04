#Handle Database operations for authentication module

from app.extensions import db
from app.modules.auth.model import User

class AuthRepository:
    @staticmethod
    def get_user_by_email(email):
        """Retrieve a user by their email address."""
        try:
            print("Repository Step 2: Before query")

            user = User.query.filter_by(email=email).first()

            print("Repository Step 3: Query executed")
            print("Repository Step 4: User:", user)

            return user

        except Exception as e:
            print("Repository ERROR:", repr(e))
            raise
    
    @staticmethod
    def get_user_by_id(user_id):
        """Retrieve a user by their ID."""
        return db.session.get(User, user_id)

    @staticmethod
    def create_user(user):
        """Create a new user."""
        db.session.add(user)
        db.session.commit()
        return user