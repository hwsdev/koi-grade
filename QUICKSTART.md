# Quick Start Guide

## Panduan Cepat Memulai Aplikasi Koi Fish Grade Classifier

### 1. Setup Environment

Buat virtual environment (opsional tapi direkomendasikan):

```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Jika ada error dengan TensorFlow di Windows, coba:
```bash
pip install tensorflow-cpu
```

### 3. Jalankan Aplikasi

```bash
streamlit run app.py
```

Aplikasi akan terbuka di browser pada `http://localhost:8501`

### 4. Menggunakan Aplikasi

#### Klasifikasi Ikan Koi:
1. Pilih menu "🏠 Klasifikasi" di sidebar
2. Upload gambar ikan koi (format JPG, JPEG, atau PNG)
3. Tunggu proses analisis
4. Lihat hasil:
   - Jenis ikan koi
   - Grade kualitas
   - Detail score dan fitur warna

#### Melihat Info Jenis Koi:
1. Pilih menu "📚 Info Jenis Koi"
2. Browse informasi tentang berbagai jenis ikan koi

#### Melihat Kriteria Grade:
1. Pilih menu "📊 Kriteria Grade"
2. Pelajari kriteria penilaian grade A, B, dan C

### 5. Tips Penggunaan

**Untuk hasil terbaik:**
- Gunakan gambar dengan pencahayaan baik
- Foto dari atas (bird's eye view)
- Pastikan ikan koi terlihat jelas
- Background kontras dengan warna ikan
- Hindari gambar blur atau gelap

**Format Gambar:**
- JPG/JPEG
- PNG
- Ukuran maksimal: 200MB (default Streamlit)
- Resolusi minimal: 224x224 pixels

### 6. Troubleshooting

**Aplikasi tidak bisa dijalankan:**
- Pastikan semua dependencies terinstall
- Cek versi Python (minimal 3.8)
- Coba reinstall requirements

**Error saat upload gambar:**
- Cek format file (harus JPG/PNG)
- Coba compress gambar jika terlalu besar
- Pastikan file tidak corrupt

**Hasil klasifikasi tidak akurat:**
- Versi saat ini menggunakan rule-based algorithm
- Untuk akurasi lebih baik, perlu training dengan dataset
- Pastikan kualitas gambar baik

### 7. Pengembangan Lanjutan

**Training Model Custom:**
1. Siapkan dataset gambar ikan koi
2. Organize sesuai struktur folder
3. Edit dan jalankan `train_model.py`
4. Replace rule-based classifier dengan trained model

**Menambah Fitur:**
- Edit file `app.py` untuk UI
- Tambah fungsi di `utils/` untuk processing
- Update `config/config.py` untuk konfigurasi

### 8. Struktur Project

```
koi-grade/
├── app.py                      # Aplikasi utama
├── config/
│   ├── config.py              # Konfigurasi
│   └── __init__.py
├── utils/
│   ├── image_processing.py    # Image processing functions
│   ├── model_utils.py         # Model & classifier
│   └── __init__.py
├── models/                     # Trained models
├── data/                       # Dataset
├── requirements.txt           # Dependencies
├── train_model.py            # Training script
└── README.md                 # Dokumentasi
```

### 9. Kontribusi

Untuk berkontribusi pada project ini:
1. Fork repository
2. Buat branch baru
3. Commit changes
4. Push ke branch
5. Submit pull request

### 10. Lisensi

Project ini bersifat open source untuk keperluan edukasi.

---

**Selamat mencoba! 🐟**

Jika ada pertanyaan atau masalah, jangan ragu untuk membuka issue atau hubungi developer.
