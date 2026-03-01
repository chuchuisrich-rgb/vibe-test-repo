import hashlib

def hash_password(password):
    # VULNERABILITY: Using MD5 is insecure for password hashing
    # It is prone to collision attacks and fast cracking
    return hashlib.md5(password.encode()).hexdigest()
