import os
import logging
from logging.handlers import RotatingFileHandler
from flask import Flask, jsonify

from backend.config import Config
from backend.extensions import db, migrate, cors
from backend.routes import (
    auth_routes_bp, dashboard_routes_bp, sensor_routes_bp, weather_routes_bp, 
    disease_routes_bp, prediction_routes_bp, irrigation_routes_bp, notification_routes_bp
)

def create_app(config_class=Config):
    # Instantiate Flask
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize Extensions
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)
    
    # Setup Logging
    setup_logging(app)
    
    # Register REST API Blueprints
    app.register_blueprint(auth_routes_bp)
    app.register_blueprint(dashboard_routes_bp)
    app.register_blueprint(sensor_routes_bp)
    app.register_blueprint(weather_routes_bp)
    app.register_blueprint(disease_routes_bp)
    app.register_blueprint(prediction_routes_bp)
    app.register_blueprint(irrigation_routes_bp)
    app.register_blueprint(notification_routes_bp)
    
    # Centralized Error Handlers
    register_error_handlers(app)
    
    # Log startup success
    app.logger.info("Modular REST API Backend Foundation initialized successfully.")
    
    return app

def setup_logging(app):
    """Configures centralized logging to console and rotating log file."""
    log_dir = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'logs')
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
        
    log_file = os.path.join(log_dir, 'app.log')
    file_handler = RotatingFileHandler(log_file, maxBytes=10 * 1024 * 1024, backupCount=5)
    file_handler.setLevel(logging.INFO)
    
    formatter = logging.Formatter('[%(asctime)s] %(levelname)s in %(module)s: %(message)s')
    file_handler.setFormatter(formatter)
    
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)

def register_error_handlers(app):
    """Registers global error handlers returning standard REST JSON responses."""
    
    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({
            "status": "error",
            "message": "Bad request parameter validations."
        }), 400

    @app.errorhandler(401)
    def unauthorized(error):
        return jsonify({
            "status": "error",
            "message": "Unauthorized access token or credentials."
        }), 401

    @app.errorhandler(403)
    def forbidden(error):
        return jsonify({
            "status": "error",
            "message": "Forbidden operation."
        }), 403

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "status": "error",
            "message": "Requested resource not found."
        }), 404

    @app.errorhandler(415)
    def unsupported_media_type(error):
        return jsonify({
            "status": "error",
            "message": "Unsupported media format."
        }), 415

    @app.errorhandler(500)
    def internal_server(error):
        app.logger.error(f"Internal Server Error: {error}")
        return jsonify({
            "status": "error",
            "message": "Internal server processing failure."
        }), 500
        
# Development runtime listener
if __name__ == '__main__':
    app = create_app()
    # Create upload target directory if missing
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    app.run(host='0.0.0.0', port=5000, debug=True)
