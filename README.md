# SqueezeImg - Professional Image Compression Dashboard

SqueezeImg adalah aplikasi web berbasis Python (Flask) dan OpenCV yang mengimplementasikan teknik **Chroma Subsampling 4:2:0** untuk optimasi penyimpanan gambar. Proyek ini siap di-*deploy* ke layanan seperti Render.

## 🚀 Features

*   **Chroma Subsampling (4:2:0)**: Optimasi cerdas dengan meminimalkan data warna tanpa merusak detail pencahayaan.
*   **Deep Analysis Dashboard**: Perbandingan teknis ukuran file, rasio kompresi, dan metadata.
*   **Visual Comparison**: Preview *Before vs After* dengan fitur *hover-to-zoom*.
*   **Automatic Analysis**: Narasi otomatis berdasarkan hasil efisiensi kompresi.
*   **Deployment Ready**: Kompatibel dengan Render, Gunicorn, dan Linux environment.

## 🛠️ Technologies Used

*   **Backend**: Flask, OpenCV (Headless), NumPy
*   **Production Server**: Gunicorn
*   **Frontend**: HTML5, CSS3, JavaScript

## 📂 Project Structure

```text
KompresiPython/
├── app.py              # Konfigurasi Flask (Production Ready)
├── requirements.txt    # Dependensi (Termasuk Gunicorn & OpenCV-Headless)
├── runtime.txt         # Versi Python (3.11.9)
├── .gitignore          # Pengaturan Git (Ignore uploads/cache)
├── README.md           # Dokumentasi & Panduan Deployment
├── templates/          # UI HTML
└── static/             # CSS & Assets
```

## ⚙️ Local Installation

1.  **Clone the repository**:
    ```bash
    git clone <your-repo-link>
    cd KompresiPython
    ```
2.  **Install requirements**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run locally**:
    ```bash
    python app.py
    ```

## 🌐 Deploy on Render

Aplikasi ini dirancang untuk kemudahan deployment di [Render](https://render.com/).

1.  **GitHub**: Push seluruh folder `KompresiPython` ke repository GitHub Anda.
2.  **Render Dashboard**:
    - Pilih **New > Web Service**.
    - Hubungkan repository GitHub Anda.
    - Gunakan pengaturan berikut:
        - **Runtime**: `Python 3`
        - **Build Command**: `pip install -r requirements.txt`
        - **Start Command**: `gunicorn app:app`
3.  **Environment Variables**:
    - Tambahkan `PORT` (Opsional, Render akan mengaturnya secara otomatis).

## 💡 Subsampling Theory

Dalam ruang warna **YCrCb**, mata manusia jauh lebih peka terhadap **Luminance (Y)** daripada **Chrominance (Cr/Cb)**. Aplikasi ini membuang sebagian data warna dengan subsampling 4:2:0, menghasilkan file yang jauh lebih ringan namun tetap terlihat tajam.

---
Dibuat untuk keperluan akademik dan pengolahan citra digital.
