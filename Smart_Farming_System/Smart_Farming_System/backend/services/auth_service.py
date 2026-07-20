from backend.extensions import db
from backend.models.user import User
from backend.utils import check_password, hash_password
from backend.services.system_log_service import SystemLogService

class AuthService:
    @staticmethod
    def authenticate_user(username: str, password: str) -> User:
        """Verifies credentials and returns the User object if successful."""
        if not username or not password:
            raise ValueError("Username and password are required.")
            
        user = User.query.filter_by(username=username).first()
        if not user:
            SystemLogService.log("AUTH", "WARNING", f"Failed login attempt for non-existent user '{username}'")
            return None
            
        if check_password(password, user.password_hash):
            SystemLogService.log("AUTH", "INFO", f"User '{username}' authenticated successfully.")
            return user
        else:
            SystemLogService.log("AUTH", "WARNING", f"Failed password validation for user '{username}'")
            return None

    @staticmethod
    def logout_user(username: str) -> bool:
        """Audit logs a user logout event."""
        if not username:
            return False
        SystemLogService.log("AUTH", "INFO", f"User '{username}' logged out.")
        return True
