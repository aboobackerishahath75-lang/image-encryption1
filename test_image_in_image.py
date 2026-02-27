from steganography import hide_image_in_image, extract_image_from_image

hide_image_in_image(
    "input_images/sample.png",
    "input_images/sample2.jpeg",  # use any second image
    "secure_storage/stego_image.png"
)

print("Image hidden successfully.")

extract_image_from_image(
    "secure_storage/stego_image.png",
    "secure_storage/extracted_image.png"
)

print("Image extracted successfully.")
