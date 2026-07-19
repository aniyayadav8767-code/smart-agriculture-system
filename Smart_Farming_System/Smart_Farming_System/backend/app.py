import os
from flask import Flask, render_template

# Initialize static config variables
from backend.config import Config
from backend.database import DatabaseConnection

config = Config()
db = DatabaseConnection(config)

def create_app():
    # Instantiate Flask specifying root level resources
    app = Flask(
        __name__,
        static_folder=config.STATIC_FOLDER,
        template_folder=config.TEMPLATE_FOLDER
    )
    
    app.config.from_object(config)
    
    # Enable session duration
    app.config['PERMANENT_SESSION_LIFETIME'] = 3600
    
    # 404 Custom Renderer
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('404.html'), 404
        
    # Import and register pages Blueprints
    from backend.routes import routes_bp
    from backend.auth import auth_bp
    
    app.register_blueprint(routes_bp)
    app.register_blueprint(auth_bp)
    
    # Import and register API Blueprints
    from api.sensor_api import sensor_api_bp
    from api.weather_api import weather_api_bp
    from api.disease_api import disease_api_bp
    from api.irrigation_api import irrigation_api_bp
    from api.prediction_api import prediction_api_bp

    app.register_blueprint(sensor_api_bp)
    app.register_blueprint(weather_api_bp)
    app.register_blueprint(disease_api_bp)
    app.register_blueprint(irrigation_api_bp)
    app.register_blueprint(prediction_api_bp)
    
    # Log successful launch
    db.insert_system_log("SYSTEM", "INFO", "Flask server initiated successfully.")
    
    return app

# Development testing runtime listener
if __name__ == '__main__':
    app = create_app()
    # Build uploads directory if not present
    if not os.path.exists(config.UPLOAD_FOLDER):
        os.makedirs(config.UPLOAD_FOLDER)
    app.run(host='0.0.0.0', port=5000, debug=True)
