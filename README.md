## Image Encryption
## Introduction
The Image Encryption using Pixel Manipulation project demonstrates how an image can be encrypted using a very simple technique. 
The program changes the RGB pixel values using a secret key so the final image becomes scrambled and unreadable.
This README is kept very simple so you can use it easily in school/college projects or GitHub.
--------------------------------------------------------------------------------------------------------------------------------------------------------------------
What Is Pixel-Based Encryption?
It is a method where:
- Every image is made of thousands of pixels
- Each pixel has 3 values: Red, Green, Blue
- We apply a simple formula to every pixel:
new_pixel = old_pixel XOR key

## Features
- Encrypt any JPG/PNG image
- Decrypt back to original
- Very fast
- Beginner-friendly
- Uses a simple XOR key
- Works with any size image

## Files Included
- encrypt.py — Encrypts the input image
- decrypt.py — Decrypts the encrypted image
- input.jpg — The original image
- encrypted.jpg — The scrambled output
- decrypted.jpg — Restored original image

## How the Program Works
1. Put input.jpg in the folder
2. encrypt.py reads pixels
3. Applies XOR with key
4. Saves encrypted.jpg
5. decrypt.py restores original
--------------------------------------------------------------------------------------------------------------------------------------------------------------------
## Python Code (encrypt.py)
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

## Python Code (decrypt.py)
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

--------------------------------------------------------------------------------------------------------------------------------------------------------------------
## Author
Jyotirmoy Mahapatra

