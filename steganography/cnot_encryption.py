# CNOT Encryption (XOR with key stream)
import numpy as np

def cnot_encrypt(image, key_stream):
    flat_img = image.flatten()
    encrypted = np.bitwise_xor(flat_img, key_stream[:flat_img.size])
    return encrypted.reshape(image.shape)

def cnot_decrypt(encrypted_img, key_stream):
    # XOR again to decrypt
    return cnot_encrypt(encrypted_img, key_stream)
