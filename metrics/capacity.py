# Capacity Calculation

def embedding_capacity(image_shape, bits_per_pixel=2):
    h, w = image_shape
    return h * w * bits_per_pixel
