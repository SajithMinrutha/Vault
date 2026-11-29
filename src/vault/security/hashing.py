from argon2 import PasswordHasher

pw_hasher = PasswordHasher()
hash = pw_hasher.hash("Gampola@123")
print(hash)
