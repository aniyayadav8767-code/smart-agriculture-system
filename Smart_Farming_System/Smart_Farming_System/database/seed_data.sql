-- Dummy seed data for IoT Smart Farming System (Green Chilli Cultivation)
-- Tailored to Capsicum annuum (Green Chilli) optimal growth profiles

-- Disable foreign key checks for clean seeding
SET FOREIGN_KEY_CHECKS = 0;

-- 1. Populate users table
-- Seed local administrator & operator accounts (Password is "admin123" encrypted via bcrypt)
-- Bcrypt hash: $2b$12$T9Nn3K.VkvfJ1Qlh58L2BOm1N30bNl18Xm.H8bC5F6yQ1m5fJbOfe
TRUNCATE TABLE `users`;
INSERT INTO `users` (`id`, `username`, `email`, `password_hash`, `role`) VALUES
(1, 'admin', 'admin@smartfarming.com', '$2b$12$T9Nn3K.VkvfJ1Qlh58L2BOm1N30bNl18Xm.H8bC5F6yQ1m5fJbOfe', 'Administrator'),
(2, 'operator', 'operator@smartfarming.com', '$2b$12$T9Nn3K.VkvfJ1Qlh58L2BOm1N30bNl18Xm.H8bC5F6yQ1m5fJbOfe', 'Operator');

-- 2. Populate sensor_data table
-- Logging hourly telemetry from node 'esp8266_chilli_01'
-- Optimal chilli conditions: Temp 20-30°C, Humidity 60-70%, Soil Moisture 40-60%
TRUNCATE TABLE `sensor_data`;
INSERT INTO `sensor_data` (`id`, `node_id`, `temperature`, `humidity`, `soil_moisture`, `soil_temperature`, `light_intensity`, `water_level`, `recorded_at`) VALUES
(1, 'esp8266_chilli_01', 22.4, 63.5, 46.5, 21.5, 550.0, 88.0, '2026-07-19 06:00:00'),
(2, 'esp8266_chilli_01', 25.6, 60.2, 43.2, 22.8, 720.0, 87.5, '2026-07-19 07:00:00'),
(3, 'esp8266_chilli_01', 28.1, 58.0, 39.8, 24.0, 890.0, 86.8, '2026-07-19 08:00:00'),
(4, 'esp8266_chilli_01', 29.8, 55.4, 34.5, 24.5, 940.0, 85.2, '2026-07-19 09:00:00'), -- Trigger point: moisture below 35%
(5, 'esp8266_chilli_01', 24.2, 68.2, 58.0, 22.9, 410.0, 94.5, '2026-07-19 10:00:00'); -- Post-irrigation moisture replenishment

-- 3. Populate weather_data table
TRUNCATE TABLE `weather_data`;
INSERT INTO `weather_data` (`id`, `temp`, `humidity`, `condition_desc`, `rain_probability`, `pressure`, `fetched_at`) VALUES
(1, 29.0, 62.0, 'Sunny', 0.1, 1011.0, '2026-07-19 06:00:00'),
(2, 31.5, 58.0, 'Mostly Sunny', 0.0, 1010.5, '2026-07-19 08:00:00'),
(3, 27.0, 80.0, 'Heavy Rain Warning', 0.9, 1007.2, '2026-07-19 10:00:00');

-- 4. Populate crop_images table
TRUNCATE TABLE `crop_images`;
INSERT INTO `crop_images` (`id`, `user_id`, `image_path`, `uploaded_at`) VALUES
(1, 2, 'static/uploads/chilli_leaf_cercospora_01.jpg', '2026-07-19 07:15:00'),
(2, 2, 'static/uploads/chilli_leaf_healthy_01.jpg', '2026-07-19 08:45:00'),
(3, 2, 'static/uploads/chilli_leaf_mildew_01.jpg', '2026-07-19 10:10:00');

-- 5. Populate disease_results table
TRUNCATE TABLE `disease_results`;
INSERT INTO `disease_results` (`id`, `image_id`, `disease_name`, `confidence`, `status`, `recommendation`, `detected_at`) VALUES
(1, 1, 'Chilli Cercospora Leaf Spot', 93.5, 'Active', 'Apply copper oxychloride or chlorothalonil fungicide immediately. Prune lower infected leaves to prevent canopy spore transmission, and avoid overhead irrigation to reduce leaf wetness duration.', '2026-07-19 07:16:00'),
(2, 2, 'Healthy Chilli Leaf', 99.1, 'Resolved', 'No treatment required. Maintain standard temperature (20-30°C) and soil moisture (40-60%) target thresholds. Continue monitoring.', '2026-07-19 08:46:00'),
(3, 3, 'Chilli Powdery Mildew', 87.8, 'Active', 'Apply sulfur-based fungicide or organic neem oil. Improve air circulation between plants by thinning foliage, and avoid excess nitrogen fertilization which promotes susceptible fresh growth.', '2026-07-19 10:11:00');

-- 6. Populate predictions table
TRUNCATE TABLE `predictions`;
INSERT INTO `predictions` (`id`, `type`, `input_params`, `result`, `accuracy_score`, `predicted_at`) VALUES
(1, 'MoistureForecast', '{"node_id": "esp8266_chilli_01", "current_moisture": 34.5, "evapotranspiration_rate": 0.42, "hours_lead": 6}', '{"predicted_moisture_in_6h": 31.2, "irrigation_recommendation": "Activate irrigation pump for 120 seconds to prevent soil moisture dropping below 35.0%"}', 0.91, '2026-07-19 09:05:00'),
(2, 'DiseaseRisk', '{"avg_temp": 28.5, "avg_humidity": 82.0, "leaf_wetness_hours": 10}', '{"disease_risk_index": "High", "potential_outbreak": "Chilli Cercospora Leaf Spot", "control_action": "Apply preventative copper fungicide spray and reduce late-afternoon watering cycles"}', 0.86, '2026-07-19 10:15:00');

-- 7. Populate irrigation_logs table
TRUNCATE TABLE `irrigation_logs`;
INSERT INTO `irrigation_logs` (`id`, `node_id`, `action`, `source`, `duration_seconds`, `logged_at`) VALUES
(1, 'esp8266_chilli_01', 'START', 'AUTOMATIC', 0, '2026-07-19 09:10:00'),
(2, 'esp8266_chilli_01', 'STOP', 'AUTOMATIC', 120, '2026-07-19 09:12:00'),
(3, 'esp8266_chilli_01', 'START', 'MANUAL', 0, '2026-07-19 10:30:00'),
(4, 'esp8266_chilli_01', 'STOP', 'MANUAL', 60, '2026-07-19 10:31:00');

-- 8. Populate notifications table
TRUNCATE TABLE `notifications`;
INSERT INTO `notifications` (`id`, `title`, `message`, `type`, `is_read`, `created_at`) VALUES
(1, 'Low Soil Moisture Warning', 'Chilli sensor node esp8266_chilli_01 detected soil moisture at 34.5% (Threshold: 35.0%). Irrigation command initiated.', 'WARNING', 0, '2026-07-19 09:00:05'),
(2, 'High Disease Risk Alert', 'AI risk models indicate Chilli Cercospora Leaf Spot risk raised to HIGH due to prolonged leaf wetness (10 hours) and temperature (28.5°C).', 'ALERT', 0, '2026-07-19 10:15:30'),
(3, 'Irrigation Cycle Success', 'Automatic watering cycle completed for node esp8266_chilli_01. Pump active duration: 120 seconds.', 'INFO', 1, '2026-07-19 09:12:05');

-- 9. Populate system_logs table
TRUNCATE TABLE `system_logs`;
INSERT INTO `system_logs` (`id`, `module_name`, `log_level`, `message`, `created_at`) VALUES
(1, 'SYSTEM', 'INFO', 'Smart Agriculture Monitoring System initialized.', '2026-07-19 05:00:00'),
(2, 'DATABASE', 'INFO', 'MySQL Connection pool initialized successfully.', '2026-07-19 05:00:02'),
(3, 'AI_ENGINE', 'INFO', 'Chilli crop disease detection CNN model loaded successfully: chilli_disease_v1.h5.', '2026-07-19 05:00:05'),
(4, 'SENSOR_HANDLER', 'INFO', 'esp8266_chilli_01 telemetry packet ingested successfully.', '2026-07-19 06:00:01');

-- Re-enable foreign key checks
SET FOREIGN_KEY_CHECKS = 1;
