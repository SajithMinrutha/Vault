from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from vault.core.generator import generate
from vault.security.encryption import decrypt_password, encrypt_password
from vault.security.hash import hash_password, verify_hash


def test_hash_and_verify():
    hashed = hash_password("my_secret")
    assert hashed != "my_secret"
    assert verify_hash("my_secret", hashed) is True
    assert verify_hash("wrong", hashed) is False


def test_encrypt_and_decrypt():
    key = AESGCM.generate_key(bit_length=256)
    nonce, encrypted = encrypt_password("hunter2", key)

    assert encrypted != b"hunter2"
    assert decrypt_password(nonce, encrypted, key) == "hunter2"


def test_generate_password():
    pw = generate()
    assert len(pw) == 16
    assert any(c.islower() for c in pw)
    assert any(c.isupper() for c in pw)
    assert sum(c.isdigit() for c in pw) >= 3
