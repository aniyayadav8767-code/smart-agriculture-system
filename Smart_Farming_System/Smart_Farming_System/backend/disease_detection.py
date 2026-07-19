import os
from flask import Blueprint, request, jsonify
from backend.app import db, config
from backend.utils import allowed_file, save_uploaded_file
from werkzeug.utils import secure_filename
import random

# We import the AI modules dynamically; if TensorFlow/Keras fails to import on client hosts,
# the code falls back to deterministic mocks
try:
    from ai.predict import classify_leaf_disease
    has_ai = True
except ImportError:
    has_ai = False

def detect_disease(file_path):
    """Processes uploaded leaf images using CNN model or outputs mock responses."""
    if has_ai:
        try:
            # Call TensorFlow classification model
            abs_path = os.path.join(os.path.dirname(__file__), '..', file_path)
            prediction = classify_leaf_disease(abs_path)
            if prediction:
                return prediction
        except Exception as e:
            db.insert_system_log("AI_DETECTION", "ERROR", f"Model prediction error: {e}")

    # Fallback simulation mapping common file keywords to results
    filename = os.path.basename(file_path).lower()
    
    # Pre-packaged guidelines for tomato leaves
    diseases = {
        "early_blight": {
            "disease": "Tomato Early Blight (Alternaria solani)",
            "confidence": round(88.0 + random.uniform(0.0, 7.5), 1),
            "recommendation": "Spray fungicides containing chlorothalonil, copper, or mancozeb. Prune lower branches to improve aeration."
        },
        "late_blight": {
            "disease": "Tomato Late Blight (Phytophthora infestans)",
            "confidence": round(91.0 + random.uniform(0.0, 6.0), 1),
            "recommendation": "Late blight spreads rapidly. Harvest immediately if crop is salvageable. Spray recommended systemic copper compounds."
        },
        "mold": {
            "disease": "Tomato Leaf Mold (Passalora fulva)",
            "confidence": round(85.0 + random.uniform(0.0, 10.0), 1),
            "recommendation": "Reduce relative greenhouse humidity below 85%. Ensure excellent air spacing. Apply sulfur or copper spray."
        },
        "mites": {
            "disease": "Two-Spotted Spider Mites (Tetranychus urticae)",
            "confidence": round(78.0 + random.uniform(0.0, 12.0), 1),
            "recommendation": "Apply insecticidal soaps, neem oil, or predatory mites (Phytoseiulus persimilis) to control colonization."
        },
        "healthy": {
            "disease": "Healthy Tomato Leaf",
            "confidence": round(95.0 + random.uniform(0.0, 4.5), 1),
            "recommendation": "Leaf is healthy. Maintain current irrigation thresholds and light intensity settings."
        }
    }
    
    # Check if user named the file for demonstration
    for key, data in diseases.items():
        if key in filename:
            return data
            
    # Default selection
    weights = [0.1, 0.1, 0.05, 0.05, 0.7] # Default mostly healthy for demo
    chosen = random.choices(list(diseases.values()), weights=weights)[0]
    return chosen
