from vault.security import hash_password

from .connection import SessionLocal
from .models import User


def create_user(user_name: str, hashed_password: str):
    hashed_password = hash_password(hashed_password)
    if hashed_password is None:
        raise ValueError("Password hashing failed. Please try again.")
    else:
        user = User(user_name=user_name, hashed_password=hashed_password)
        with SessionLocal.begin() as session:
            session.add(user)
