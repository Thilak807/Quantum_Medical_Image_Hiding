# Efficient Quantum Information Hiding for Remote Medical Image Sharing

## Project Overview
This project implements two quantum-inspired image security techniques for secure remote medical image sharing:

1. **Quantum Image Steganography**: Hides a secret medical image inside a cover image using NEQR, logistic chaotic map, CNOT encryption, and MSQb+LSQb embedding.
2. **Quantum Image Watermarking**: Embeds a watermark image inside a carrier image using Arnold's Cat Map, MSQb+LSQb XOR embedding, and key-based extraction.

---

## Folder Structure
```
Quantum_Medical_Image_Hiding/
├── main.py
├── requirements.txt
├── README.md
├── data/
│   ├── cover_images/
│   ├── secret_images/
│   └── watermark_images/
├── neqr/
│   ├── neqr_encoder.py
│   └── neqr_decoder.py
├── steganography/
│   ├── logistic_map.py
│   ├── cnot_encryption.py
│   ├── embedding.py
│   └── extraction.py
├── watermarking/
│   ├── arnold_map.py
│   ├── watermark_embed.py
│   └── watermark_extract.py
├── metrics/
│   ├── psnr.py
│   └── capacity.py
└── results/
    ├── stego_images/
    ├── watermarked_images/
    ├── extracted_images/
    └── logs/
```

---

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Place images in the `data/` folders.
3. Run the main workflow: `python main.py`

---

## Mathematical Formulas
- **NEQR Representation:**
  $|I\rangle = \frac{1}{2^n} \sum |C_i\rangle \otimes |i\rangle$
- **Logistic Map:**
  $h_{i+1} = \delta h_i (1 - h_i)$
- **Arnold Cat Map:**
  $(x', y') = (x+y, x+2y) \mod N$
- **PSNR:**
  $PSNR = 20 \log_{10}(\frac{MAX}{\sqrt{MSE}})$

---

## Example Outputs
- Stego image
- Extracted secret image
- Watermarked image
- Extracted watermark
- PSNR values
- Capacity results

---

## Results Table (Sample)
| Technique      | PSNR (dB) |
|---------------|-----------|
| Steganography |   ~46     |
| Watermarking  | 47–48     |

---

## Architecture Diagram
(Insert your architecture diagram here)

---

## References
- [Paper Title]
- [Qiskit Documentation](https://qiskit.org/)

---

## Viva Points
- NEQR-based quantum image representation
- Logistic chaotic map for encryption key
- CNOT-based encryption
- MSQb + LSQb XOR embedding
- 2-bit per pixel capacity
- PSNR ≈ 46–48 dB
- Secure medical image sharing framework
