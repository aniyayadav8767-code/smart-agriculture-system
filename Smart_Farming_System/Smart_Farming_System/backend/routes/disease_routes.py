from flask import Blueprint, jsonify, request, current_app
from backend.services.disease_service import DiseaseService
from backend.middleware.auth_middleware import login_required
from backend.utils import allowed_file, save_uploaded_file
from backend.models.crop_image import CropImage

disease_routes_bp = Blueprint('disease_routes_api', __name__, url_prefix='/api')

@disease_routes_bp.route('/images/upload', methods=['POST'])
@login_required
def upload_image():
    """Validates the uploaded crop image, saves it, and stores the path in the database."""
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

        # Register Image Upload (Save metadata/path in database)
        crop_image = DiseaseService.save_crop_image(user_id, image_url)

        return jsonify({
            "status": "success",
            "message": "Image uploaded and registered successfully.",
            "data": crop_image.to_dict()
        }), 201
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Upload processing failure: {e}"
        }), 500

@disease_routes_bp.route('/images', methods=['GET'])
@login_required
def get_images():
    """Retrieves list of registered crop images."""
    limit = request.args.get('limit', 20, type=int)
    try:
        images = CropImage.query.order_by(CropImage.uploaded_at.desc()).limit(limit).all()
        return jsonify({
            "status": "success",
            "count": len(images),
            "data": [img.to_dict() for img in images]
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Failed querying images: {e}"
        }), 500

@disease_routes_bp.route('/diseases/history', methods=['GET'])
@login_required
def get_disease_history():
    """Retrieves previous crop disease diagnosis records."""
    limit = request.args.get('limit', 20, type=int)
    try:
        history = DiseaseService.get_disease_history(limit)
        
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
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Failed querying disease history: {e}"
        }), 500
