from PIL import Image
# Encrypted image ko open karo
img = Image.open("encrypted.jpg")
pixels = img.load()

width, height = img.size

# Pixel-wise decryption (same XOR key)
for x in range(width):
    for y in range(height):
        r, g, b = pixels[x, y]
        pixels[x, y] = (r ^ 100, g ^ 100, b ^ 100)

# Save as decrypted.jpg
img.save("decrypted.jpg")
print("Decryption Complete! Saved as decrypted.jpg")
