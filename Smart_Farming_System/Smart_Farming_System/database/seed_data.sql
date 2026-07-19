-- Dummy entries for Smart Farming System

-- Seed local administrator (Password is "admin123" encrypted via bcrypt)
-- Bcrypt hash generated: $2b$12$T9Nn3K.VkvfJ1Qlh58L2BOm1N30bNl18Xm.H8bC5F6yQ1m5fJbOfe
INSERT INTO `Users` (`username`, `email`, `password_hash`, `role`) VALUES
('admin', 'admin@smartfarming.com', '$2b$12$T9Nn3K.VkvfJ1Qlh58L2BOm1N30bNl18Xm.H8bC5F6yQ1m5fJbOfe', 'Administrator'),
('operator', 'operator@smartfarming.com', '$2b$12$T9Nn3K.VkvfJ1Qlh58L2BOm1N30bNl18Xm.H8bC5F6yQ1m5fJbOfe', 'Operator');

-- Seed Mock Sensor telemetries for the last hours
INSERT INTO `Sensor_Data` (`node_id`, `temperature`, `humidity`, `soil_moisture`, `soil_temperature`, `light_intensity`, `water_level`) VALUES
('esp8266_node_01', 24.5, 62.0, 45.5, 21.0, 450, 85.0),
('esp8266_node_01', 26.2, 59.5, 43.2, 22.5, 680, 84.5),
('esp8266_node_01', 28.0, 55.0, 41.0, 24.0, 820, 84.0),
('esp8266_node_01', 29.5, 51.2, 38.4, 25.5, 910, 83.2),
('esp8266_node_01', 27.8, 56.8, 55.0, 23.4, 340, 95.0); -- Pump started soil moisture increases

-- Seed Weather data
INSERT INTO `Weather_Data` (`temp`, `humidity`, `condition_desc`, `rain_probability`, `pressure`) VALUES
(28.0, 65.0, 'Scattered Clouds', 0.2, 1012),
(29.5, 60.0, 'Sunny', 0.0, 1011),
(26.0, 75.0, 'Light Rain', 0.8, 1009);

-- Seed Crop images (ESP32-CAM upload references)
INSERT INTO `Crop_Images` (`id`, `user_id`, `image_path`) VALUES
(1, 1, 'static/uploads/tomato_leaf_01.jpg'),
(2, 1, 'static/uploads/tomato_leaf_02.jpg');

-- Seed Disease Classifier findings
INSERT INTO `Disease_Results` (`image_id`, `disease_name`, `confidence`, `status`, `recommendation`) VALUES
(1, 'Tomato Early Blight', 92.4, 'Active', 'Apply copper-based fungicides immediately. Prune lower infected leaves to prevent spore transmission.'),
(2, 'Healthy', 98.7, 'Resolved', 'Maintain optimal soil levels and continue observation.');

-- Seed Predictive Analysis runs
INSERT INTO `Predictions` (`type`, `input_params`, `result`, `accuracy_score`) VALUES
('MoistureForecast', '{"current_moisture": 38.4, "evapotranspiration_rate": 0.35, "hours_lead": 12}', '{"predicted_moisture_in_12h": 34.2, "irrigation_recommendation": "Irrigate in next 6 hours to prevent wilt"}', 0.89),
('DiseaseRisk', '{"temp": 29.5, "humidity": 75.0, "leaf_wetness_hours": 8}', '{"disease_risk_index": "High", "potential_outbreak": "Late Blight", "control_action": "Apply preventative fungicide spray"}', 0.82);

-- Seed System Water Pump control logs
INSERT INTO `Pump_Logs` (`node_id`, `action`, `source`, `duration_seconds`) VALUES
('esp8266_node_01', 'START', 'AUTOMATIC', 0),
('esp8266_node_01', 'STOP', 'AUTOMATIC', 120),
('esp8266_node_01', 'START', 'MANUAL', 0),
('esp8266_node_01', 'STOP', 'MANUAL', 45);

-- Seed System alerts & notifications queries
INSERT INTO `Notifications` (`title`, `message`, `type`, `is_read`) VALUES
('Low Soil Moisture Alert', 'ESP8266 Node 01 detected moisture score of 38.4% (Threshold: 40%). Pump has been queued for start.', 'WARNING', 0),
('AI Disease Alert', 'Late Blight risk has risen to HIGH due to combined temperature and humidity factors.', 'ALERT', 0),
('Irrigation Triggered', 'Automatic pump relay started for node esp8266_node_01.', 'INFO', 1);

-- Seed System logs
INSERT INTO `System_Logs` (`module_name`, `log_level`, `message`) VALUES
('SYSTEM', 'INFO', 'Smart Farming Application initialized.'),
('DATABASE', 'INFO', 'MySQL engine linked successfully.'),
('AI_DETECTION', 'INFO', 'Tensorflow Crop Disease Classification engine loaded: tomato_disease_model.h5.');
