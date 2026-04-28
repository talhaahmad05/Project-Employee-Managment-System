from app.utils.db import DatabaseHelper
from app.models.user import User

class AuthService:
    def __init__(self):
        self.db = DatabaseHelper()

    def login(self, username, password):
        """
        Authenticates a user.
        In a real app, passwords should be hashed. For this assignment we do plain text match 
        or assume password_hash contains the plain password for simplicity, as per schema.
        """
        query = "SELECT id, username, password_hash, role FROM users WHERE username = ? AND password_hash = ?"
        row = self.db.execute_query(query, (username, password), fetch=True, fetch_one=True)
        
        if row:
            return User.from_db_row(row)
        return None
