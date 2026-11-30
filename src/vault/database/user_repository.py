from sqlalchemy import select

from vault.security import hash_password, verify_hash

from .connection import SessionLocal
from .models import User


def create_user(user_name: str, hashed_password: str):
    hashed_password = hash_password(hashed_password)
    user = User(user_name=user_name, hashed_password=hashed_password)
    with SessionLocal.begin() as session:
        session.add(user)


def check_user():
    with SessionLocal() as session:
        has_user = session.execute(select(User.id)).first() is not None
        return has_user


def check_password(input_password):
    with SessionLocal() as session:
        user = session.execute(select(User)).scalar_one_or_none()
        if user is None:
            return False
        hashed_password = user.hashed_password

        return verify_hash(input_password, hashed_password)
