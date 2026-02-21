import os

def ensure_directories():
    folders = [
        'data/cover_images',
        'data/secret_images',
        'data/watermark_images',
        'results/stego_images',
        'results/watermarked_images',
        'results/extracted_images',
        'results/logs',
    ]
    for folder in folders:
        os.makedirs(folder, exist_ok=True)


import cv2
import numpy as np
from neqr.neqr_encoder import image_to_neqr
from neqr.neqr_decoder import neqr_to_image
from steganography.logistic_map import logistic_key_stream
from steganography.cnot_encryption import cnot_encrypt, cnot_decrypt
from steganography.embedding import embed_secret
from steganography.extraction import extract_secret
from watermarking.arnold_map import arnold_map, arnold_inverse
from watermarking.watermark_embed import embed_watermark
from watermarking.watermark_extract import extract_watermark
from metrics.psnr import psnr
from metrics.capacity import embedding_capacity

def main():
    ensure_directories()
    # 1. Load images
    cover_path = 'data/cover_images/img01.jpg'
    secret_path = 'data/secret_images/img04.jpg'
    watermark_path = 'data/watermark_images/img08.jpg'
    cover_img = cv2.imread(cover_path, cv2.IMREAD_GRAYSCALE)
    secret_img = cv2.imread(secret_path, cv2.IMREAD_GRAYSCALE)
    watermark_img = cv2.imread(watermark_path, cv2.IMREAD_GRAYSCALE)
    if cover_img is None or secret_img is None or watermark_img is None:
        print('Please ensure all images exist in the data folders.')
        return


    # 2. Steganography embedding
    # Resize secret image to match cover image size
    if secret_img.shape != cover_img.shape:
        secret_img = cv2.resize(secret_img, (cover_img.shape[1], cover_img.shape[0]), interpolation=cv2.INTER_AREA)

    # NEQR encode secret image to match cover image shape
    neqr_state, padded_shape = image_to_neqr(secret_path, target_shape=cover_img.shape)
    secret_padded = neqr_to_image(neqr_state, padded_shape)
    key_stream = logistic_key_stream(0.5, 3.99, cover_img.size)
    encrypted_secret = cnot_encrypt(secret_padded, key_stream)
    stego_img = embed_secret(cover_img, encrypted_secret)
    cv2.imwrite('results/stego_images/stego.png', stego_img)

    # 3. Compute PSNR for stego
    psnr_stego = psnr(cover_img, stego_img)

    # 4. Extract secret image
    extracted = extract_secret(stego_img)
    decrypted_secret = cnot_decrypt(extracted, key_stream)
    cv2.imwrite('results/extracted_images/secret.png', decrypted_secret)

    # 5. Watermark embedding

    # Resize watermark to match cover image size
    watermark_resized = cv2.resize(watermark_img, (cover_img.shape[1], cover_img.shape[0]), interpolation=cv2.INTER_AREA)
    scrambled = arnold_map(watermark_resized, iterations=5)
    watermarked_img = embed_watermark(cover_img, scrambled)
    cv2.imwrite('results/watermarked_images/watermarked.png', watermarked_img)

    # 6. Extract watermark
    extracted_wm = extract_watermark(watermarked_img)
    descrambled = arnold_inverse(extracted_wm, iterations=5)
    cv2.imwrite('results/extracted_images/watermark.png', descrambled)

    # 7. Compute PSNR for watermarking
    psnr_wm = psnr(cover_img, watermarked_img)

    # 8. Print metrics
    print(f'Steganography PSNR: {psnr_stego:.2f} dB')
    print(f'Watermarking PSNR: {psnr_wm:.2f} dB')
    print('Embedding capacity:', embedding_capacity(cover_img.shape))

if __name__ == '__main__':
    main()
