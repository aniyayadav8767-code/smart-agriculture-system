from datetime import datetime
from backend.extensions import db
from backend.models.irrigation_log import IrrigationLog
from backend.services.system_log_service import SystemLogService

class IrrigationService:
    @staticmethod
    def get_pump_status(node_id: str = None) -> str:
        """Retrieves the current state of the irrigation valve pump (START or STOP)."""
        query = IrrigationLog.query
        if node_id:
            query = query.filter_by(node_id=node_id)
        latest_log = query.order_by(IrrigationLog.logged_at.desc()).first()
        return latest_log.action if latest_log else "STOP"

    @staticmethod
    def update_pump_status(node_id: str, action: str, source: str) -> IrrigationLog:
        """Logs a new pump START/STOP action event, automatically calculating running duration on shutdown."""
        if action not in ['START', 'STOP']:
            raise ValueError("Action must be 'START' or 'STOP'.")
        if source not in ['MANUAL', 'AUTOMATIC', 'RULE_ENGINE']:
            raise ValueError("Source must be 'MANUAL', 'AUTOMATIC', or 'RULE_ENGINE'.")

        duration = 0
        if action == 'STOP':
            duration = IrrigationService._calculate_running_duration(node_id)

        log = IrrigationLog(
            node_id=node_id,
            action=action,
            source=source,
            duration_seconds=duration
        )

        try:
            db.session.add(log)
            db.session.commit()
            SystemLogService.log("IRRIGATION_SERVICE", "INFO", f"Updated pump status to '{action}' for node '{node_id}' via {source}")
            return log
        except Exception as e:
            db.session.rollback()
            SystemLogService.log("IRRIGATION_SERVICE", "ERROR", f"Failed saving pump log: {e}")
            raise RuntimeError(f"Database error: {e}")

    @staticmethod
    def get_logs(node_id: str = None, limit: int = 20):
        """Retrieves historical pump command entries."""
        query = IrrigationLog.query
        if node_id:
            query = query.filter_by(node_id=node_id)
        return query.order_by(IrrigationLog.logged_at.desc()).limit(limit).all()

    @staticmethod
    def _calculate_running_duration(node_id: str) -> int:
        """Helper to find the time delta since the last pump START event."""
        start_log = IrrigationLog.query.filter_by(node_id=node_id, action='START')\
                                      .order_by(IrrigationLog.logged_at.desc())\
                                      .first()
        if not start_log:
            return 0
            
        delta = datetime.utcnow() - start_log.logged_at
        return int(delta.total_seconds())
