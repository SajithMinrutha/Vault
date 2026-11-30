from argon2 import PasswordHasher


def hash_password(password):
    pw_hasher = PasswordHasher()
    hash = pw_hasher.hash(password)
    return hash
