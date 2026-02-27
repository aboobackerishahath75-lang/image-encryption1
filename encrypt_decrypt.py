from PIL import Image
import numpy as np
import hashlib
import matplotlib.pyplot as plt

def plot_histogram(image_path, title):
    img = Image.open(image_path).convert("RGB")
    pixels = np.array(img)

    plt.figure(figsize=(6,4))
    colors = ('red', 'green', 'blue')

    for i, color in enumerate(colors):
        plt.hist(pixels[:, :, i].ravel(),
                 bins=256,
                 color=color,
                 alpha=0.6,
                 label=color.upper())

    plt.title(title)
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.show()


def calculate_image_hash(image_path):
    """
    Generates SHA-256 hash based on image pixel values
    (ignores metadata & compression differences)
    """
    img = Image.open(image_path).convert("RGB")
    pixel_bytes = np.array(img).tobytes()
    return hashlib.sha256(pixel_bytes).hexdigest()



def generate_key(password):
    """
    Converts password into a numeric key using SHA-256
    """
    hash_obj = hashlib.sha256(password.encode())
    hex_digest = hash_obj.hexdigest()

    # Convert hash to integer and limit range
    key = int(hex_digest, 16) % 256
    return key

def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")
    pixels = np.array(img)

    # XOR Encryption
    encrypted_pixels = pixels ^ key

    # Pixel Shuffling
    np.random.seed(key)
    flat_pixels = encrypted_pixels.reshape(-1, 3)
    np.random.shuffle(flat_pixels)

    encrypted_img = Image.fromarray(flat_pixels.reshape(pixels.shape))
    encrypted_img.save(output_path)

    print("Image encrypted successfully using password-based key.")

def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")
    pixels = np.array(img)

    # Reverse Pixel Shuffling
    np.random.seed(key)
    flat_pixels = pixels.reshape(-1, 3)

    indices = np.arange(len(flat_pixels))
    np.random.shuffle(indices)

    unshuffled = np.zeros_like(flat_pixels)
    unshuffled[indices] = flat_pixels

    unshuffled_pixels = unshuffled.reshape(pixels.shape)

    # XOR Decryption
    decrypted_pixels = unshuffled_pixels ^ key
    decrypted_img = Image.fromarray(decrypted_pixels)
    decrypted_img.save(output_path)

    print("Image decrypted successfully using password-based key.")

# -------- MAIN --------
if __name__ == "__main__":
    original_hash = calculate_image_hash("input_images/sample.png")
    print("Original Image Hash Generated.")

    enc_password = input("Enter ENCRYPTION password: ")
    enc_key = generate_key(enc_password)

    encrypt_image(
        "input_images/sample.png",
        "secure_storage/encrypted.png",
        enc_key
    )

    dec_password = input("Enter DECRYPTION password: ")
    dec_key = generate_key(dec_password)

    decrypt_image(
        "secure_storage/encrypted.png",
        "decrypted_images/decrypted.png",
        dec_key
    )

    plot_histogram("input_images/sample.png", "Original Image Histogram")
    plot_histogram("secure_storage/encrypted.png", "Encrypted Image Histogram")



