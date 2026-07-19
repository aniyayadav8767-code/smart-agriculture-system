# IoT-Based Smart Farming System with AI Crop Disease Detection and Predictive Analytics

This is a production-ready, modular, and scalable full-stack web application designed for a final year B.Tech project focusing on **Tomato crop monitoring, disease detection, and automated irrigation**.

---

## 📐 Project Architecture

```
Smart_Farming_System/
├── backend/                  # Flask Back-End Modules (REST APIs & Controller logic)
│   ├── app.py                # Server Initialization & Route Registration
│   ├── config.py             # Environment configurations loader
│   ├── database.py           # MySQL Connection wrapper with Mock fallback
│   ├── routes.py             # Page rendering controller Blueprints
│   ├── auth.py               # Authentication Blueprint
│   ├── weather.py            # OpenWeather integration & API routing
│   ├── prediction.py         # Predictive Analytics Engine (LSTM/Regression placeholders)
│   ├── disease_detection.py  # Image reception & TF model evaluation Blueprint
│   ├── irrigation.py         # Water Pump relay activator and rule triggers
│   ├── sensor_handler.py     # Microcontroller sensor ingestion handler
│   ├── utils.py              # File sanitizers, hashing, date conversions
│   └── requirements.txt      # Python dependency list
├── api/                      # REST API Endpoints
│   ├── sensor_api.py         # /api/sensors endpoints
│   ├── weather_api.py        # /api/weather endpoints
│   ├── disease_api.py        # /api/disease endpoints
│   ├── irrigation_api.py     # /api/pump endpoints
│   └── prediction_api.py     # /api/prediction endpoints
├── templates/                # Bootstrap 5 layouts and pages HTML
├── static/                   # Static resources
│   ├── css/style.css         # Custom premium dark theme
│   ├── js/main.js            # Front-end AJAX integrations, Chart.js trends, forms handler
│   ├── icons/                # Material Design / FontAwesome system assets
│   ├── images/               # App UI imagery
│   ├── uploads/              # Dynamic uploaded crop leaf images
│   └── charts/               # Rendered chart caches
├── database/                 # SQL schemas
│   ├── smart_farming.sql     # MySQL tables creation scripts
│   └── seed_data.sql         # Base user and dummy sensors mockups
├── hardware/                 # C++ Microcontroller sketches
│   ├── esp8266/              # Node controller with physical inputs
│   │   └── sensor_node.ino
│   └── esp32cam/             # Image capturer & uploader node
│       └── camera_node.ino
├── ai/                       # AI disease detection models
│   ├── dataset/              # Tomato leaf image repositories
│   ├── trained_model/        # Trained .h5 model packages
│   ├── train_model.py        # Keras CNN training code mockup
│   ├── preprocess.py         # OpenCV image operations
│   ├── predict.py            # Classification wrapper calling the TF core
│   └── labels.txt            # Target Tomato disease names list
├── logs/                     # System log tracking directory
├── documentation/            # Schematic files, research reports
└── .env                      # Environment-level secret details
```

---

## 🛠️ Step-by-Step Installation

### 1. Database Setup
Create database `smart_farming_db` in MySQL and source the schema files:
```bash
mysql -u your_user -p -e "CREATE DATABASE smart_farming_db;"
mysql -u your_user -p smart_farming_db < database/smart_farming.sql
mysql -u your_user -p smart_farming_db < database/seed_data.sql
```

### 2. Python Environment Setup
Navigate to the root and create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # Linux/macOS
```

Install requirements:
```bash
pip install -r backend/requirements.txt
```

### 3. Running the Server

Start Flask:
```bash
python backend/app.py
```
Open `http://127.0.0.1:5000` in your web browser. Default credentials:
- **Username**: `admin`
- **Password**: `admin123`

---

## 🔌 Hardware Setup Configurations

### ESP8266 Connections:
- DHT11 -> D4 (GPIO2)
- Soil Moisture Sensor -> A0 (Analog Input)
- DS18B20 Soil Temp Sensor -> D2 (GPIO4)
- LDR -> ADC0 via 10K resistor sharing
- Water Level Sensor -> D5 (GPIO14)
- Relay (Pump) -> D1 (GPIO5)

### ESP32-CAM Connections:
- Standalone WiFi Camera Node. Operates on deep sleep waking cycles, capturing snap, and issuing high-speed HTTP POST multipart requests to `/api/disease/upload` to catalog status.

---

## 📚 Features Ready for Integration

- **MySQL Integration**: Modify `.env` variables to bind automatically.
- **Microcontrollers (ESP8266 & ESP32-CAM)**: Simply flash files in `hardware/` with correct SSID configurations.
- **AI Classification**: Save your Trained CNN `tomato_disease_model.h5` inside `ai/trained_model` and start classifying leaf diseases instantly.
