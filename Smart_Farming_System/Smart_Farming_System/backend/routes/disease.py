from flask import Blueprint, jsonify, request, current_app
from backend.services.disease_service import DiseaseService
from backend.middleware.auth_middleware import token_required
from backend.utils import allowed_file, save_uploaded_file

disease_bp = Blueprint('disease_api', __name__, url_prefix='/api/disease')

@disease_bp.route('/upload', methods=['POST'])
@token_required
def upload_image():
    """Receives a leaf photo, registers upload, and logs placeholder disease result."""
    if 'file' not in request.files:
        return jsonify({
            "status": "error",
            "message": "Multipart form must contain 'file' parameter."
        }), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({
            "status": "error",
            "message": "No file selected for upload."
        }), 400

    if not allowed_file(file.filename):
        return jsonify({
            "status": "error",
            "message": "Invalid file type. Only PNG, JPG, and JPEG are supported."
        }), 415

    try:
        user_id = request.current_user.id
        upload_folder = current_app.config['UPLOAD_FOLDER']
        saved_relative_path = save_uploaded_file(file, upload_folder)
        image_url = f"/static/{saved_relative_path}"

        # Register Image Upload
        crop_image = DiseaseService.register_crop_image(user_id, image_url)
        
        # Placeholder diagnosis for Green Chilli (since TF/AI is not implemented in this phase)
        # In a real run, this would invoke the CNN classifier. Here, we mock a disease detection:
        diagnosis = {
            "disease_name": "Chilli Cercospora Leaf Spot",
            "confidence": 94.5,
            "recommendation": "Apply copper oxychloride or chlorothalonil fungicide immediately. Prune lower infected leaves, and avoid overhead irrigation to reduce humidity."
        }

        # Save classification result
        result = DiseaseService.save_disease_result(
            image_id=crop_image.id,
            disease_name=diagnosis['disease_name'],
            confidence=diagnosis['confidence'],
            recommendation=diagnosis['recommendation']
        )

        return jsonify({
            "status": "success",
            "image_id": crop_image.id,
            "image_url": image_url,
            "result": result.to_dict()
        }), 201
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Inference pipeline execution error: {e}"
        }), 500

@disease_bp.route('/history', methods=['GET'])
@token_required
def get_history():
    """Retrieves list of previous leaf diagnoses."""
    limit = request.args.get('limit', 20, type=int)
    history = DiseaseService.get_history(limit)
    
    # Format the joined result array into serializable dicts
    formatted_data = []
    for row in history:
        formatted_data.append({
            "id": row.id,
            "image_path": row.image_path,
            "disease_name": row.disease_name,
            "confidence": row.confidence,
            "status": row.status,
            "recommendation": row.recommendation,
            "detected_at": row.detected_at.strftime('%Y-%m-%d %H:%M:%S') if row.detected_at else None
        })

    return jsonify({
        "status": "success",
        "count": len(formatted_data),
        "data": formatted_data
    }), 200

@disease_bp.route('/resolve/<int:result_id>', methods=['POST'])
@token_required
def resolve_outbreak(result_id):
    """Flags an active disease finding alert as Resolved."""
    success = DiseaseService.resolve_disease(result_id)
    if not success:
        return jsonify({
            "status": "error",
            "message": f"Active disease result with ID {result_id} not found."
        }), 404
        
    return jsonify({
        "status": "success",
        "message": "Outbreak marked as resolved successfully."
    }), 200
