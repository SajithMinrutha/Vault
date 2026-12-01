from sqlalchemy import select

from vault.security.encryption import (
    decrypt_password,
    encrypt_password,
    get_encryption_key,
)

from .connection import SessionLocal
from .models import Credential


def create_credential(website: str, user_name: str, password: str) -> None:
    key = get_encryption_key()
    nonce, ciphertext = encrypt_password(password, key)

    credential = Credential(
        website=website,
        user_name=user_name,
        encrypted_password=ciphertext,
        nonce=nonce,
    )

    with SessionLocal.begin() as session:
        session.add(credential)


def get_all_credentials() -> list[Credential]:
    with SessionLocal() as session:
        statement = select(Credential)
        return list(session.scalars(statement).all())


def get_credential_by_website(website):
    with SessionLocal() as session:
        statement = select(Credential).where(Credential.website == website)
        return list(session.scalars(statement).all())


def get_decrypted_password(credential):
    key = get_encryption_key()

    return decrypt_password(credential.nonce, credential.encrypted_password, key)


def delete_credential(credential_id):
    with SessionLocal.begin() as session:
        credential = session.get(Credential, credential_id)

        if credential is None:
            return False

        session.delete(credential)
        return True


def edit_credential(credential_id, user_name, password):
    key = get_encryption_key()
    nonce, ciphertext = encrypt_password(password, key)

    with SessionLocal.begin() as session:
        credential = session.get(Credential, credential_id)

        if credential is None:
            return False

        credential.user_name = user_name
        credential.encrypted_password = ciphertext
        credential.nonce = nonce

        return True
