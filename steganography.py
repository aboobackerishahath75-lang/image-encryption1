from PIL import Image
from encrypt_decrypt import generate_key
END_MARKER = "1111111111111110"
import numpy as np

def encrypt_text(text, password):
    key = generate_key(password)
    return ''.join(chr(ord(c) ^ key) for c in text)


def decrypt_text(text, password):
    key = generate_key(password)
    return ''.join(chr(ord(c) ^ key) for c in text)


def text_to_binary(text):
    return ''.join(format(ord(c), '08b') for c in text)


def binary_to_text(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)


def hide_text_in_image(image_path, output_path, secret_text, password):
    img = Image.open(image_path).convert("RGB")
    pixels = list(img.getdata())

    encrypted_text = encrypt_text(secret_text, password)
    binary_data = text_to_binary(encrypted_text) + END_MARKER

    # Capacity check
    if len(binary_data) > len(pixels):
        raise ValueError("Secret text is too large for this image.")

    data_index = 0
    new_pixels = []


    for r, g, b in pixels:
        if data_index < len(binary_data):
            r = (r & ~1) | int(binary_data[data_index])
            data_index += 1
        new_pixels.append((r, g, b))

    img.putdata(new_pixels)
    img.save(output_path)


def extract_text_from_image(image_path, password):
    img = Image.open(image_path).convert("RGB")
    pixels = list(img.getdata())

    binary_data = ""
    for r, g, b in pixels:
        binary_data += str(r & 1)
        if binary_data.endswith(END_MARKER):
            break

    binary_data = binary_data.replace(END_MARKER, "")
    encrypted_text = binary_to_text(binary_data)
    return decrypt_text(encrypted_text, password)

def hide_image_in_image(cover_path, secret_path, output_path, mode="stealth"):
    cover_img = Image.open(cover_path).convert("RGB")
    secret_img = Image.open(secret_path).convert("RGB")

    cover_img = cover_img.resize(secret_img.size)

    cover_pixels = np.array(cover_img, dtype=np.uint8)
    secret_pixels = np.array(secret_img, dtype=np.uint8)

    if mode == "stealth":
        stego_pixels = (cover_pixels & 0b11111000) | (secret_pixels >> 5)

    elif mode == "high":
        stego_pixels = (cover_pixels & 0b11100000) | (secret_pixels >> 3)

    else:
        raise ValueError("Invalid mode selected.")

    stego_img = Image.fromarray(stego_pixels)
    stego_img.save(output_path)

    print(f"{mode.capitalize()} mode: Image hidden successfully.")


def extract_image_from_image(stego_path, output_path, mode="stealth"):
    stego_img = Image.open(stego_path).convert("RGB")
    stego_pixels = np.array(stego_img, dtype=np.uint8)

    if mode == "stealth":
        extracted_pixels = (stego_pixels & 0b00000111) << 5

    elif mode == "high":
        extracted_pixels = (stego_pixels & 0b00011111) << 3

    else:
        raise ValueError("Invalid mode selected.")

    extracted_img = Image.fromarray(extracted_pixels)
    extracted_img.save(output_path)

    print(f"{mode.capitalize()} mode: Image extracted successfully.")







