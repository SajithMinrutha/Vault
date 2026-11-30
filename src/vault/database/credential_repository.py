from .connection import SessionLocal
from .models import Credential


def create_credential(website: str, user_name: str, password: str):
    credential = Credential(
        website=website, user_name=user_name, encrypted_password=password
    )
    with SessionLocal.begin() as session:
        session.add(credential)
