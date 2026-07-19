import os

try:
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    has_tf = True
except ImportError:
    has_tf = False

def create_tomato_cnn_model(num_classes=10, input_shape=(224, 224, 3)):
    """Defines a robust Convolutional Neural Network for Tomato Leaf Disease classification."""
    if not has_tf:
        print("[AI TRAINING ERROR] TensorFlow/Keras libraries not installed.")
        return None
        
    model = Sequential([
        # Block 1
        Conv2D(32, (3, 3), activation='relu', input_shape=input_shape),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        
        # Block 2
        Conv2D(64, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        
        # Block 3
        Conv2D(128, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        
        # Block 4
        Conv2D(256, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        
        # Fully Connected Classifier
        Flatten(),
        Dense(512, activation='relu'),
        Dropout(0.5),
        Dense(num_classes, activation='softmax')
    ])
    
    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model

def run_training_pipeline(dataset_dir, save_path, epochs=15, batch_size=32):
    """Loads image datasets, applies augmentations, and starts CNN training iterations."""
    if not has_tf:
        print("[AI CANNOT RUN] TensorFlow is required for compiling the CNN.")
        return
        
    print(f"[AI TRAINING] Initializing Datagen pipeline. Dataset Source: {dataset_dir}")
    
    # 1. Standard visual image augmentations
    datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.15,
        zoom_range=0.15,
        horizontal_flip=True,
        validation_split=0.2 # 80/20 train-test division
    )
    
    try:
        train_generator = datagen.flow_from_directory(
            dataset_dir,
            target_size=(224, 224),
            batch_size=batch_size,
            class_mode='categorical',
            subset='training'
        )
        
        val_generator = datagen.flow_from_directory(
            dataset_dir,
            target_size=(224, 224),
            batch_size=batch_size,
            class_mode='categorical',
            subset='validation'
        )
        
        # 2. Build model structure
        num_classes = len(train_generator.class_indices)
        model = create_tomato_cnn_model(num_classes=num_classes)
        
        print(f"[AI TRAINING] Starting CNN compiled training for {epochs} epochs...")
        # 3. Train Classifier
        model.fit(
            train_generator,
            validation_data=val_generator,
            epochs=epochs,
            verbose=1
        )
        
        # 4. Save compilation
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        model.save(save_path)
        print(f"[AI TRAINING SUCCESS] Saved model binary (.h5 format) to: {save_path}")
        
    except Exception as e:
        print(f"[AI TRAINING FAILURE] Error loading directories: {e}")

if __name__ == "__main__":
    # Local CLI runner configuration properties
    base_dir = os.path.dirname(os.path.abspath(__file__))
    source_dir = os.path.join(base_dir, 'dataset')
    export_path = os.path.join(base_dir, 'trained_model', 'tomato_disease_model.h5')
    
    # Setup dummy directory structure if missing
    if not os.path.exists(source_dir):
        os.makedirs(source_dir)
        print(f"[AI INFO] Created dataset directory {source_dir}. Put crop leaf training sub-folders inside.")
        
    print("[AI CLI] Run 'python ai/train_model.py' to start training pipeline once data is populated.")
