# Steganography Embedding (MSQb + LSQb)
import numpy as np

def embed_secret(cover_img, secret_img):
    # Use 2 MSQb from cover, 3 LSQb from secret
    cover = cover_img & 0b11111100  # Clear 2 LSB
    secret = (secret_img >> 5) & 0b00000011  # Take 2 MSB from secret
    stego = cover | secret
    return stego
