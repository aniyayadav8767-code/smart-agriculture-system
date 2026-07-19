import mysql.connector
from mysql.connector import Error
import sys
import os
import json
from datetime import datetime, timedelta

class DatabaseConnection:
    def __init__(self, app_config=None):
        self.config = app_config
        self.connection = None
        self.mock_active = False

        if app_config:
            self.host = app_config.DB_HOST
            self.user = app_config.DB_USER
            self.password = app_config.DB_PASSWORD
            self.database = app_config.DB_NAME
            self.port = app_config.DB_PORT
            try:
                self.connection = mysql.connector.connect(
                    host=self.host,
                    user=self.user,
                    password=self.password,
                    database=self.database,
                    port=self.port
                )
                print("[DATABASE] Successfully connected to MySQL database.")
            except Error as e:
                print(f"[DATABASE] MySQL connect failed: {e}. Activating mock mockups fallback.")
                self.mock_active = True
        else:
            self.mock_active = True

        if self.mock_active:
            self._init_mock_data()

    def _init_mock_data(self):
        """Initializes runtime mock memory variables to serve requests when MySQL is offline."""
        self.mock_users = [
            {"id": 1, "username": "admin", "email": "admin@smartfarming.com", "role": "Administrator", "password_hash": "$2b$12$T9Nn3K.VkvfJ1Qlh58L2BOm1N30bNl18Xm.H8bC5F6yQ1m5fJbOfe"},
            {"id": 2, "username": "operator", "email": "operator@smartfarming.com", "role": "Operator", "password_hash": "$2b$12$T9Nn3K.VkvfJ1Qlh58L2BOm1N30bNl18Xm.H8bC5F6yQ1m5fJbOfe"}
        ]
        
        self.mock_sensors = [
            {"id": 1, "node_id": "esp8266_node_01", "temperature": 24.5, "humidity": 62.0, "soil_moisture": 45.5, "soil_temperature": 21.0, "light_intensity": 450.0, "water_level": 85.0, "recorded_at": (datetime.now() - timedelta(hours=4)).strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 2, "node_id": "esp8266_node_01", "temperature": 26.2, "humidity": 59.5, "soil_moisture": 43.2, "soil_temperature": 22.5, "light_intensity": 680.0, "water_level": 84.5, "recorded_at": (datetime.now() - timedelta(hours=3)).strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 3, "node_id": "esp8266_node_01", "temperature": 28.0, "humidity": 55.0, "soil_moisture": 41.0, "soil_temperature": 24.0, "light_intensity": 820.0, "water_level": 84.0, "recorded_at": (datetime.now() - timedelta(hours=2)).strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 4, "node_id": "esp8266_node_01", "temperature": 29.5, "humidity": 51.2, "soil_moisture": 38.4, "soil_temperature": 25.5, "light_intensity": 910.0, "water_level": 83.2, "recorded_at": (datetime.now() - timedelta(hours=1)).strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 5, "node_id": "esp8266_node_01", "temperature": 27.8, "humidity": 56.8, "soil_moisture": 55.0, "soil_temperature": 23.4, "light_intensity": 340.0, "water_level": 95.0, "recorded_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')},
        ]
        
        self.mock_weather = [
            {"id": 1, "temp": 28.0, "humidity": 65.0, "condition_desc": "Scattered Clouds", "rain_probability": 0.2, "pressure": 1012.0, "fetched_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        ]
        
        self.mock_crop_images = [
            {"id": 1, "user_id": 1, "image_path": "static/uploads/tomato_leaf_01.jpg", "uploaded_at": (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 2, "user_id": 1, "image_path": "static/uploads/tomato_leaf_02.jpg", "uploaded_at": (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d %H:%M:%S')}
        ]
        
        self.mock_disease_results = [
            {"id": 1, "image_id": 1, "disease_name": "Tomato Early Blight", "confidence": 92.4, "status": "Active", "recommendation": "Apply copper-based fungicides immediately. Prune lower infected leaves to prevent spore transmission.", "detected_at": (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 2, "image_id": 2, "disease_name": "Healthy Tomato Leaf", "confidence": 98.7, "status": "Resolved", "recommendation": "No treatment required. Keep monitoring humidity levels and watering schedule.", "detected_at": (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d %H:%M:%S')}
        ]
        
        self.mock_predictions = [
            {"id": 1, "type": "MoistureForecast", "input_params": {"current_moisture": 38.4}, "result": {"predicted_moisture_in_12h": 34.2, "irrigation_recommendation": "Irrigate in next 6 hours to prevent wilt"}, "accuracy_score": 0.89, "predicted_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        ]
        
        self.mock_pump_logs = [
            {"id": 1, "node_id": "esp8266_node_01", "action": "START", "source": "AUTOMATIC", "duration_seconds": 0, "logged_at": (datetime.now() - timedelta(hours=3)).strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 2, "node_id": "esp8266_node_01", "action": "STOP", "source": "AUTOMATIC", "duration_seconds": 120, "logged_at": (datetime.now() - timedelta(hours=3, minutes=2)).strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 3, "node_id": "esp8266_node_01", "action": "START", "source": "MANUAL", "duration_seconds": 0, "logged_at": (datetime.now() - timedelta(minutes=15)).strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 4, "node_id": "esp8266_node_01", "action": "STOP", "source": "MANUAL", "duration_seconds": 45, "logged_at": (datetime.now() - timedelta(minutes=14, seconds=15)).strftime('%Y-%m-%d %H:%M:%S')},
        ]
        
        self.mock_notifications = [
            {"id": 1, "title": "Low Soil Moisture Alert", "message": "Moisture below 40%. Automatic pump triggered.", "type": "WARNING", "is_read": 0, "created_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')},
            {"id": 2, "title": "High Heat Warnings", "message": "Temperature exceeded critical target. Spraying mist suggested.", "type": "ALERT", "is_read": 0, "created_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        ]
        
        self.mock_system_logs = [
            {"id": 1, "module_name": "DATABASE", "log_level": "WARNING", "message": "MySQL server connection failed. Switched to operational mock cache.", "created_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        ]

    def execute_query(self, query, params=None):
        if self.mock_active:
            print(f"[DB MOCK EXECUTE] Query: {query} Params: {params}")
            return True
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, params or ())
            self.connection.commit()
            cursor.close()
            return True
        except Error as e:
            print(f"[DATABASE ERROR] {e}")
            return False

    def fetch_all(self, query, params=None):
        if self.mock_active:
            # Simple query router for Mock fallbacks
            lower_q = query.lower()
            if "select * from users" in lower_q or "from `users`" in lower_q:
                return self.mock_users
            if "sensor_data" in lower_q:
                return self.mock_sensors
            if "weather_data" in lower_q:
                return self.mock_weather
            if "disease_results" in lower_q:
                # Return combined crop_images & disease_results structure if doing general history
                res = []
                for index, d in enumerate(self.mock_disease_results):
                    img = next((i for i in self.mock_crop_images if i['id'] == d['image_id']), {"image_path": ""})
                    res.append({**d, "image_path": img["image_path"]})
                return res
            if "crop_images" in lower_q:
                return self.mock_crop_images
            if "predictions" in lower_q:
                return self.mock_predictions
            if "pump_logs" in lower_q:
                return self.mock_pump_logs
            if "notifications" in lower_q:
                return [n for n in self.mock_notifications if not ("is_read = 0" in lower_q and n["is_read"] == 1)]
            if "system_logs" in lower_q:
                return self.mock_system_logs
            return []
            
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            results = cursor.fetchall()
            cursor.close()
            return results
        except Error as e:
            print(f"[DATABASE ERROR] {e}")
            return []

    def fetch_one(self, query, params=None):
        if self.mock_active:
            lower_q = query.lower()
            if "users" in lower_q:
                if params and len(params) > 0:
                    user = next((u for u in self.mock_users if u["username"] == params[0]), None)
                    return user
            if "sensor_data" in lower_q:
                return self.mock_sensors[-1] if self.mock_sensors else None
            if "pump_logs" in lower_q:
                # Get last pump status
                starts = [l for l in self.mock_pump_logs if l["action"] == "START"]
                stops = [l for l in self.mock_pump_logs if l["action"] == "STOP"]
                if not starts:
                    return {"action": "STOP"}
                if not stops or datetime.strptime(starts[-1]["logged_at"], '%Y-%m-%d %H:%M:%S') > datetime.strptime(stops[-1]["logged_at"], '%Y-%m-%d %H:%M:%S'):
                    return {"action": "START"}
                return {"action": "STOP"}
            return None
            
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            result = cursor.fetchone()
            cursor.close()
            return result
        except Error as e:
            print(f"[DATABASE ERROR] {e}")
            return None

    def insert_sensor_reading(self, node_id, temp, hum, moisture, s_temp, light, w_level):
        if self.mock_active:
            new_id = len(self.mock_sensors) + 1
            reading = {
                "id": new_id, "node_id": node_id, "temperature": temp, "humidity": hum,
                "soil_moisture": moisture, "soil_temperature": s_temp, "light_intensity": light,
                "water_level": w_level, "recorded_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            self.mock_sensors.append(reading)
            return new_id
            
        query = """
            INSERT INTO Sensor_Data 
            (node_id, temperature, humidity, soil_moisture, soil_temperature, light_intensity, water_level) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        self.execute_query(query, (node_id, temp, hum, moisture, s_temp, light, w_level))

    def insert_pump_log(self, node_id, action, source, duration=0):
        if self.mock_active:
            new_id = len(self.mock_pump_logs) + 1
            log = {
                "id": new_id, "node_id": node_id, "action": action, "source": source,
                "duration_seconds": duration, "logged_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            self.mock_pump_logs.append(log)
            return new_id
            
        query = "INSERT INTO Pump_Logs (node_id, action, source, duration_seconds) VALUES (%s, %s, %s, %s)"
        self.execute_query(query, (node_id, action, source, duration))

    def insert_crop_image(self, user_id, image_path):
        if self.mock_active:
            new_id = len(self.mock_crop_images) + 1
            img = {"id": new_id, "user_id": user_id, "image_path": image_path, "uploaded_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            self.mock_crop_images.append(img)
            return new_id
            
        query = "INSERT INTO Crop_Images (user_id, image_path) VALUES (%s, %s)"
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, (user_id, image_path))
            self.connection.commit()
            new_id = cursor.lastrowid
            cursor.close()
            return new_id
        except Error as e:
            print(f"[DB ERROR] {e}")
            return None

    def insert_disease_result(self, image_id, disease, confidence, recommendation):
        if self.mock_active:
            new_id = len(self.mock_disease_results) + 1
            res = {
                "id": new_id, "image_id": image_id, "disease_name": disease,
                "confidence": confidence, "status": "Active", "recommendation": recommendation,
                "detected_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            self.mock_disease_results.append(res)
            return new_id
            
        query = "INSERT INTO Disease_Results (image_id, disease_name, confidence, recommendation) VALUES (%s, %s, %s, %s)"
        self.execute_query(query, (image_id, disease, confidence, recommendation))

    def insert_prediction(self, p_type, input_params, result, accuracy):
        if self.mock_active:
            new_id = len(self.mock_predictions) + 1
            pred = {
                "id": new_id, "type": p_type,
                "input_params": json.loads(input_params) if isinstance(input_params, str) else input_params,
                "result": json.loads(result) if isinstance(result, str) else result,
                "accuracy_score": accuracy, "predicted_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            self.mock_predictions.append(pred)
            return new_id
            
        query = "INSERT INTO Predictions (type, input_params, result, accuracy_score) VALUES (%s, %s, %s, %s)"
        self.execute_query(query, (p_type, input_params, result, accuracy))

    def insert_notification(self, title, message, alert_type="INFO"):
        if self.mock_active:
            new_id = len(self.mock_notifications) + 1
            notif = {"id": new_id, "title": title, "message": message, "type": alert_type, "is_read": 0, "created_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            self.mock_notifications.append(notif)
            return new_id
            
        query = "INSERT INTO Notifications (title, message, type) VALUES (%s, %s, %s)"
        self.execute_query(query, (title, message, alert_type))

    def insert_system_log(self, module, level, msg):
        if self.mock_active:
            new_id = len(self.mock_system_logs) + 1
            log = {"id": new_id, "module_name": module, "log_level": level, "message": msg, "created_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            self.mock_system_logs.append(log)
            return new_id
            
        query = "INSERT INTO System_Logs (module_name, log_level, message) VALUES (%s, %s, %s)"
        self.execute_query(query, (module, level, msg))
