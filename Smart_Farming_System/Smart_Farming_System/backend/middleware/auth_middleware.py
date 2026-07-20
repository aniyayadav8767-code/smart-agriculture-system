from functools import wraps
from flask import session, jsonify, request
from backend.models.user import User

def login_required(f):
    """Decorator to require session-based login for REST API routes."""
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({
                "status": "error",
                "message": "Authentication required. Please log in."
            }), 401
            
        current_user = User.query.get(session['user_id'])
        if not current_user:
            # Session exists but user was deleted in db
            session.clear()
            return jsonify({
                "status": "error",
                "message": "User session is invalid. Please log in again."
            }), 401

        # Attach authenticated user to request context
        request.current_user = current_user
        return f(*args, **kwargs)
        
    return decorated
