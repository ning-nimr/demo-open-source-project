# User Authentication Module

## Overview

The `auth_module.py` provides user authentication functionality including registration, login, logout, and session management.

## Features

- **User Registration**: Create new user accounts with username, password, and email
- **Secure Login**: SHA-256 password hashing with session token generation
- **Session Management**: Secure token-based session handling
- **Session Verification**: Validate active sessions

## Usage

```python
from auth_module import UserAuth

auth = UserAuth()

# Register a new user
auth.register("username", "password123", "user@example.com")

# Login and get session token
token = auth.login("username", "password123")

# Verify session
user = auth.verify_session(token)

# Logout
auth.logout(token)
```

## API Reference

### UserAuth.register(username, password, email)
Register a new user account.

### UserAuth.login(username, password)
Authenticate user and return session token.

### UserAuth.logout(session_token)
End the user session.

### UserAuth.verify_session(session_token)
Verify if session is valid and return username.
