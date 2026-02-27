from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import hashlib
import os

def generate_aes_key(password):
    return hashlib.sha256(password.encode()).digest()

def encrypt_image_aes(input_path, output_path, password):
    key = generate_aes_key(password)

    with open(input_path, 'rb') as f:
        data = f.read()

    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(data, AES.block_size))

    with open(output_path, 'wb') as f:
        f.write(cipher.iv + ciphertext)

def decrypt_image_aes(input_path, output_path, password):
    key = generate_aes_key(password)

    with open(input_path, 'rb') as f:
        data = f.read()

    iv = data[:16]
    ciphertext = data[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)

    with open(output_path, 'wb') as f:
        f.write(decrypted)