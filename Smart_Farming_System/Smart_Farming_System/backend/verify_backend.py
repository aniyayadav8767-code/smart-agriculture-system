import sys
import os

# Ensure the root folder is in the python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    print("Step 1: Importing create_app from backend.app...")
    from backend.app import create_app
    print("SUCCESS: create_app imported successfully.")

    print("\nStep 2: Importing Extensions...")
    from backend.extensions import db, migrate, cors
    print("SUCCESS: extensions imported successfully.")

    print("\nStep 3: Importing Models...")
    from backend.models import (
        User, SensorData, WeatherData, CropImage, 
        DiseaseResult, Prediction, IrrigationLog, Notification, SystemLog
    )
    print("SUCCESS: All SQLAlchemy models imported successfully.")

    print("\nStep 4: Importing Services...")
    from backend.services import (
        AuthService, SensorService, WeatherService, DiseaseService,
        PredictionService, IrrigationService, NotificationService, DashboardService, SystemLogService
    )
    print("SUCCESS: All database services imported successfully.")

    print("\nStep 5: Instantiating Flask Application...")
    app = create_app()
    print("SUCCESS: Flask application instance created successfully.")

    print("\nStep 6: Pushing application context...")
    with app.app_context():
        # Check database configurations
        db_uri = app.config.get('SQLALCHEMY_DATABASE_URI')
        print(f"INFO: SQLALCHEMY_DATABASE_URI configured as: {db_uri}")
        print("SUCCESS: Pushed application context and verified configuration.")

    print("\nALL FOUNDATION CHECKS PASSED SUCCESSFULLY!")
    sys.exit(0)

except Exception as e:
    print(f"\nERROR: Verification failed with exception: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
