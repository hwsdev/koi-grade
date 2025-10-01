# PROJECT SUMMARY - Koi Fish Grade Classifier

## 📋 Ringkasan Project

Project ini adalah aplikasi berbasis web untuk mengklasifikasikan jenis ikan koi dan menentukan grade kualitasnya menggunakan Python dan Streamlit.

## 🎯 Fitur Utama

1. **Klasifikasi Jenis Koi** - Mengidentifikasi 10 jenis ikan koi populer
2. **Penilaian Grade** - Menilai kualitas ikan (Grade A, B, atau C)
3. **Analisis Visual** - Image enhancement dan deteksi kontur
4. **Analisis Warna** - Ekstraksi fitur warna RGB dan HSV
5. **Interface User-Friendly** - Mudah digunakan dengan Streamlit

## 📁 Struktur Project

```
koi-grade/
├── app.py                      # ⭐ Aplikasi Streamlit utama
├── requirements.txt            # Dependencies Python
├── README.md                   # Dokumentasi lengkap
├── QUICKSTART.md              # Panduan cepat
├── .gitignore                 # Git ignore rules
├── train_model.py             # Template training model
│
├── config/
│   ├── __init__.py
│   └── config.py              # Konfigurasi (jenis koi, grade, dll)
│
├── utils/
│   ├── __init__.py
│   ├── image_processing.py    # Fungsi pemrosesan gambar
│   └── model_utils.py         # Classifier dan grader
│
├── models/
│   └── README.md              # Info tentang models
│
└── data/
    └── README.md              # Info tentang dataset
```

## 🚀 Cara Menjalankan

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Jalankan Aplikasi
```bash
streamlit run app.py
```

### Step 3: Buka Browser
Aplikasi akan otomatis terbuka di `http://localhost:8501`

## 🐟 Jenis Ikan Koi yang Didukung

1. **Kohaku** - Putih dengan pola merah
2. **Sanke** - Putih dengan merah dan hitam
3. **Showa** - Hitam dengan merah dan putih
4. **Asagi** - Biru dengan merah
5. **Shusui** - Versi sisik besar dari Asagi
6. **Tancho** - Bercak merah di kepala
7. **Ogon** - Warna metalik solid
8. **Utsuri** - Hitam dengan pola putih/merah/kuning
9. **Bekko** - Putih/merah/kuning dengan hitam
10. **Goromo** - Pola merah dengan tepi ungu/biru

## ⭐ Sistem Grading

### Grade A - Kualitas Tinggi
- Warna sangat cerah dan kontras tinggi
- Pola simetris dan seimbang
- Bentuk tubuh sempurna
- Sirip lengkap tanpa cacat

### Grade B - Kualitas Sedang
- Warna cerah dengan kontras baik
- Pola cukup baik dengan sedikit ketidaksimetrisan
- Bentuk tubuh baik
- Sirip lengkap

### Grade C - Kualitas Standar
- Warna standar
- Pola kurang simetris
- Bentuk tubuh acceptable
- Cocok untuk pemula

## 🛠️ Teknologi yang Digunakan

- **Python 3.8+** - Bahasa pemrograman
- **Streamlit** - Framework web app
- **OpenCV** - Image processing
- **NumPy** - Numerical computing
- **Pillow** - Image handling
- **TensorFlow** - (Opsional) Untuk training model ML

## 📊 Cara Kerja Aplikasi

1. **Upload Gambar** - User upload foto ikan koi
2. **Preprocessing** - Resize dan normalisasi gambar
3. **Feature Extraction** - Ekstrak fitur warna (RGB, HSV, rasio warna)
4. **Classification** - Prediksi jenis koi berdasarkan fitur
5. **Grading** - Evaluasi kualitas berdasarkan brightness, contrast, symmetry
6. **Display Results** - Tampilkan hasil dengan detail analisis

## 🎨 Fitur Analisis

### Tab 1: Deskripsi
- Informasi tentang jenis koi yang terdeteksi
- Kriteria grade yang didapat

### Tab 2: Detail Score
- Breakdown komponen penilaian
- Probabilitas setiap jenis koi

### Tab 3: Fitur Warna
- Nilai rata-rata RGB
- Rasio warna (putih, merah, hitam)
- HSV values

### Tab 4: Deteksi Kontur
- Visualisasi kontur ikan
- Bounding box otomatis

## 🔮 Pengembangan Selanjutnya

### Versi 2.0 (Rencana):
- [ ] Training model CNN dengan dataset real
- [ ] Support video input
- [ ] Deteksi multiple koi dalam satu gambar
- [ ] Deteksi penyakit ikan koi
- [ ] Database untuk tracking koleksi
- [ ] Export laporan PDF
- [ ] REST API
- [ ] Mobile app version

### Dataset & Training:
- Kumpulkan dataset gambar koi (minimal 1000 gambar per kelas)
- Anotasi manual untuk ground truth
- Train menggunakan transfer learning (MobileNetV2/EfficientNet)
- Evaluasi dengan validation set
- Deploy trained model

## 💡 Tips Penggunaan

**Untuk Hasil Terbaik:**
- ✅ Gunakan foto dari atas (bird's eye view)
- ✅ Pencahayaan yang baik dan merata
- ✅ Background kontras dengan ikan
- ✅ Ikan koi terlihat jelas dan fokus
- ❌ Hindari gambar blur atau gelap
- ❌ Hindari terlalu banyak refleksi air

## 🐛 Known Limitations

1. **Rule-Based Classification**: Versi saat ini menggunakan algoritma rule-based, bukan machine learning. Akurasi terbatas.

2. **Single Fish Detection**: Hanya support satu ikan per gambar.

3. **Lighting Sensitivity**: Hasil sangat bergantung pada kualitas pencahayaan.

4. **No Real Training**: Model belum di-train dengan dataset real koi fish.

## 📝 Catatan Penting

- Versi ini adalah **MVP (Minimum Viable Product)**
- Klasifikasi menggunakan **heuristic/rule-based approach**
- Untuk produksi, perlu **training dengan dataset real**
- Akurasi akan meningkat signifikan dengan deep learning model

## 🤝 Kontribusi

Project ini open source dan terbuka untuk kontribusi:
- Bug reports
- Feature requests
- Code improvements
- Dataset contribution
- Documentation

## 📞 Support

Jika mengalami masalah:
1. Cek QUICKSTART.md untuk troubleshooting
2. Pastikan semua dependencies terinstall
3. Cek versi Python (minimal 3.8)
4. Baca error messages dengan teliti

## 📜 License

MIT License - Free to use for educational purposes

---

**Created with ❤️ for Koi Fish Enthusiasts**

Version: 1.0.0  
Last Updated: Oktober 2025  
Status: Development/MVP
