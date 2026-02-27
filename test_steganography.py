from steganography import hide_text_in_image, extract_text_from_image

# Test values
input_image = "input_images/sample.png"   # any normal image
output_image = "secure_storage/stego.png"
secret_text = "This is a secret message"
password = "test123"

# Hide text
hide_text_in_image(input_image, output_image, secret_text, password)
print("Text hidden successfully.")

# Extract text
extracted = extract_text_from_image(output_image, password)
print("Extracted text:", extracted)
