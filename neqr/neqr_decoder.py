# NEQR Decoder
# Converts simulated NEQR quantum state back to classical image
import numpy as np

def neqr_to_image(neqr_state, shape):
    img = np.zeros(shape, dtype=np.uint8)
    for pixel, pos in neqr_state:
        img[pos[0], pos[1]] = pixel
    return img
