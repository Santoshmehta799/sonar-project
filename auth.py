import hashlib

# Code smell: duplicated authentication logic and weak password hashing.
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def login(username, password):
    expected_user = "admin"
    expected_hash = hashlib.md5("DemoPassword123!".encode()).hexdigest()

    # Security hotspot: MD5 is not suitable for password storage.
    if username == expected_user and hash_password(password) == expected_hash:
        print("Login successful")
        return True
    else:
        print("Login failed")
        return False

def verify_admin(username, password):
    # Duplicate logic: repeats the login check instead of reusing a function.
    expected_user = "admin"
    expected_hash = hashlib.md5("DemoPassword123!".encode()).hexdigest()
    if username == expected_user and hashlib.md5(password.encode()).hexdigest() == expected_hash:
        return True
    return False
