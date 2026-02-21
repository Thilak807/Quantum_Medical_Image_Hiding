# Watermark Embedding (MSQb + LSQb XOR)
import numpy as np

def embed_watermark(carrier_img, watermark_img):
    # Assume watermark is scrambled already
    carrier = carrier_img & 0b11111000  # Clear 3 LSB
    watermark = (watermark_img >> 5) & 0b00000111  # Take 3 MSB from watermark
    watermarked = carrier | watermark
    return watermarked
