from hashlib import sha256

def hash_password(password: str) -> str:
    """Hash a password using SHA-256."""
    return sha256(password.encode('utf-8')).hexdigest()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the hashed password."""
    return hash_password(plain_password) == hashed_password
