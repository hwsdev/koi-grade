"""
Aplikasi Streamlit untuk Klasifikasi Jenis dan Grade Ikan Koi
"""

import streamlit as st
import numpy as np
from PIL import Image
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.config import (
    KOI_TYPES, KOI_GRADES, KOI_DESCRIPTIONS, 
    GRADE_CRITERIA, IMAGE_SIZE, CONFIDENCE_THRESHOLD
)
from utils.image_processing import (
    load_image, preprocess_image, enhance_image,
    extract_color_features, detect_fish_contour
)
from utils.model_utils import KoiClassifier, KoiGrader


# Konfigurasi halaman
st.set_page_config(
    page_title="Koi Fish Grade Classifier",
    page_icon="🐟",
    layout="wide",
    initial_sidebar_state="expanded"
)


def main():
    """Fungsi utama aplikasi"""
    
    # Header
    st.title("🐟 Koi Fish Grade Classifier")
    st.markdown("""
    Aplikasi ini dapat mengidentifikasi **jenis ikan koi** dan menentukan **grade kualitas** ikan koi Anda.
    Upload gambar ikan koi untuk memulai analisis.
    """)
    
    # Sidebar
    with st.sidebar:
        st.header("📋 Informasi")
        
        # Pilihan menu
        menu = st.radio(
            "Menu",
            ["🏠 Klasifikasi", "📚 Info Jenis Koi", "📊 Kriteria Grade", "ℹ️ Tentang"]
        )
        
        st.markdown("---")
        st.markdown("### 🎯 Jenis Koi yang Didukung")
        for koi_type in KOI_TYPES[:5]:
            st.markdown(f"- {koi_type}")
        st.markdown(f"*dan {len(KOI_TYPES) - 5} jenis lainnya*")
    
    # Routing menu
    if menu == "🏠 Klasifikasi":
        classification_page()
    elif menu == "📚 Info Jenis Koi":
        koi_info_page()
    elif menu == "📊 Kriteria Grade":
        grade_criteria_page()
    else:
        about_page()


def classification_page():
    """Halaman klasifikasi utama"""
    
    st.header("Klasifikasi Ikan Koi")
    
    # Upload gambar
    uploaded_file = st.file_uploader(
        "Upload gambar ikan koi",
        type=["jpg", "jpeg", "png"],
        help="Upload gambar ikan koi dengan format JPG, JPEG, atau PNG"
    )
    
    if uploaded_file is not None:
        # Load dan tampilkan gambar original
        image = load_image(uploaded_file)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📷 Gambar Original")
            st.image(image, use_container_width=True)
        
        # Proses gambar
        with st.spinner("🔍 Menganalisis gambar..."):
            # Preprocess
            img_array = np.array(image)
            preprocessed = preprocess_image(image, IMAGE_SIZE)
            
            # Extract features
            color_features = extract_color_features(img_array)
            
            # Initialize models
            classifier = KoiClassifier()
            grader = KoiGrader()
            
            # Predict type
            koi_type, type_confidence, type_probs = classifier.predict_type(
                preprocessed, color_features
            )
            
            # Predict grade
            grade, grade_confidence, grade_scores = grader.predict_grade(
                preprocessed, color_features, koi_type
            )
        
        with col2:
            st.subheader("🎨 Gambar Enhanced")
            enhanced = enhance_image(img_array)
            st.image(enhanced, use_container_width=True)
        
        # Hasil klasifikasi
        st.markdown("---")
        st.header("📊 Hasil Analisis")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                label="🐠 Jenis Koi",
                value=koi_type,
                help="Jenis ikan koi yang terdeteksi"
            )
            st.progress(type_confidence)
            st.caption(f"Confidence: {type_confidence*100:.1f}%")
        
        with col2:
            st.metric(
                label="⭐ Grade",
                value=f"Grade {grade}",
                help="Kualitas ikan koi"
            )
            st.progress(grade_confidence)
            st.caption(f"Confidence: {grade_confidence*100:.1f}%")
        
        with col3:
            st.metric(
                label="📈 Overall Score",
                value=f"{grade_scores['overall']*100:.1f}",
                help="Skor keseluruhan kualitas"
            )
            st.progress(grade_scores['overall'])
            st.caption("Berdasarkan berbagai kriteria")
        
        # Detail hasil
        st.markdown("---")
        
        tab1, tab2, tab3, tab4 = st.tabs([
            "📝 Deskripsi", "📊 Detail Score", "🎨 Fitur Warna", "🔍 Deteksi Kontur"
        ])
        
        with tab1:
            st.subheader(f"Tentang {koi_type}")
            st.info(KOI_DESCRIPTIONS.get(koi_type, "Deskripsi tidak tersedia"))
            
            st.subheader(f"Grade {grade} - {GRADE_CRITERIA[grade]['description']}")
            st.write("**Kriteria:**")
            for criterion in GRADE_CRITERIA[grade]['criteria']:
                st.markdown(f"✓ {criterion}")
        
        with tab2:
            st.subheader("Detail Penilaian")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Komponen Score:**")
                st.metric("💡 Brightness", f"{grade_scores['brightness']*100:.1f}%")
                st.metric("🌈 Contrast", f"{grade_scores['contrast']*100:.1f}%")
                st.metric("⚖️ Symmetry", f"{grade_scores['symmetry']*100:.1f}%")
            
            with col2:
                st.write("**Probabilitas Jenis:**")
                # Sort and show top 5
                sorted_probs = sorted(
                    type_probs.items(), 
                    key=lambda x: x[1], 
                    reverse=True
                )[:5]
                
                for koi, prob in sorted_probs:
                    st.write(f"{koi}: {prob*100:.1f}%")
                    st.progress(prob)
        
        with tab3:
            st.subheader("Analisis Fitur Warna")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Nilai Rata-rata RGB:**")
                st.write(f"🔴 Red: {color_features['mean_red']:.1f}")
                st.write(f"🟢 Green: {color_features['mean_green']:.1f}")
                st.write(f"🔵 Blue: {color_features['mean_blue']:.1f}")
            
            with col2:
                st.write("**Rasio Warna:**")
                st.write(f"⚪ White: {color_features['white_ratio']*100:.1f}%")
                st.write(f"🔴 Red: {color_features['red_ratio']*100:.1f}%")
                st.write(f"⚫ Black: {color_features['black_ratio']*100:.1f}%")
        
        with tab4:
            st.subheader("Deteksi Kontur Ikan")
            try:
                contour_img = detect_fish_contour(img_array)
                st.image(contour_img, use_container_width=True)
                st.caption("Garis hijau: kontur ikan | Kotak biru: bounding box")
            except Exception as e:
                st.warning("Tidak dapat mendeteksi kontur otomatis")
    
    else:
        # Instruksi
        st.info("👆 Upload gambar ikan koi untuk memulai klasifikasi")
        
        st.markdown("### 💡 Tips untuk hasil terbaik:")
        st.markdown("""
        - Gunakan gambar dengan pencahayaan yang baik
        - Pastikan ikan koi terlihat jelas
        - Hindari gambar yang terlalu blur
        - Foto dari atas (bird's eye view) lebih baik
        - Background kontras dengan ikan
        """)


def koi_info_page():
    """Halaman informasi jenis koi"""
    
    st.header("📚 Informasi Jenis Ikan Koi")
    
    st.markdown("""
    Ikan koi (Cyprinus rubrofuscus) adalah ikan hias yang berasal dari Jepang. 
    Berikut adalah jenis-jenis ikan koi yang umum:
    """)
    
    # Tampilkan info setiap jenis
    for i, koi_type in enumerate(KOI_TYPES):
        with st.expander(f"{i+1}. {koi_type}"):
            st.write(KOI_DESCRIPTIONS.get(
                koi_type, 
                "Deskripsi tidak tersedia"
            ))


def grade_criteria_page():
    """Halaman kriteria penilaian grade"""
    
    st.header("📊 Kriteria Penilaian Grade")
    
    st.markdown("""
    Grade ikan koi ditentukan berdasarkan beberapa faktor utama:
    - Kualitas warna (brightness dan saturation)
    - Pola dan simetri
    - Bentuk tubuh
    - Kondisi sirip
    - Ukuran
    """)
    
    # Tampilkan setiap grade
    for grade in KOI_GRADES:
        st.subheader(f"⭐ {GRADE_CRITERIA[grade]['description']}")
        
        st.markdown("**Kriteria:**")
        for criterion in GRADE_CRITERIA[grade]['criteria']:
            st.markdown(f"- {criterion}")
        
        st.markdown("---")


def about_page():
    """Halaman tentang aplikasi"""
    
    st.header("ℹ️ Tentang Aplikasi")
    
    st.markdown("""
    ### Koi Fish Grade Classifier
    
    Aplikasi ini dikembangkan untuk membantu para pecinta ikan koi dalam:
    - Mengidentifikasi jenis ikan koi
    - Menilai kualitas/grade ikan koi
    - Memahami karakteristik berbagai jenis ikan koi
    
    ### 🛠️ Teknologi yang Digunakan
    - **Python** - Bahasa pemrograman
    - **Streamlit** - Framework web app
    - **OpenCV** - Image processing
    - **NumPy** - Numerical computing
    - **PIL/Pillow** - Image handling
    
    ### 📝 Catatan
    Versi saat ini menggunakan algoritma rule-based untuk klasifikasi.
    Untuk hasil yang lebih akurat, model dapat dilatih menggunakan deep learning
    dengan dataset ikan koi yang lebih besar.
    
    ### 🎯 Pengembangan Selanjutnya
    - Training model dengan CNN (Convolutional Neural Network)
    - Menambah jenis ikan koi yang didukung
    - Deteksi penyakit ikan koi
    - Database untuk tracking koleksi ikan
    - Export laporan analisis
    
    ### 📧 Kontak
    Untuk pertanyaan dan saran, silakan hubungi developer.
    
    ---
    
    **Version:** 1.0.0  
    **Last Updated:** Oktober 2025
    """)


if __name__ == "__main__":
    main()
