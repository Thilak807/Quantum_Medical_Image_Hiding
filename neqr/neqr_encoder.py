# NEQR Encoder
# Converts classical grayscale image to simulated NEQR quantum state
import numpy as np
import cv2

def image_to_neqr(image_path, target_shape=None):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Image not found: {image_path}")
    if target_shape is not None:
        img = cv2.resize(img, (target_shape[1], target_shape[0]), interpolation=cv2.INTER_AREA)
    # Simulate NEQR: store pixel values and positions
    neqr_state = []
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            pixel = img[i, j]
            pos = (i, j)
            neqr_state.append((pixel, pos))
    return neqr_state, img.shape
