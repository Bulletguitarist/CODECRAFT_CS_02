from PIL import Image

# Load Image
img = Image.open("task2/input.jpg")
pixels = img.load()

width, height = img.size

# Encryption Logic
for x in range(width):
    for y in range(height):
        r, g, b = pixels[x, y]
        
        # Encryption operations
        r = (r + 50) % 256
        g = (g ^ 123)
        b = 255 - b
        
        pixels[x, y] = (r, g, b)

# Save Encrypted Image
img.save("encrypted.jpg")
print("Encryption Complete! Saved as encrypted.jpg")
