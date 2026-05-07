import os
import cv2
import numpy as np
import uuid
from flask import Flask, render_template, request, send_from_directory, jsonify, url_for

"""
SqueezeImg - Image Compression Dashboard (Deployment Ready)
---------------------------------------------------------
Aplikasi Flask yang dioptimalkan untuk deployment di Render.
Kompatibel dengan Gunicorn dan lingkungan Linux.
"""

app = Flask(__name__)

# --- KONFIGURASI PATH ---
# Menggunakan relative path untuk kompatibilitas antar OS
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
COMPRESSED_FOLDER = os.path.join(BASE_DIR, 'compressed')

# Batasi ukuran upload (16 MB)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# --- INISIALISASI FOLDER ---
# Pastikan folder ada saat aplikasi dijalankan di server
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(COMPRESSED_FOLDER, exist_ok=True)

def get_file_size(file_path):
    """Menghitung ukuran file dalam unit KB."""
    try:
        return round(os.path.getsize(file_path) / 1024, 2)
    except:
        return 0

def analyze_color_distribution(img_ycrcb):
    """Menganalisis rata-rata intensitas warna pada channel Y, Cr, dan Cb."""
    y, cr, cb = cv2.split(img_ycrcb)
    return {
        'y_mean': round(float(np.mean(y)), 1),
        'cr_mean': round(float(np.mean(cr)), 1),
        'cb_mean': round(float(np.mean(cb)), 1)
    }

def compress_image_subsampling(input_path, output_path, quality=80):
    """
    Inti Algoritma: Chroma Subsampling 4:2:0
    Kompatibel dengan OpenCV-Headless di lingkungan server.
    """
    try:
        img = cv2.imread(input_path)
        if img is None:
            return False, "Gagal membaca gambar. Pastikan format valid.", {}

        h, w = img.shape[:2]
        orig_format = input_path.split('.')[-1].upper()

        # Konversi Ruang Warna
        img_ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
        stats = analyze_color_distribution(img_ycrcb)
        y, cr, cb = cv2.split(img_ycrcb)

        # Proses Subsampling (4:2:0)
        target_shape = (max(1, w // 2), max(1, h // 2))
        cr_sub = cv2.resize(cr, target_shape, interpolation=cv2.INTER_LINEAR)
        cb_sub = cv2.resize(cb, target_shape, interpolation=cv2.INTER_LINEAR)

        # Re-interpolasi
        cr_up = cv2.resize(cr_sub, (w, h), interpolation=cv2.INTER_LINEAR)
        cb_up = cv2.resize(cb_sub, (w, h), interpolation=cv2.INTER_LINEAR)

        # Merge & Re-convert
        merged = cv2.merge([y, cr_up, cb_up])
        final_img = cv2.cvtColor(merged, cv2.COLOR_YCrCb2BGR)

        # Save to JPEG
        encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), quality]
        success, buffer = cv2.imencode('.jpg', final_img, encode_param)
        
        if success:
            with open(output_path, 'wb') as f:
                f.write(buffer.tobytes())
            
            return True, None, {
                'resolution': f"{w} x {h}",
                'format': orig_format,
                'y_res': f"{w} x {h}",
                'chroma_res': f"{target_shape[0]} x {target_shape[1]}",
                'color_stats': stats,
                'subsampling': '4:2:0',
                'colorspace': 'YCrCb'
            }
        return False, "Encoding gagal.", {}
    except Exception as e:
        return False, str(e), {}

# --- ROUTES ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'image' not in request.files:
        return jsonify({'error': 'Tidak ada file diunggah'}), 400
    
    file = request.files['image']
    quality = int(request.form.get('quality', 80))
    
    if file.filename == '':
        return jsonify({'error': 'Nama file kosong'}), 400

    if file:
        ext = file.filename.rsplit('.', 1)[-1].lower()
        if ext not in ['jpg', 'jpeg', 'png']:
            return jsonify({'error': 'Format file tidak didukung (Gunakan JPG/PNG)'}), 400
            
        unique_id = str(uuid.uuid4())
        filename = f"{unique_id}.{ext}"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        compressed_filename = f"compressed_{unique_id}.jpg"
        compressed_path = os.path.join(COMPRESSED_FOLDER, compressed_filename)

        success, err, analysis = compress_image_subsampling(filepath, compressed_path, quality)

        if not success:
            return jsonify({'error': err}), 500

        orig_size = get_file_size(filepath)
        comp_size = get_file_size(compressed_path)
        reduction = round(((orig_size - comp_size) / orig_size) * 100, 2) if orig_size > 0 else 0

        return jsonify({
            'original_url': f"/uploads/{filename}",
            'compressed_url': f"/compressed/{compressed_filename}",
            'filename': compressed_filename,
            'orig_name': file.filename,
            'stats': {
                'original_size': orig_size,
                'compressed_size': comp_size,
                'reduction': reduction,
                'quality': quality,
                'visual_diff': "Minimal" if quality > 70 else "Sedang",
                'storage_status': "Optimized"
            },
            'analysis': analysis
        })

@app.route('/uploads/<filename>')
def get_upload(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route('/compressed/<filename>')
def get_compressed(filename):
    return send_from_directory(COMPRESSED_FOLDER, filename)

@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(COMPRESSED_FOLDER, filename, as_attachment=True)

# --- DEPLOYMENT CONFIG ---
if __name__ == '__main__':
    # Ambil port dari environment (Render) atau default 5000
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
