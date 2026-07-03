from PIL import Image

# Encrypt Image
def encrypt_image(image_path, output_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_path)
    print("Image Encrypted Successfully!")

# Decrypt Image
def decrypt_image(image_path, output_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_path)
    print("Image Decrypted Successfully!")

key = 50

encrypt_image("images/original.jpg", "images/encrypted.jpg", key)
decrypt_image("images/encrypted.jpg", "images/decrypted.jpg", key)