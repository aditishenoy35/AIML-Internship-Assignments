import re
import hashlib
import getpass

def hash_password(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()

def is_strong(pwd):
    return (
        len(pwd) >= 8 and
        re.search(r"[A-Z]", pwd) and
        re.search(r"[a-z]", pwd) and
        re.search(r"[0-9]", pwd) and
        re.search(r"[!@#$%^&*]", pwd)
    )

# Registration
print("=== REGISTER ===")
while True:
    pwd = getpass.getpass("Create password: ")
    if is_strong(pwd):
        saved_pwd = hash_password(pwd)
        break
    print("Weak password! Try again.")

# Login
print("\n=== LOGIN ===")
for i in range(3):
    attempt = getpass.getpass("Enter password: ")
    if hash_password(attempt) == saved_pwd:
        print("Login Successful")
        break
    else:
        print(f"Wrong password. Attempts left: {2 - i}")