-- MySQL DDL Schema for IoT Smart Farming System
-- Enforces 3NF Normalization, Constraints, Indexes, and strictly lowercase table names

-- Disable foreign key checks for table re-creation if running in a clean workspace
SET FOREIGN_KEY_CHECKS = 0;

-- 1. Users Table (User accounts, credentials, and roles)
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `username` VARCHAR(50) NOT NULL,
  `email` VARCHAR(100) NOT NULL,
  `password_hash` VARCHAR(255) NOT NULL,
  `role` VARCHAR(20) DEFAULT 'Operator',
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT `uq_username` UNIQUE (`username`),
  CONSTRAINT `uq_email` UNIQUE (`email`),
  CONSTRAINT `chk_role` CHECK (`role` IN ('Administrator', 'Operator', 'Viewer'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Sensor Data Table (Telemetry logs from IoT sensor nodes)
DROP TABLE IF EXISTS `sensor_data`;
CREATE TABLE `sensor_data` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `node_id` VARCHAR(50) NOT NULL,
  `temperature` FLOAT NOT NULL,
  `humidity` FLOAT NOT NULL,
  `soil_moisture` FLOAT NOT NULL,
  `soil_temperature` FLOAT NOT NULL,
  `light_intensity` FLOAT NOT NULL,
  `water_level` FLOAT NOT NULL,
  `recorded_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT `chk_temperature` CHECK (`temperature` BETWEEN -40.0 AND 80.0),
  CONSTRAINT `chk_humidity` CHECK (`humidity` BETWEEN 0.0 AND 100.0),
  CONSTRAINT `chk_soil_moisture` CHECK (`soil_moisture` BETWEEN 0.0 AND 100.0),
  CONSTRAINT `chk_soil_temperature` CHECK (`soil_temperature` BETWEEN -40.0 AND 80.0),
  CONSTRAINT `chk_light_intensity` CHECK (`light_intensity` >= 0.0),
  CONSTRAINT `chk_water_level` CHECK (`water_level` BETWEEN 0.0 AND 100.0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Indexes for Sensor Data
CREATE INDEX `idx_sensor_node` ON `sensor_data` (`node_id`);
CREATE INDEX `idx_sensor_recorded_at` ON `sensor_data` (`recorded_at`);
CREATE INDEX `idx_sensor_node_recorded` ON `sensor_data` (`node_id`, `recorded_at` DESC);

-- 3. Weather Data Table (Local weather conditions and forecast telemetry)
DROP TABLE IF EXISTS `weather_data`;
CREATE TABLE `weather_data` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `temp` FLOAT NOT NULL,
  `humidity` FLOAT NOT NULL,
  `condition_desc` VARCHAR(100) NOT NULL,
  `rain_probability` FLOAT DEFAULT 0.0,
  `pressure` FLOAT NOT NULL,
  `fetched_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT `chk_weather_temp` CHECK (`temp` BETWEEN -60.0 AND 60.0),
  CONSTRAINT `chk_weather_humidity` CHECK (`humidity` BETWEEN 0.0 AND 100.0),
  CONSTRAINT `chk_rain_probability` CHECK (`rain_probability` BETWEEN 0.0 AND 1.0),
  CONSTRAINT `chk_weather_pressure` CHECK (`pressure` BETWEEN 800.0 AND 1200.0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Indexes for Weather Data
CREATE INDEX `idx_weather_fetched_at` ON `weather_data` (`fetched_at`);

-- 4. Crop Images Table (References uploaded leaf photos for AI analysis)
DROP TABLE IF EXISTS `crop_images`;
CREATE TABLE `crop_images` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `user_id` INT DEFAULT NULL,
  `image_path` VARCHAR(255) NOT NULL,
  `uploaded_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Indexes for Crop Images
CREATE INDEX `idx_crop_user_id` ON `crop_images` (`user_id`);
CREATE INDEX `idx_crop_uploaded_at` ON `crop_images` (`uploaded_at`);

-- 5. Disease Results Table (AI model disease classification results)
DROP TABLE IF EXISTS `disease_results`;
CREATE TABLE `disease_results` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `image_id` INT NOT NULL,
  `disease_name` VARCHAR(100) NOT NULL,
  `confidence` FLOAT NOT NULL,
  `status` VARCHAR(20) DEFAULT 'Active',
  `recommendation` TEXT,
  `detected_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (`image_id`) REFERENCES `crop_images` (`id`) ON DELETE CASCADE,
  CONSTRAINT `chk_confidence` CHECK (`confidence` BETWEEN 0.0 AND 100.0),
  CONSTRAINT `chk_disease_status` CHECK (`status` IN ('Active', 'Resolved'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Indexes for Disease Results
CREATE INDEX `idx_disease_image_id` ON `disease_results` (`image_id`);
CREATE INDEX `idx_disease_detected_at` ON `disease_results` (`detected_at`);
CREATE INDEX `idx_disease_status` ON `disease_results` (`status`);

-- 6. Predictions Table (Data models prediction outcomes like forecasting or risks)
DROP TABLE IF EXISTS `predictions`;
CREATE TABLE `predictions` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `type` VARCHAR(50) NOT NULL,
  `input_params` JSON NOT NULL,
  `result` JSON NOT NULL,
  `accuracy_score` FLOAT DEFAULT NULL,
  `predicted_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT `chk_accuracy_score` CHECK (`accuracy_score` IS NULL OR (`accuracy_score` BETWEEN 0.0 AND 1.0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Indexes for Predictions
CREATE INDEX `idx_prediction_predicted_at` ON `predictions` (`predicted_at`);
CREATE INDEX `idx_prediction_type` ON `predictions` (`type`);

-- 7. Irrigation Logs Table (Water pump activation logging)
DROP TABLE IF EXISTS `irrigation_logs`;
CREATE TABLE `irrigation_logs` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `node_id` VARCHAR(50) NOT NULL,
  `action` VARCHAR(10) NOT NULL,
  `source` VARCHAR(20) NOT NULL,
  `duration_seconds` INT DEFAULT 0,
  `logged_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT `chk_irrigation_action` CHECK (`action` IN ('START', 'STOP')),
  CONSTRAINT `chk_irrigation_source` CHECK (`source` IN ('MANUAL', 'AUTOMATIC', 'RULE_ENGINE')),
  CONSTRAINT `chk_irrigation_duration` CHECK (`duration_seconds` >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Indexes for Irrigation Logs
CREATE INDEX `idx_irrigation_node` ON `irrigation_logs` (`node_id`);
CREATE INDEX `idx_irrigation_logged_at` ON `irrigation_logs` (`logged_at`);
CREATE INDEX `idx_irrigation_node_logged` ON `irrigation_logs` (`node_id`, `logged_at` DESC);

-- 8. Notifications Table (Alerts, warnings, and messages generated by rules or predictions)
DROP TABLE IF EXISTS `notifications`;
CREATE TABLE `notifications` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `title` VARCHAR(100) NOT NULL,
  `message` TEXT NOT NULL,
  `type` VARCHAR(20) NOT NULL,
  `is_read` TINYINT(1) DEFAULT 0,
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT `chk_notif_type` CHECK (`type` IN ('ALERT', 'WARNING', 'INFO')),
  CONSTRAINT `chk_notif_is_read` CHECK (`is_read` IN (0, 1))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Indexes for Notifications
CREATE INDEX `idx_notif_is_read` ON `notifications` (`is_read`);
CREATE INDEX `idx_notif_created_at` ON `notifications` (`created_at`);

-- 9. System Logs Table (Internal application-level logs for operational debugging)
DROP TABLE IF EXISTS `system_logs`;
CREATE TABLE `system_logs` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `module_name` VARCHAR(50) NOT NULL,
  `log_level` VARCHAR(15) NOT NULL,
  `message` TEXT NOT NULL,
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT `chk_sys_log_level` CHECK (`log_level` IN ('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Indexes for System Logs
CREATE INDEX `idx_sys_log_module` ON `system_logs` (`module_name`);
CREATE INDEX `idx_sys_log_created_at` ON `system_logs` (`created_at`);

-- Re-enable foreign key checks
SET FOREIGN_KEY_CHECKS = 1;
