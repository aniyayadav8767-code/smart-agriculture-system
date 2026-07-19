import numpy as np

try:
    import cv2
    has_cv = True
except ImportError:
    has_cv = False

try:
    from PIL import Image
    has_pil = True
except ImportError:
    has_pil = False

def preprocess_image_path(image_path, target_size=(224, 224)):
    """Loads and reshapes pictures into a normalized NumPy tensor layer."""
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image resource '{image_path}' not found on server.")
        
    if has_cv:
        # Load via OpenCV (BGR -> RGB)
        img = cv2.imread(image_path)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        resized = cv2.resize(img_rgb, target_size)
        normalized = resized.astype(np.float32) / 255.0
        # Expand dims to represent batch (1, 224, 224, 3)
        return np.expand_dims(normalized, axis=0)
        
    elif has_pil:
        # Fallback to PIL
        img = Image.open(image_path)
        resized = img.resize(target_size)
        img_arr = np.array(resized)
        normalized = img_arr.astype(np.float32) / 255.0
        # Check channels
        if len(normalized.shape) == 2: # Grayscale -> RGB expansion
            normalized = np.stack((normalized,)*3, axis=-1)
        return np.expand_dims(normalized, axis=0)
        
    else:
        raise RuntimeError("Image preprocessing packages OpenCV and Pillow are missing. Install with 'pip install opencv-python Pillow'.")
import os
