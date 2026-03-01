import os

def save_private_key(key_data):
    file_path = "private_key.pem"
    with open(file_path, 'w') as f:
        f.write(key_data)
    
    # VULNERABILITY: Setting permissions to 777 makes it readable by anyone on the system
    os.chmod(file_path, 0o777)
