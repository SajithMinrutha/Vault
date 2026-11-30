from sqlalchemy import select

from .connection import SessionLocal
from .models import Credential


def create_credential(website: str, user_name: str, password: str):
    credential = Credential(
        website=website, user_name=user_name, encrypted_password=password
    )
    with SessionLocal.begin() as session:
        session.add(credential)


def get_all_credentials():
    with SessionLocal() as session:
        statement = select(Credential)
        credentials = session.scalars(statement).all()
        return credentials


def get_credential_by_website(website: str):
    with SessionLocal() as session:
        statement = select(Credential).where(Credential.website == website)
        credentials = session.scalars(statement).all()
        return credentials


def delete_credential(website: str):
    with SessionLocal() as session:
        credential = session.get(Credential, website)

        if credential is None:
            return False
        session.delete(credential)
        return True


def edit_credential(website: str, user_name: str, password: str):
    with SessionLocal.begin() as session:
        credential = session.execute(
            select(Credential).where(Credential.website == website)
        ).scalar_one_or_none()

        if credential is None:
            return False

        credential.user_name = user_name
        credential.encrypted_password = password
        return True
