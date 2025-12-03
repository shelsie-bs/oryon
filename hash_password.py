import bcrypt

password = "adminpass".encode()

hashed = bcrypt.hashpw(password, bcrypt.gensalt())
print(hashed.decode())
