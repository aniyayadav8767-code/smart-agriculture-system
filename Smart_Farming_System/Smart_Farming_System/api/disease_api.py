from flask import Blueprint, jsonify, request
from backend.app import db, config
from backend.utils import allowed_file, save_uploaded_file
from backend.disease_detection import detect_disease
import os

disease_api_bp = Blueprint('disease_api', __name__)

@disease_api_bp.route('/disease/upload', methods=['POST'])
def upload_disease_image():
    """Receives crop images, executes CNN classifiers, and returns disease labels."""
    # Check if files parameter is in the request (coming from Web upload or ESP32-CAM)
    if 'file' not in request.files:
        return jsonify({
            "status": "error",
            "message": "Multipart form must contain 'file' parameter."
        }), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({
            "status": "error",
            "message": "No file uploaded."
        }), 400
        
    if not allowed_file(file.filename):
        return jsonify({
            "status": "error",
            "message": "Invalid file type. Only JPG, JPEG, and PNG images are supported."
        }), 415

    try:
        # Save photo
        user_id = request.form.get('user_id', 1, type=int) # Default operator
        saved_relative_path = save_uploaded_file(file, config.UPLOAD_FOLDER)
        
        # Log entry in Crop_Images
        image_id = db.insert_crop_image(user_id, f"static/{saved_relative_path}")
        
        if not image_id:
            return jsonify({
                "status": "error",
                "message": "Failed logging image entry inside database repository."
            }), 500
            
        # Call AI/mock detector
        diagnosis = detect_disease(f"static/{saved_relative_path}")
        
        # Save results to Disease_Results
        db.insert_disease_result(
            image_id, 
            diagnosis['disease'], 
            diagnosis['confidence'], 
            diagnosis['recommendation']
        )
        
        # Raise alert if disease is found
        if "Healthy" not in diagnosis['disease']:
            db.insert_notification(
                "Disease Detected", 
                f"Diagnostic finding: {diagnosis['disease']} (Conf: {diagnosis['confidence']}%). Check reports.",
                "ALERT"
            )
            
        return jsonify({
            "status": "success",
            "image_id": image_id,
            "disease": diagnosis['disease'],
            "confidence": diagnosis['confidence'],
            "recommendation": diagnosis['recommendation'],
            "image_url": f"/static/{saved_relative_path}"
        }), 200
        
    except Exception as e:
        db.insert_system_log("DISEASE_API", "ERROR", f"Failed parsing upload metadata: {e}")
        return jsonify({
            "status": "error",
            "message": f"Inference engine failure: {e}"
        }), 500

@disease_api_bp.route('/disease/history', methods=['GET'])
def get_disease_history():
    """Retrieve historical records of crop diagnoses."""
    limit = request.args.get('limit', 20, type=int)
    # Join queries mapping crop images to disease classification
    query = """
        SELECT r.id, img.image_path, r.disease_name, r.confidence, r.status, r.recommendation, r.detected_at 
        FROM Disease_Results r 
        INNER JOIN Crop_Images img ON r.image_id = img.id 
        ORDER BY r.detected_at DESC 
        LIMIT %s
    """
    history = db.fetch_all(query, (limit,))
    return jsonify({
        "status": "success",
        "count": len(history),
        "data": history
    }), 200
