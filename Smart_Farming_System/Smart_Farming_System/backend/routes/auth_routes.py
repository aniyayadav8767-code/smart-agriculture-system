from flask import Blueprint, jsonify, request, session
from backend.services.auth_service import AuthService
from backend.middleware.auth_middleware import login_required

auth_routes_bp = Blueprint('auth_routes_api', __name__, url_prefix='/api/auth')

@auth_routes_bp.route('/login', methods=['POST'])
def login():
    """Authenticates credentials and stores user info in Flask session."""
    data = request.get_json(silent=True) or {}
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({
            "status": "error",
            "message": "Username and password are required."
        }), 400

    try:
        user = AuthService.authenticate_user(username, password)
        if not user:
            return jsonify({
                "status": "error",
                "message": "Invalid username or password."
            }), 401

        # Store in session
        session['user_id'] = user.id
        session['username'] = user.username
        session['role'] = user.role

        return jsonify({
            "status": "success",
            "message": "Login successful.",
            "data": user.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Server processing failure: {e}"
        }), 500

@auth_routes_bp.route('/logout', methods=['POST'])
def logout():
    """Clears the user session and logs the audit event."""
    username = session.get('username')
    if username:
        AuthService.logout_user(username)
    session.clear()
    
    return jsonify({
        "status": "success",
        "message": "Logout successful."
    }), 200

@auth_routes_bp.route('/me', methods=['GET'])
@login_required
def me():
    """Returns details of the currently logged-in session user."""
    return jsonify({
        "status": "success",
        "data": request.current_user.to_dict()
    }), 200
