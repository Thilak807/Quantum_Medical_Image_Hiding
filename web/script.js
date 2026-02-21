// This is a placeholder JS file. To make the web page functional, you need a backend (Flask/FastAPI) to handle uploads and run the Python code.
// The following code is for UI demo only.

document.getElementById('uploadForm').onsubmit = async function(e) {
    e.preventDefault();
    const form = document.getElementById('uploadForm');
    const formData = new FormData(form);
    const response = await fetch('/run', {
        method: 'POST',
        body: formData
    });
    if (!response.ok) {
        alert('Error processing images.');
        return;
    }
    const data = await response.json();
    document.getElementById('results').style.display = 'block';
    document.getElementById('stegoImg').src = data.stego;
    document.getElementById('secretImg').src = data.secret;
    document.getElementById('watermarkedImg').src = data.watermarked;
    document.getElementById('watermarkImg').src = data.watermark;
    document.getElementById('psnrStego').innerText = 'Steganography PSNR: ' + data.psnr_stego;
    document.getElementById('psnrWatermark').innerText = 'Watermarking PSNR: ' + data.psnr_watermark;
    document.getElementById('capacity').innerText = 'Embedding capacity: ' + data.capacity + ' bits';
};
