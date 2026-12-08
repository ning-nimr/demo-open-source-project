"""User Authentication Module"""

import hashlib
import secrets


class UserAuth:
    """Handles user authentication operations."""
    
    def __init__(self):
        self.users = {}
        self.sessions = {}
    
    def register(self, username, password, email):
        """Register a new user."""
        if username in self.users:
            raise ValueError(f"User {username} already exists")
        hashed = hashlib.sha256(password.encode()).hexdigest()
        self.users[username] = {
            "password_hash": hashed,
            "email": email,
            "created_at": "2026-12-08"
        }
        return True
    
    def login(self, username, password):
        """Authenticate user and create session."""
        if username not in self.users:
            raise ValueError("Invalid credentials")
        hashed = hashlib.sha256(password.encode()).hexdigest()
        if self.users[username]["password_hash"] != hashed:
            raise ValueError("Invalid credentials")
        session_token = secrets.token_hex(32)
        self.sessions[session_token] = username
        return session_token
    
    def logout(self, session_token):
        """End user session."""
        if session_token in self.sessions:
            del self.sessions[session_token]
            return True
        return False
    
    def verify_session(self, session_token):
        """Verify if a session is valid."""
        return self.sessions.get(session_token)


if __name__ == "__main__":
    auth = UserAuth()
    auth.register("demo", "password123", "demo@example.com")
    token = auth.login("demo", "password123")
    print(f"Session token: {token[:16]}...")
    print(f"Verified: {auth.verify_session(token)}")
