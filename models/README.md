# Models Directory

Folder ini untuk menyimpan trained models:
- koi_type_classifier.h5 - Model untuk klasifikasi jenis koi
- koi_grade_classifier.h5 - Model untuk grading koi

## Training Model

Untuk melatih model custom:

```python
# TODO: Implementasi training script
# Gunakan TensorFlow/Keras atau PyTorch
```

## Model Architecture

Model yang direkomendasikan:
- Transfer learning dengan MobileNetV2 atau EfficientNet
- Input size: 224x224x3
- Output: Softmax layer untuk klasifikasi multi-class

## Catatan
Model files (.h5, .pkl) tidak dicommit ke repository karena ukurannya besar.
