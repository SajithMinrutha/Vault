import base64
import secrets

import keyring
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

SERVICE_NAME = "Vault"
KEY_NAME = "encryption_key"


def get_encryption_key():
    stored_key = keyring.get_password(SERVICE_NAME, KEY_NAME)

    if stored_key is not None:
        return base64.b64decode(stored_key)

    key = AESGCM.generate_key(bit_length=256)

    encoded_key = base64.b64encode(key).decode("ascii")
    keyring.set_password(SERVICE_NAME, KEY_NAME, encoded_key)

    return key


def encrypt_password(password, key):
    aesgcm = AESGCM(key)

    nonce = secrets.token_bytes(12)

    encrypted_password = aesgcm.encrypt(
        nonce,
        password.encode("utf-8"),
        None,
    )

    return nonce, encrypted_password


def decrypt_password(nonce, encrypted_password, key):

    aesgcm = AESGCM(key)

    decrypted_password = aesgcm.decrypt(
        nonce,
        encrypted_password,
        None,
    )

    return decrypted_password.decode("utf-8")
