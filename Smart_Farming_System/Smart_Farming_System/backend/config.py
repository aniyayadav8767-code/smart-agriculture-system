import os
from dotenv import load_dotenv

# Load environmental configs from root folder
basedir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    # Flask Key
    SECRET_KEY = os.environ.get('SECRET_KEY', 'default-btech-smart-farm-key')
    
    # Flask Folder definitions
    STATIC_FOLDER = os.path.join(basedir, 'static')
    TEMPLATE_FOLDER = os.path.join(basedir, 'templates')
    UPLOAD_FOLDER = os.path.join(STATIC_FOLDER, 'uploads')
    
    # DB credentials
    DB_HOST = os.environ.get('DB_HOST', 'localhost')
    DB_PORT = int(os.environ.get('DB_PORT', 3306))
    DB_USER = os.environ.get('DB_USER', 'root')
    DB_PASSWORD = os.environ.get('DB_PASSWORD', '')
    DB_NAME = os.environ.get('DB_NAME', 'smart_farming_db')
    
    # OpenWeather settings
    OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY', '')
    OPENWEATHER_CITY = os.environ.get('OPENWEATHER_CITY', 'mumbai')
    
    # Optimal Threshold limits for notifications & pump rules
    TEMP_MIN = float(os.environ.get('TEMP_MIN', 18.0))
    TEMP_MAX = float(os.environ.get('TEMP_MAX', 32.0))
    HUMIDITY_MIN = float(os.environ.get('HUMIDITY_MIN', 50.0))
    HUMIDITY_MAX = float(os.environ.get('HUMIDITY_MAX', 85.0))
    SOIL_MOISTURE_MIN = float(os.environ.get('SOIL_MOISTURE_MIN', 40.0))
    SOIL_MOISTURE_MAX = float(os.environ.get('SOIL_MOISTURE_MAX', 80.0))
    SOIL_TEMP_MIN = float(os.environ.get('SOIL_TEMP_MIN', 15.0))
    SOIL_TEMP_MAX = float(os.environ.get('SOIL_TEMP_MAX', 29.0))
    WATER_LEVEL_MIN = float(os.environ.get('WATER_LEVEL_MIN', 20.0))
    LDR_MIN = int(os.environ.get('LDR_MIN', 200))
    
    # TensorFlow AI parameters
    AI_MODEL_PATH = os.environ.get('AI_MODEL_PATH', os.path.join(basedir, 'ai', 'trained_model', 'tomato_disease_model.h5'))
    AI_LABELS_PATH = os.environ.get('AI_LABELS_PATH', os.path.join(basedir, 'ai', 'labels.txt'))
    AI_CONFIDENCE_THRESHOLD = float(os.environ.get('AI_CONFIDENCE_THRESHOLD', 0.65))
