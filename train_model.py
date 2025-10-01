"""
Training script untuk model klasifikasi jenis koi
(Template untuk pengembangan selanjutnya)
"""

import os
import numpy as np
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.preprocessing.image import ImageDataGenerator


def create_koi_type_model(num_classes, input_shape=(224, 224, 3)):
    """
    Create model untuk klasifikasi jenis koi
    
    Args:
        num_classes: Jumlah kelas/jenis koi
        input_shape: Shape input gambar
    
    Returns:
        Keras model
    """
    # Load pre-trained MobileNetV2
    base_model = MobileNetV2(
        input_shape=input_shape,
        include_top=False,
        weights='imagenet'
    )
    
    # Freeze base model
    base_model.trainable = False
    
    # Build model
    inputs = keras.Input(shape=input_shape)
    x = base_model(inputs, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(128, activation='relu')(x)
    x = layers.Dropout(0.2)(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)
    
    model = keras.Model(inputs, outputs)
    
    return model


def train_koi_type_classifier(train_dir, val_dir, epochs=50, batch_size=32):
    """
    Train model klasifikasi jenis koi
    
    Args:
        train_dir: Directory training data
        val_dir: Directory validation data
        epochs: Jumlah epoch
        batch_size: Batch size
    
    Returns:
        Trained model
    """
    # Data augmentation
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        zoom_range=0.2,
        fill_mode='nearest'
    )
    
    val_datagen = ImageDataGenerator(rescale=1./255)
    
    # Load data
    train_generator = train_datagen.flow_from_directory(
        train_dir,
        target_size=(224, 224),
        batch_size=batch_size,
        class_mode='categorical'
    )
    
    val_generator = val_datagen.flow_from_directory(
        val_dir,
        target_size=(224, 224),
        batch_size=batch_size,
        class_mode='categorical'
    )
    
    num_classes = train_generator.num_classes
    
    # Create model
    model = create_koi_type_model(num_classes)
    
    # Compile
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # Callbacks
    callbacks = [
        keras.callbacks.EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=5,
            min_lr=1e-7
        ),
        keras.callbacks.ModelCheckpoint(
            'models/koi_type_classifier_best.h5',
            monitor='val_accuracy',
            save_best_only=True
        )
    ]
    
    # Train
    history = model.fit(
        train_generator,
        epochs=epochs,
        validation_data=val_generator,
        callbacks=callbacks
    )
    
    return model, history


def create_koi_grade_model(num_grades=3, input_shape=(224, 224, 3)):
    """
    Create model untuk grading koi
    
    Args:
        num_grades: Jumlah grade (default: 3 untuk A, B, C)
        input_shape: Shape input gambar
    
    Returns:
        Keras model
    """
    # Similar architecture to type classifier
    base_model = MobileNetV2(
        input_shape=input_shape,
        include_top=False,
        weights='imagenet'
    )
    
    base_model.trainable = False
    
    inputs = keras.Input(shape=input_shape)
    x = base_model(inputs, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(64, activation='relu')(x)
    x = layers.Dropout(0.2)(x)
    outputs = layers.Dense(num_grades, activation='softmax')(x)
    
    model = keras.Model(inputs, outputs)
    
    return model


if __name__ == "__main__":
    """
    Cara menggunakan:
    
    1. Siapkan data dengan struktur:
       data/raw/train/
           ├── Kohaku/
           ├── Sanke/
           ├── Showa/
           └── ...
       
       data/raw/val/
           ├── Kohaku/
           ├── Sanke/
           └── ...
    
    2. Jalankan:
       python train_model.py
    """
    
    print("Training script template")
    print("Untuk training, uncomment kode di bawah dan siapkan dataset")
    
    # Uncomment untuk training
    # train_dir = "data/raw/train"
    # val_dir = "data/raw/val"
    # 
    # if os.path.exists(train_dir) and os.path.exists(val_dir):
    #     print("Starting training...")
    #     model, history = train_koi_type_classifier(train_dir, val_dir)
    #     model.save('models/koi_type_classifier.h5')
    #     print("Training completed!")
    # else:
    #     print("Error: Train/validation directories not found")
