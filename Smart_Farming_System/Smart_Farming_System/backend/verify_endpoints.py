import os
import sys
import tempfile
import unittest
from io import BytesIO

# Ensure the root folder is in the python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.app import create_app
from backend.extensions import db
from backend.models import (
    User, SensorData, WeatherData, CropImage, 
    DiseaseResult, Prediction, IrrigationLog, Notification, SystemLog
)
from backend.utils import hash_password

class BackendVerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Create a temporary directory for file uploads
        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.upload_path = os.path.join(cls.temp_dir.name, 'uploads')
        os.makedirs(cls.upload_path, exist_ok=True)

        # Create a testing config
        from backend.config import Config
        class TestConfig(Config):
            TESTING = True
            SECRET_KEY = 'test-secret-key'
            UPLOAD_FOLDER = cls.upload_path
            # Check if MySQL is available; otherwise use in-memory SQLite for logic testing
            # We will try to test MySQL first
            SQLALCHEMY_DATABASE_URI = os.environ.get(
                'TEST_DATABASE_URL', 
                Config.SQLALCHEMY_DATABASE_URI
            )
            SQLALCHEMY_TRACK_MODIFICATIONS = False
            WTF_CSRF_ENABLED = False

        cls.app = create_app(TestConfig)
        cls.client = cls.app.test_client()
        cls.ctx = cls.app.app_context()
        cls.ctx.push()

        # Database initialization check
        try:
            db.create_all()
            cls.db_connected = True
            print("INFO: Database connection and table creation succeeded.")
        except Exception as e:
            print(f"WARNING: Initial DB connection failed ({e}). Re-trying with SQLite in-memory...")
            # Fallback to SQLite in-memory for testing logic
            TestConfig.SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
            cls.app = create_app(TestConfig)
            cls.client = cls.app.test_client()
            cls.ctx.pop()
            cls.ctx = cls.app.app_context()
            cls.ctx.push()
            db.create_all()
            cls.db_connected = True
            print("INFO: SQLite in-memory database initialized successfully.")

        # Seed a test operator user
        cls.test_username = 'test_operator'
        cls.test_email = 'operator@test.com'
        cls.test_password = 'operator_password123'
        
        user = User(
            username=cls.test_username,
            email=cls.test_email,
            password_hash=hash_password(cls.test_password),
            role='Operator'
        )
        db.session.add(user)
        db.session.commit()
        cls.test_user_id = user.id

    @classmethod
    def tearDownClass(cls):
        db.session.remove()
        db.drop_all()
        cls.ctx.pop()
        cls.temp_dir.cleanup()

    def test_01_db_tables_exist(self):
        """1. Verify all expected tables exist in the database."""
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        expected_tables = [
            'users', 'sensor_data', 'weather_data', 'crop_images', 
            'disease_results', 'predictions', 'irrigation_logs', 
            'notifications', 'system_logs'
        ]
        print(f"Logged tables in DB: {tables}")
        for t in expected_tables:
            self.assertIn(t, tables, f"Expected table '{t}' is missing.")

    def test_02_auth_workflow(self):
        """2. Verify Authentication REST endpoints (login, me, logout)."""
        # A. Verify 'me' requires auth
        response = self.client.get('/api/auth/me')
        self.assertEqual(response.status_code, 401)
        
        # B. Verify login with invalid credentials
        response = self.client.post('/api/auth/login', json={
            "username": self.test_username,
            "password": "wrong_password"
        })
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data['status'], 'error')

        # C. Verify login with valid credentials
        response = self.client.post('/api/auth/login', json={
            "username": self.test_username,
            "password": self.test_password
        })
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['status'], 'success')
        self.assertEqual(data['data']['username'], self.test_username)

        # D. Verify 'me' is now accessible (Session cookie should be sent automatically)
        response = self.client.get('/api/auth/me')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['data']['username'], self.test_username)

        # E. Verify logout
        response = self.client.post('/api/auth/logout')
        self.assertEqual(response.status_code, 200)
        
        # F. Verify 'me' is blocked again
        response = self.client.get('/api/auth/me')
        self.assertEqual(response.status_code, 401)

    def test_03_dashboard_summary(self):
        """3. Verify GET /api/dashboard."""
        # Login first
        self.client.post('/api/auth/login', json={
            "username": self.test_username,
            "password": self.test_password
        })
        
        response = self.client.get('/api/dashboard')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['status'], 'success')
        self.assertIn('sensors', data['data'])
        self.assertIn('weather', data['data'])
        self.assertIn('alerts', data['data'])
        self.assertIn('pump_status', data['data'])
        self.assertIn('crop_health', data['data'])

    def test_04_sensor_endpoints(self):
        """4. Verify Sensor endpoints: GET /api/sensors/latest, GET /api/sensors/history, POST /api/sensors."""
        # A. Ingest a valid telemetry (no authentication needed for nodes)
        response = self.client.post('/api/sensors', json={
            "node_id": "test_node_01",
            "temperature": 25.4,
            "humidity": 65.0,
            "soil_moisture": 45.0,
            "soil_temperature": 22.0,
            "light_intensity": 600.0,
            "water_level": 80.0
        })
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertEqual(data['status'], 'success')
        self.assertEqual(data['data']['node_id'], "test_node_01")

        # B. Ingest an invalid telemetry (bounds check validation)
        response = self.client.post('/api/sensors', json={
            "node_id": "test_node_01",
            "temperature": 25.4,
            "humidity": 120.0, # Out of range (0-100)
            "soil_moisture": 45.0,
            "soil_temperature": 22.0,
            "light_intensity": 600.0,
            "water_level": 80.0
        })
        self.assertEqual(response.status_code, 400)
        
        # C. Query latest telemetry
        response = self.client.get('/api/sensors/latest?node_id=test_node_01')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['data']['temperature'], 25.4)

        # D. Query history
        response = self.client.get('/api/sensors/history?limit=10')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertGreaterEqual(len(data['data']), 1)

    def test_05_weather_endpoints(self):
        """5. Verify Weather endpoints: GET /api/weather, GET /api/weather/history."""
        # A. Query latest weather
        response = self.client.get('/api/weather')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['status'], 'success')

        # B. Query history
        response = self.client.get('/api/weather/history')
        self.assertEqual(response.status_code, 200)

    def test_06_image_uploads_and_disease_endpoints(self):
        """6. Verify Disease endpoints: POST /api/images/upload, GET /api/images, GET /api/diseases/history."""
        # A. Upload image (simulated upload file)
        image_data = BytesIO(b"fake image binary content")
        response = self.client.post('/api/images/upload', data={
            'file': (image_data, 'chilli_leaf.jpg')
        }, content_type='multipart/form-data')
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertEqual(data['status'], 'success')
        self.assertIn('image_path', data['data'])
        self.assertTrue(data['data']['image_path'].startswith('/static/'))

        # B. List images
        response = self.client.get('/api/images')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertGreaterEqual(len(data['data']), 1)

        # C. Get disease history
        response = self.client.get('/api/diseases/history')
        self.assertEqual(response.status_code, 200)

    def test_07_prediction_endpoints(self):
        """7. Verify Prediction endpoints (placeholders): GET /api/predictions, GET /api/predictions/history."""
        response = self.client.get('/api/predictions/history')
        self.assertEqual(response.status_code, 200)

    def test_08_irrigation_endpoints(self):
        """8. Verify Irrigation endpoints: GET /api/pump/status, POST /api/pump/start, POST /api/pump/stop."""
        # A. Check pump status (should default to STOP)
        response = self.client.get('/api/pump/status?node_id=test_node_01')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['pump_state'], 'STOP')

        # B. Start pump
        response = self.client.post('/api/pump/start', json={
            "node_id": "test_node_01"
        })
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['pump_state'], 'START')

        # C. Check pump status (should now be START)
        response = self.client.get('/api/pump/status?node_id=test_node_01')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['pump_state'], 'START')

        # D. Stop pump
        response = self.client.post('/api/pump/stop', json={
            "node_id": "test_node_01"
        })
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['pump_state'], 'STOP')

    def test_09_notification_endpoints(self):
        """9. Verify Notification endpoints: GET /api/notifications, PUT /api/notifications/{id}/read."""
        # Seed a test notification
        from backend.services.notification_service import NotificationService
        notif = NotificationService.create_notification("Test Alert", "Test Alert Message", "ALERT")
        
        # A. Retrieve notifications
        response = self.client.get('/api/notifications?unread=true')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertGreaterEqual(len(data['data']), 1)

        # B. Mark notification as read
        response = self.client.put(f'/api/notifications/{notif.id}/read')
        self.assertEqual(response.status_code, 200)

        # C. Verify it's marked read in DB
        from backend.models.notification import Notification
        db_notif = Notification.query.get(notif.id)
        self.assertEqual(db_notif.is_read, 1)

if __name__ == '__main__':
    unittest.main()
