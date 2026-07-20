import os
from dotenv import load_dotenv

# Load environmental configs from root folder
basedir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    # Flask Key
    SECRET_KEY = os.environ.get('SECRET_KEY', 'btech-smart-farm-development-secret-key-12345')
    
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
    
    # SQLAlchemy configuration
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # OpenWeather settings
    OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY', '')
    OPENWEATHER_CITY = os.environ.get('OPENWEATHER_CITY', 'mumbai')
    
    # Optimal Threshold limits for notifications & pump rules
    TEMP_MIN = float(os.environ.get('TEMP_MIN', 20.0)) # chilli minimum temperature
    TEMP_MAX = float(os.environ.get('TEMP_MAX', 30.0)) # chilli maximum temperature
    HUMIDITY_MIN = float(os.environ.get('HUMIDITY_MIN', 60.0)) # chilli minimum humidity
    HUMIDITY_MAX = float(os.environ.get('HUMIDITY_MAX', 70.0)) # chilli maximum humidity
    SOIL_MOISTURE_MIN = float(os.environ.get('SOIL_MOISTURE_MIN', 40.0))
    SOIL_MOISTURE_MAX = float(os.environ.get('SOIL_MOISTURE_MAX', 60.0))
    SOIL_TEMP_MIN = float(os.environ.get('SOIL_TEMP_MIN', 20.0))
    SOIL_TEMP_MAX = float(os.environ.get('SOIL_TEMP_MAX', 25.0))
    WATER_LEVEL_MIN = float(os.environ.get('WATER_LEVEL_MIN', 20.0))
    LDR_MIN = int(os.environ.get('LDR_MIN', 200))
