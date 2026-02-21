import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from flask import Flask, render_template, request, send_from_directory, jsonify, send_file
import os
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

UPLOAD_FOLDER = 'web/uploads'
RESULTS_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), 'results'))

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)

from flask import send_file
app = Flask(__name__, static_folder=os.path.abspath(os.path.join(os.path.dirname(__file__))), template_folder=os.path.abspath(os.path.join(os.path.dirname(__file__))))
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# Serve index.html for root and any unknown path (SPA style)
@app.route('/')
def index():
    return send_file(os.path.join(app.static_folder, 'index.html'))

@app.route('/<path:path>')
def static_proxy(path):
    file_path = os.path.join(app.static_folder, path)
    if os.path.isfile(file_path):
        return send_file(file_path)
    else:
        return send_file(os.path.join(app.static_folder, 'index.html'))

@app.route('/run', methods=['POST'])
def run_quantum_hiding():
    # Save uploaded files
    cover = request.files['cover']
    secret = request.files['secret']
    watermark = request.files['watermark']
    cover_path = os.path.join(UPLOAD_FOLDER, 'cover.jpg')
    secret_path = os.path.join(UPLOAD_FOLDER, 'secret.jpg')
    watermark_path = os.path.join(UPLOAD_FOLDER, 'watermark.jpg')
    cover.save(cover_path)
    secret.save(secret_path)
    watermark.save(watermark_path)

    # Load images
    cover_img = cv2.imread(cover_path, cv2.IMREAD_GRAYSCALE)
    secret_img = cv2.imread(secret_path, cv2.IMREAD_GRAYSCALE)
    watermark_img = cv2.imread(watermark_path, cv2.IMREAD_GRAYSCALE)
    # Resize secret and watermark to match cover
    if secret_img.shape != cover_img.shape:
        secret_img = cv2.resize(secret_img, (cover_img.shape[1], cover_img.shape[0]), interpolation=cv2.INTER_AREA)
    if watermark_img.shape != cover_img.shape:
        watermark_img = cv2.resize(watermark_img, (cover_img.shape[1], cover_img.shape[0]), interpolation=cv2.INTER_AREA)

    # Steganography
    neqr_state, padded_shape = image_to_neqr(secret_path, target_shape=cover_img.shape)
    secret_padded = neqr_to_image(neqr_state, padded_shape)
    key_stream = logistic_key_stream(0.5, 3.99, cover_img.size)
    encrypted_secret = cnot_encrypt(secret_padded, key_stream)
    stego_img = embed_secret(cover_img, encrypted_secret)
    stego_path = os.path.join(RESULTS_FOLDER, 'stego.png')
    cv2.imwrite(stego_path, stego_img)

    # Extract secret
    extracted = extract_secret(stego_img)
    decrypted_secret = cnot_decrypt(extracted, key_stream)
    extracted_secret_path = os.path.join(RESULTS_FOLDER, 'secret.png')
    cv2.imwrite(extracted_secret_path, decrypted_secret)

    # Watermarking
    scrambled = arnold_map(watermark_img, iterations=5)
    watermarked_img = embed_watermark(cover_img, scrambled)
    watermarked_path = os.path.join(RESULTS_FOLDER, 'watermarked.png')
    cv2.imwrite(watermarked_path, watermarked_img)

    # Extract watermark
    extracted_wm = extract_watermark(watermarked_img)
    descrambled = arnold_inverse(extracted_wm, iterations=5)
    extracted_wm_path = os.path.join(RESULTS_FOLDER, 'watermark.png')
    cv2.imwrite(extracted_wm_path, descrambled)

    # Metrics
    psnr_stego = psnr(cover_img, stego_img)
    psnr_wm = psnr(cover_img, watermarked_img)
    capacity = embedding_capacity(cover_img.shape)

    return jsonify({
        'stego': '/results/stego.png',
        'secret': '/results/secret.png',
        'watermarked': '/results/watermarked.png',
        'watermark': '/results/watermark.png',
        'psnr_stego': f'{psnr_stego:.2f} dB',
        'psnr_watermark': f'{psnr_wm:.2f} dB',
        'capacity': capacity
    })


# Serve results folder as static at /results/
@app.route('/results/<path:filename>')
def get_result_image(filename):
    return send_from_directory(RESULTS_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)
