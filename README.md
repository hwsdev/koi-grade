# 🐟 Koi Fish Grade Classifier

Aplikasi berbasis web untuk mengklasifikasikan jenis ikan koi dan menentukan grade (kualitas) ikan koi menggunakan Python dan Streamlit.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## ✨ Fitur

- 🔍 **Klasifikasi Jenis Koi** - Identifikasi 10 jenis ikan koi populer
- ⭐ **Penilaian Grade** - Evaluasi kualitas (Grade A, B, C)
- 🎨 **Analisis Warna** - Ekstraksi fitur warna RGB dan HSV
- 🖼️ **Image Enhancement** - Peningkatan kualitas gambar otomatis
- 📊 **Detail Analytics** - Laporan lengkap dengan skor dan probabilitas
- 🌐 **Web Interface** - User-friendly dengan Streamlit
- 📱 **Responsive Design** - Dapat diakses dari berbagai device

## 🚀 Quick Start

### Instalasi Lokal

1. **Clone repository:**
```bash
git clone https://github.com/yourusername/koi-grade.git
cd koi-grade
```

2. **Buat virtual environment (opsional):**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Jalankan aplikasi:**
```bash
streamlit run app.py
```

5. **Buka browser:**
```
http://localhost:8501
```

### Docker (Alternative)

```bash
# Build dan run
docker build -t koi-grade .
docker run -p 8501:8501 koi-grade

# Atau dengan Docker Compose
docker-compose up -d
```

## 📁 Struktur Project

```
koi-grade/
├── app.py                      # ⭐ Aplikasi Streamlit utama
├── requirements.txt            # Dependencies
├── Dockerfile                  # Docker configuration
├── docker-compose.yml          # Docker Compose config
├── deploy.sh                   # Auto deployment script
│
├── config/
│   ├── __init__.py
│   └── config.py              # Konfigurasi aplikasi
│
├── utils/
│   ├── __init__.py
│   ├── image_processing.py    # Image processing functions
│   └── model_utils.py         # Classifier & grading logic
│
├── models/                     # Trained models (opsional)
├── data/                       # Dataset & samples
├── scripts/                    # Deployment & maintenance scripts
├── .streamlit/                 # Streamlit configuration
│
├── README.md                   # Dokumentasi utama
├── QUICKSTART.md              # Panduan cepat
├── DEPLOYMENT_UBUNTU.md       # Panduan deploy Ubuntu
├── DOCKER_DEPLOYMENT.md       # Panduan deploy Docker
└── PROJECT_SUMMARY.md         # Ringkasan project
```

## 🐠 Jenis Ikan Koi yang Didukung

1. **Kohaku** - Putih dengan pola merah
2. **Sanke** - Putih dengan merah dan hitam  
3. **Showa** - Hitam dengan merah dan putih
4. **Asagi** - Biru dengan merah/oranye
5. **Shusui** - Versi sisik besar dari Asagi
6. **Tancho** - Bercak merah tunggal di kepala
7. **Ogon** - Warna metalik solid
8. **Utsuri** - Hitam dengan pola putih/merah/kuning
9. **Bekko** - Putih/merah/kuning dengan hitam
10. **Goromo** - Pola merah dengan tepi ungu/biru

## ⭐ Sistem Grade

| Grade | Kualitas | Kriteria |
|-------|----------|----------|
| **A** | Tinggi | Warna sangat cerah, pola simetris sempurna, bentuk tubuh ideal |
| **B** | Sedang | Warna cerah, pola baik, beberapa ketidaksempurnaan minor |
| **C** | Standar | Warna standar, pola kurang simetris, cocok untuk pemula |

## 🛠️ Teknologi

- **Python 3.8+** - Bahasa pemrograman
- **Streamlit** - Framework web app
- **OpenCV** - Image processing
- **NumPy** - Numerical computing
- **Pillow** - Image handling
- **Pandas** - Data manipulation
- **Matplotlib** - Visualization
- **Scikit-learn** - Machine learning utilities

## 📖 Dokumentasi Lengkap

- 📄 [Quick Start Guide](QUICKSTART.md) - Panduan cepat memulai
- 🚀 [Ubuntu Deployment](DEPLOYMENT_UBUNTU.md) - Deploy ke Ubuntu Server
- 🐳 [Docker Deployment](DOCKER_DEPLOYMENT.md) - Deploy dengan Docker
- 📋 [Project Summary](PROJECT_SUMMARY.md) - Ringkasan lengkap project

## 🌐 Deployment ke Production

### Ubuntu Server

```bash
# Upload project ke server
scp -r koi-grade user@server:/opt/

# SSH ke server
ssh user@server

# Run automated deployment
cd /opt/koi-grade
sudo bash deploy.sh
```

**Lihat:** [DEPLOYMENT_UBUNTU.md](DEPLOYMENT_UBUNTU.md) untuk panduan lengkap

### Docker Deployment

```bash
# Build dan deploy
docker-compose up -d

# Check status
docker-compose ps
```

**Lihat:** [DOCKER_DEPLOYMENT.md](DOCKER_DEPLOYMENT.md) untuk panduan lengkap

## 💡 Cara Penggunaan

1. **Buka aplikasi** di browser
2. **Upload gambar** ikan koi (JPG/PNG)
3. **Tunggu analisis** selesai
4. **Lihat hasil:**
   - Jenis ikan koi terdeteksi
   - Grade kualitas
   - Detail score (brightness, contrast, symmetry)
   - Fitur warna (RGB, HSV, rasio warna)
   - Visualisasi kontur

## 📊 Tips untuk Hasil Terbaik

✅ **DO:**
- Gunakan foto dari atas (bird's eye view)
- Pencahayaan merata dan terang
- Background kontras dengan ikan
- Gambar fokus dan jelas
- Format JPG atau PNG

❌ **DON'T:**
- Gambar blur atau gelap
- Terlalu banyak refleksi air
- Multiple ikan dalam satu foto
- Gambar dari samping

## 🔮 Roadmap & Future Development

### Version 2.0 (Planned)
- [ ] Training model CNN dengan dataset real
- [ ] Support multiple koi detection
- [ ] Video input support
- [ ] Deteksi penyakit ikan koi
- [ ] Database untuk tracking koleksi
- [ ] Export laporan PDF
- [ ] REST API
- [ ] Mobile app

### Dataset & Training
- Kumpulkan dataset (1000+ gambar per kelas)
- Training dengan transfer learning
- Deploy trained model ke production

## 🤝 Contributing

Kontribusi sangat diterima! Cara berkontribusi:

1. Fork repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 🐛 Known Issues & Limitations

- ❗ Versi saat ini menggunakan **rule-based classification** (bukan deep learning)
- ❗ Akurasi terbatas untuk jenis koi yang mirip
- ❗ Hanya support **satu ikan per gambar**
- ❗ Sangat bergantung pada **kualitas pencahayaan**

## 📝 Changelog

### v1.0.0 (Oktober 2025)
- ✨ Initial release
- ✨ Basic classification & grading
- ✨ Web interface dengan Streamlit
- ✨ Deployment scripts untuk Ubuntu & Docker
- ✨ Dokumentasi lengkap

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

Created with ❤️ for Koi Fish Enthusiasts

## 📞 Support

Jika mengalami masalah:
- 📖 Baca [QUICKSTART.md](QUICKSTART.md)
- 🔍 Check [Issues](https://github.com/yourusername/koi-grade/issues)
- 💬 Buka issue baru untuk bug atau feature request

## 🙏 Acknowledgments

- Komunitas pecinta ikan koi Indonesia
- Streamlit team untuk framework yang luar biasa
- OpenCV contributors

---

**Version:** 1.0.0  
**Status:** Production Ready  
**Last Updated:** Oktober 2025

⭐ **Star this repo if you find it useful!**
