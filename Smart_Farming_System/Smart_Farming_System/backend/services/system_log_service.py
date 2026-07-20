from backend.extensions import db
from backend.models.system_log import SystemLog

class SystemLogService:
    @staticmethod
    def log(module_name: str, log_level: str, message: str) -> SystemLog:
        """Saves a diagnostic event into the system logs table."""
        try:
            log = SystemLog(module_name=module_name, log_level=log_level, message=message)
            db.session.add(log)
            db.session.commit()
            return log
        except Exception as e:
            db.session.rollback()
            # Fallback to console print if db write fails
            print(f"[SYSTEM LOG FAILED] Module: {module_name}, Level: {log_level}, Msg: {message}, Error: {e}")
            return None

    @staticmethod
    def get_logs(limit: int = 100):
        """Retrieves historical system logs sorted by creation date."""
        return SystemLog.query.order_by(SystemLog.created_at.desc()).limit(limit).all()
