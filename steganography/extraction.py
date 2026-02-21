# Steganography Extraction
import numpy as np

def extract_secret(stego_img):
    # Extract 2 LSB as secret bits
    secret_bits = stego_img & 0b00000011
    # Expand to 8-bit image (simulate)
    secret_img = secret_bits << 6
    return secret_img
