from flask import Blueprint, jsonify, request
from backend.services.auth_service import AuthService
from backend.middleware.auth_middleware import generate_auth_token, token_required

auth_bp = Blueprint('auth_api', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """Registers a new user (Administrator/Operator/Viewer)."""
    data = request.get_json(silent=True) or {}
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    role = data.get('role', 'Operator')

    try:
        user = AuthService.register_user(username, email, password, role)
        return jsonify({
            "status": "success",
            "message": "User registered successfully.",
            "data": user.to_dict()
        }), 201
    except ValueError as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Server error: {e}"
        }), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Authenticates credentials and returns a signed token."""
    data = request.get_json(silent=True) or {}
    username = data.get('username')
    password = data.get('password')

    try:
        user = AuthService.authenticate_user(username, password)
        if not user:
            return jsonify({
                "status": "error",
                "message": "Invalid username or password."
            }), 401

        token = generate_auth_token(user.id)
        return jsonify({
            "status": "success",
            "message": "Login successful.",
            "token": token,
            "data": user.to_dict()
        }), 200
    except ValueError as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Server error: {e}"
        }), 500

@auth_bp.route('/me', methods=['GET'])
@token_required
def me():
    """Returns the details of the currently authenticated session user."""
    return jsonify({
        "status": "success",
        "data": request.current_user.to_dict()
    }), 200
