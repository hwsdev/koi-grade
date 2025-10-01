"""
Konfigurasi untuk aplikasi Koi Fish Grade Classifier
"""

# Jenis-jenis ikan koi yang didukung
KOI_TYPES = [
    "Kohaku",
    "Sanke",
    "Showa",
    "Asagi",
    "Shusui",
    "Tancho",
    "Ogon",
    "Utsuri",
    "Bekko",
    "Goromo"
]

# Grade ikan koi
KOI_GRADES = ["A", "B", "C"]

# Deskripsi setiap jenis koi
KOI_DESCRIPTIONS = {
    "Kohaku": "Ikan koi putih dengan pola merah (Hi). Salah satu varietas paling populer.",
    "Sanke": "Ikan koi putih dengan pola merah dan hitam (Sumi). Disebut juga Taisho Sanshoku.",
    "Showa": "Ikan koi hitam dengan pola merah dan putih. Warna dasar hitam membedakannya dari Sanke.",
    "Asagi": "Ikan koi dengan punggung biru/abu-abu dan perut merah/oranye.",
    "Shusui": "Versi dengan sisik besar dari Asagi, memiliki pola sisik yang unik.",
    "Tancho": "Ikan koi dengan bercak merah tunggal di kepala, melambangkan bendera Jepang.",
    "Ogon": "Ikan koi dengan warna metalik solid (emas, perak, platinum).",
    "Utsuri": "Ikan koi hitam dengan pola putih, merah, atau kuning.",
    "Bekko": "Ikan koi putih, merah, atau kuning dengan pola hitam kecil.",
    "Goromo": "Ikan koi dengan pola merah yang memiliki tepi ungu/biru gelap."
}

# Kriteria penilaian grade
GRADE_CRITERIA = {
    "A": {
        "description": "Grade A - Kualitas Tinggi",
        "criteria": [
            "Warna sangat cerah dan kontras tinggi",
            "Pola simetris dan seimbang",
            "Bentuk tubuh sempurna (fusiform)",
            "Sirip lengkap dan tidak cacat",
            "Ukuran minimal 30cm"
        ]
    },
    "B": {
        "description": "Grade B - Kualitas Sedang",
        "criteria": [
            "Warna cerah dengan kontras baik",
            "Pola cukup baik dengan sedikit ketidaksimetrisan",
            "Bentuk tubuh baik",
            "Sirip lengkap",
            "Ukuran minimal 20cm"
        ]
    },
    "C": {
        "description": "Grade C - Kualitas Standar",
        "criteria": [
            "Warna standar",
            "Pola kurang simetris",
            "Bentuk tubuh acceptable",
            "Cocok untuk pemula",
            "Ukuran bervariasi"
        ]
    }
}

# Ukuran gambar untuk model
IMAGE_SIZE = (224, 224)

# Path untuk model
MODEL_PATH = "models/"
TYPE_MODEL_NAME = "koi_type_classifier.h5"
GRADE_MODEL_NAME = "koi_grade_classifier.h5"

# Confidence threshold
CONFIDENCE_THRESHOLD = 0.6
