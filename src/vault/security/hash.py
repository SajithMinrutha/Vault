from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

pw_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    return pw_hasher.hash(password)


def verify_hash(password: str, hashed_password: str) -> bool:
    try:
        return pw_hasher.verify(hashed_password, password)
    except VerifyMismatchError:
        return False
