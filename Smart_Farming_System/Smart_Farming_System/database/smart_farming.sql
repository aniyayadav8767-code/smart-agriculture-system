-- MySQL DDL Schema for IoT Smart Farming System

-- Disable foreign key checks for table re-creation if running in clean workspace
SET FOREIGN_KEY_CHECKS = 0;

-- 1. Users Table
DROP TABLE IF EXISTS `Users`;
CREATE TABLE `Users` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `username` VARCHAR(50) NOT NULL UNIQUE,
  `email` VARCHAR(100) NOT NULL UNIQUE,
  `password_hash` VARCHAR(255) NOT NULL,
  `role` VARCHAR(20) DEFAULT 'Operator',
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Sensor_Data Table
DROP TABLE IF EXISTS `Sensor_Data`;
CREATE TABLE `Sensor_Data` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `node_id` VARCHAR(50) NOT NULL,
  `temperature` FLOAT NOT NULL,
  `humidity` FLOAT NOT NULL,
  `soil_moisture` FLOAT NOT NULL,
  `soil_temperature` FLOAT NOT NULL,
  `light_intensity` FLOAT NOT NULL,
  `water_level` FLOAT NOT NULL,
  `recorded_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX(`node_id`),
  INDEX(`recorded_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. Weather_Data Table
DROP TABLE IF EXISTS `Weather_Data`;
CREATE TABLE `Weather_Data` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `temp` FLOAT NOT NULL,
  `humidity` FLOAT NOT NULL,
  `condition_desc` VARCHAR(100) NOT NULL,
  `rain_probability` FLOAT DEFAULT 0.0,
  `pressure` FLOAT NOT NULL,
  `fetched_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX(`fetched_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. Crop_Images Table
DROP TABLE IF EXISTS `Crop_Images`;
CREATE TABLE `Crop_Images` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `user_id` INT DEFAULT NULL,
  `image_path` VARCHAR(255) NOT NULL,
  `uploaded_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (`user_id`) REFERENCES `Users`(`id`) ON DELETE SET NULL,
  INDEX(`uploaded_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. Disease_Results Table
DROP TABLE IF EXISTS `Disease_Results`;
CREATE TABLE `Disease_Results` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `image_id` INT NOT NULL,
  `disease_name` VARCHAR(100) NOT NULL,
  `confidence` FLOAT NOT NULL,
  `status` VARCHAR(20) DEFAULT 'Active', -- Active, Resolved
  `recommendation` TEXT,
  `detected_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (`image_id`) REFERENCES `Crop_Images`(`id`) ON DELETE CASCADE,
  INDEX(`detected_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. Predictions Table
DROP TABLE IF EXISTS `Predictions`;
CREATE TABLE `Predictions` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `type` VARCHAR(50) NOT NULL, -- MoistureForecast, DiseaseRisk
  `input_params` JSON NOT NULL,
  `result` JSON NOT NULL,
  `accuracy_score` FLOAT DEFAULT NULL,
  `predicted_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX(`predicted_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. Pump_Logs Table
DROP TABLE IF EXISTS `Pump_Logs`;
CREATE TABLE `Pump_Logs` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `node_id` VARCHAR(50) NOT NULL,
  `action` VARCHAR(10) NOT NULL, -- START, STOP
  `source` VARCHAR(20) NOT NULL, -- MANUAL, AUTOMATIC, RULE_ENGINE
  `duration_seconds` INT DEFAULT 0,
  `logged_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX(`node_id`),
  INDEX(`logged_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 8. Notifications Table
DROP TABLE IF EXISTS `Notifications`;
CREATE TABLE `Notifications` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `title` VARCHAR(100) NOT NULL,
  `message` TEXT NOT NULL,
  `type` VARCHAR(20) NOT NULL, -- ALERT, WARNING, INFO
  `is_read` TINYINT(1) DEFAULT 0,
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX(`is_read`),
  INDEX(`created_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 9. System_Logs Table
DROP TABLE IF EXISTS `System_Logs`;
CREATE TABLE `System_Logs` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `module_name` VARCHAR(50) NOT NULL,
  `log_level` VARCHAR(15) NOT NULL, -- DEBUG, INFO, WARNING, ERROR, CRITICAL
  `message` TEXT NOT NULL,
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX(`module_name`),
  INDEX(`created_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Re-enable foreign key checks
SET FOREIGN_KEY_CHECKS = 1;
