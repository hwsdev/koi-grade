"""
Fungsi-fungsi utility untuk image processing
"""

import cv2
import numpy as np
from PIL import Image
import io


def load_image(image_file):
    """
    Load image dari file upload
    
    Args:
        image_file: File upload dari Streamlit
    
    Returns:
        PIL Image
    """
    img = Image.open(image_file)
    return img


def preprocess_image(image, target_size=(224, 224)):
    """
    Preprocess image untuk model
    
    Args:
        image: PIL Image atau numpy array
        target_size: Tuple ukuran target (width, height)
    
    Returns:
        Preprocessed image array
    """
    # Convert PIL to numpy if needed
    if isinstance(image, Image.Image):
        img_array = np.array(image)
    else:
        img_array = image
    
    # Convert RGB if needed
    if len(img_array.shape) == 2:
        img_array = cv2.cvtColor(img_array, cv2.COLOR_GRAY2RGB)
    elif img_array.shape[2] == 4:
        img_array = cv2.cvtColor(img_array, cv2.COLOR_RGBA2RGB)
    
    # Resize
    img_resized = cv2.resize(img_array, target_size)
    
    # Normalize to [0, 1]
    img_normalized = img_resized.astype(np.float32) / 255.0
    
    return img_normalized


def enhance_image(image):
    """
    Enhance image untuk visualisasi lebih baik
    
    Args:
        image: PIL Image atau numpy array
    
    Returns:
        Enhanced image array
    """
    if isinstance(image, Image.Image):
        img_array = np.array(image)
    else:
        img_array = image
    
    # Convert to BGR for OpenCV
    if len(img_array.shape) == 3:
        img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
    else:
        img_bgr = img_array
    
    # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    l = clahe.apply(l)
    enhanced = cv2.merge([l, a, b])
    enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
    
    # Convert back to RGB
    enhanced_rgb = cv2.cvtColor(enhanced, cv2.COLOR_BGR2RGB)
    
    return enhanced_rgb


def extract_color_features(image):
    """
    Extract fitur warna dari image
    
    Args:
        image: numpy array (RGB)
    
    Returns:
        Dictionary dengan fitur warna
    """
    # Convert to different color spaces
    hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
    
    # Calculate mean colors
    mean_rgb = np.mean(image, axis=(0, 1))
    mean_hsv = np.mean(hsv, axis=(0, 1))
    
    # Calculate color dominance
    pixels = image.reshape(-1, 3)
    
    # Hitung dominasi warna
    red_pixels = np.sum((pixels[:, 0] > 100) & (pixels[:, 1] < 100) & (pixels[:, 2] < 100))
    white_pixels = np.sum(np.all(pixels > 200, axis=1))
    black_pixels = np.sum(np.all(pixels < 50, axis=1))
    
    total_pixels = pixels.shape[0]
    
    features = {
        "mean_red": float(mean_rgb[0]),
        "mean_green": float(mean_rgb[1]),
        "mean_blue": float(mean_rgb[2]),
        "mean_hue": float(mean_hsv[0]),
        "mean_saturation": float(mean_hsv[1]),
        "mean_value": float(mean_hsv[2]),
        "red_ratio": red_pixels / total_pixels,
        "white_ratio": white_pixels / total_pixels,
        "black_ratio": black_pixels / total_pixels
    }
    
    return features


def detect_fish_contour(image):
    """
    Deteksi kontur ikan dalam gambar
    
    Args:
        image: numpy array (RGB)
    
    Returns:
        Image dengan kontur dan bounding box
    """
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    
    # Apply threshold
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # Find contours
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Draw contours on original image
    img_with_contour = image.copy()
    
    if contours:
        # Find largest contour (assumed to be the fish)
        largest_contour = max(contours, key=cv2.contourArea)
        
        # Draw contour
        cv2.drawContours(img_with_contour, [largest_contour], -1, (0, 255, 0), 2)
        
        # Draw bounding box
        x, y, w, h = cv2.boundingRect(largest_contour)
        cv2.rectangle(img_with_contour, (x, y), (x + w, y + h), (255, 0, 0), 2)
    
    return img_with_contour
