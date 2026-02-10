"""
Authentication helpers for hashing and verifying passwords.
"""

from passlib.context import CryptContext

# Password hashing configuration.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    # Hash a plain-text password for storage.
    return pwd_context.hash(password)


def verify_password(plain_password, hashed_password) -> bool:
    # Compare a plain-text password against a stored hash.
    return pwd_context.verify(plain_password, hashed_password)
