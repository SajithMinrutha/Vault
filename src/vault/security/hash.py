from argon2 import PasswordHasher


def hash_password(password):
    pw_hasher = PasswordHasher()
    hash = pw_hasher.hash(password)
    return hash


def verify_hash(password, hashed_password):
    pw_hasher = PasswordHasher()
    try:
        pw_hasher.verify(hashed_password, password)
        return True
    except Exception:
        return False
