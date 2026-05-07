# SqueezeImg - Advanced Image Compression Dashboard

SqueezeImg adalah aplikasi berbasis web yang dirancang untuk melakukan kompresi gambar menggunakan teknik **Chroma Subsampling 4:2:0** pada ruang warna **YCrCb**. Aplikasi ini sangat cocok untuk kebutuhan akademik, demonstrasi pemrosesan citra, atau penggunaan sehari-hari untuk mengoptimalkan penyimpanan gambar tanpa banyak kehilangan kualitas visual.

## 🚀 Features

*   **Smart Compression**: Menggunakan metode Chroma Subsampling 4:2:0 (OpenCV).
*   **Detailed Analytics**: Analisis mendalam sebelum dan sesudah kompresi.
*   **Comparison Dashboard**: Perbandingan visual *side-by-side* dengan fitur hover-to-zoom.
*   **Automatic Narrative**: Penjelasan naratif otomatis berdasarkan efisiensi hasil kompresi.
*   **Technical Info**: Data resolusi channel Y, Cr, dan Cb secara transparan.
*   **Fast Download**: Hasil kompresi valid (.jpg) dan dapat langsung diunduh.

## 🛠️ Technologies Used

*   **Backend**: Python, Flask
*   **Image Processing**: OpenCV (Open Source Computer Vision Library), NumPy
*   **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (ES6+)
*   **Iconography**: FontAwesome

## 📂 Project Structure

```text
image-compression-app/
│
├── app.py              # Logika utama Flask & Algoritma Kompresi
├── requirements.txt    # Daftar dependensi library Python
├── README.md           # Dokumentasi proyek
├── .gitignore          # Konfigurasi file yang diabaikan Git
│
├── templates/          # Folder untuk file HTML
│   └── index.html      # UI Dashboard utama
│
├── static/             # Folder untuk aset statis
│   ├── style.css       # Desain UI (Modern Glassmorphism)
│   └── assets/         # Folder untuk icon/image pendukung
│
├── uploads/            # Folder penyimpanan file asli (Dibuat otomatis)
└── compressed/         # Folder penyimpanan hasil kompresi (Dibuat otomatis)
```

## ⚙️ Installation & Running

1. **Clone the repository** (atau download zip):
   ```bash
   git clone https://github.com/username/image-compression-app.git
   cd image-compression-app
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Access in browser**:
   Buka `http://127.0.0.1:5000` di browser Anda.

## 💡 How It Works (Chroma Subsampling)

Metode subsampling bekerja dengan memisahkan gambar menjadi komponen **Luminance (Y)** dan **Chrominance (Cr & Cb)**. 
1. Manusia lebih peka terhadap detail kecerahan daripada detail warna.
2. Aplikasi ini mengurangi resolusi channel warna (Cr dan Cb) menjadi 50% dari ukuran aslinya (4:2:0).
3. Hasilnya adalah pengurangan ukuran file yang signifikan (30% - 80%) dengan kualitas visual yang tetap terjaga di mata manusia.

## 📸 Screenshots

![Dashboard Overview](https://via.placeholder.com/800x450.png?text=Dashboard+Overview+Placeholder)
*Tampilan Utama SqueezeImg Dashboard*

---
Dibuat dengan ❤️ untuk komunitas pengolahan citra digital.
