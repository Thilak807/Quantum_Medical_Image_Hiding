# Watermark Extraction
import numpy as np

def extract_watermark(watermarked_img):
    # Extract 3 LSB as watermark bits
    watermark_bits = watermarked_img & 0b00000111
    # Expand to 8-bit image (simulate)
    watermark_img = watermark_bits << 5
    return watermark_img
