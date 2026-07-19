/**
 * ESP8266 Sensor and Irrigation Controller Node script
 * 
 * Hardware Pins:
 * - DHT11 (Air Temp & Humidity): GPIO2 (D4)
 * - DS18B20 (Soil Temperature): GPIO4 (D2)
 * - Soil Moisture (Analog): A0
 * - LDR (Light Intensity): A0 (Shared multiplexed or shared lines)
 * - Water Level Sensor: GPIO14 (D5)
 * - Pump Relay Controller: GPIO5 (D1)
 */

#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>
#include <ArduinoJson.h> // Library: ArduinoJson by Benoit Blanchon
#include <DHT.h>
#include <OneWire.h>
#include <DallasTemperature.h>

// WiFi Settings configuration
const char* WIFI_SSID = "YOUR_WIFI_SSID";
const char* WIFI_PASS = "YOUR_WIFI_PASSWORD";

// Server API destination
const char* SERVER_UPDATE_URL = "http://192.168.1.100:5000/sensor/update";
const char* PUMP_STATUS_URL = "http://192.168.1.100:5000/pump/status";
const char* NODE_ID = "esp8266_node_01";

// Pin Configurations
#define DHTPIN 2       // D4
#define DHTTYPE DHT11
#define ONE_WIRE_BUS 4 // D2 (Soil temp DS18B20)
#define RELAY_PIN 5    // D1
#define WATER_LVL_PIN 14 // D5
#define MOISTURE_PIN A0

// Sensor objects
DHT dht(DHTPIN, DHTTYPE);
OneWire oneWire(ONE_WIRE_BUS);
DallasTemperature soilSensors(&oneWire);

// Ingestion interval parameters (e.g. upload every 30 seconds)
unsigned long previousMillis = 0;
const long interval = 30000;

void setup() {
  Serial.begin(115200);
  delay(10);
  
  pinMode(RELAY_PIN, OUTPUT);
  digitalWrite(RELAY_PIN, HIGH); // Default Relay OFF (Active Low configuration)
  pinMode(WATER_LVL_PIN, INPUT);

  // Init sensors
  dht.begin();
  soilSensors.begin();
  
  // WiFi setup
  initWiFi();
}

void loop() {
  if (WiFi.status() != WL_CONNECTED) {
    initWiFi();
  }
  
  unsigned long currentMillis = millis();
  if (currentMillis - previousMillis >= interval) {
    previousMillis = currentMillis;
    
    // 1. Read Sensors
    float t_air = dht.readTemperature();
    float h_air = dht.readHumidity();
    
    // Read Soil moisture (Map calibrator from raw analog values)
    int raw_moisture = analogRead(MOISTURE_PIN);
    float moisture_pct = map(raw_moisture, 1024, 300, 0, 100);
    moisture_pct = constrain(moisture_pct, 0.0, 100.0);
    
    // Light calculation (Dummy map or shared analog)
    float light_intensity = map(analogRead(MOISTURE_PIN), 0, 1023, 1000, 0); // Mock multiplex mapping
    
    // Read DS18B20 soil temp
    soilSensors.requestTemperatures();
    float t_soil = soilSensors.getTempCByIndex(0);
    if(t_soil == DEVICE_DISCONNECTED_C) {
      t_soil = t_air - 2.0; // Failback
    }

    // Read water level (digital or analog)
    float water_lvl = digitalRead(WATER_LVL_PIN) == HIGH ? 10.0 : 90.0; // Toggle indicator

    // Validate sensor values before POSTing
    if (!isnan(t_air) && !isnan(h_air)) {
      sendSensorData(t_air, h_air, moisture_pct, t_soil, light_intensity, water_lvl);
    }
  }

  // Poll Pump status every 5 seconds
  static unsigned long lastPumpPoll = 0;
  if (millis() - lastPumpPoll >= 5000) {
    lastPumpPoll = millis();
    pollPumpStatus();
  }
}

void initWiFi() {
  Serial.print("Connecting to WiFi SSID: ");
  Serial.println(WIFI_SSID);
  WiFi.begin(WIFI_SSID, WIFI_PASS);
  
  int counter = 0;
  while (WiFi.status() != WL_CONNECTED && counter < 20) {
    delay(500);
    Serial.print(".");
    counter++;
  }
  
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi connected. IP: ");
    Serial.println(WiFi.localIP());
  } else {
    Serial.println("\nWiFi connection failed.");
  }
}

void sendSensorData(float temp, float hum, float moisture, float soil_temp, float light, float water) {
  WiFiClient client;
  HTTPClient http;
  
  if (http.begin(client, SERVER_UPDATE_URL)) {
    http.addHeader("Content-Type", "application/json");
    
    // Build JSON data
    StaticJsonDocument<256> doc;
    doc["node_id"] = NODE_ID;
    doc["temperature"] = temp;
    doc["humidity"] = hum;
    doc["soil_moisture"] = moisture;
    doc["soil_temperature"] = soil_temp;
    doc["light_intensity"] = light;
    doc["water_level"] = water;
    
    String requestBody;
    serializeJson(doc, requestBody);
    
    int httpResponseCode = http.POST(requestBody);
    Serial.print("HTTP POST Update response: ");
    Serial.println(httpResponseCode);
    
    http.end();
  }
}

void pollPumpStatus() {
  WiFiClient client;
  HTTPClient http;
  
  if (http.begin(client, PUMP_STATUS_URL)) {
    int httpResponseCode = http.GET();
    
    if (httpResponseCode == 200) {
      String response = http.getString();
      StaticJsonDocument<128> doc;
      deserializeJson(doc, response);
      
      const char* pumpState = doc["pump_state"];
      if (strcmp(pumpState, "START") == 0) {
        digitalWrite(RELAY_PIN, LOW); // Turn on Relay (Active Low)
        Serial.println("Pump Active: STARTED");
      } else {
        digitalWrite(RELAY_PIN, HIGH); // Turn off Relay
        Serial.println("Pump Active: STOPPED");
      }
    }
    http.end();
  }
}

/**
 * FUTURE MQTT SUPPORT INTEGRATION
 * To transition from HTTP polling to MQTT subscribe/publish:
 * 1. Install PubSubClient library.
 * 2. Setup WiFiClient espClient; PubSubClient mqttClient(espClient);
 * 3. In setup: mqttClient.setServer(broker, port); mqttClient.setCallback(callback);
 * 4. In callback(char* topic, byte* payload, unsigned int length):
 *      Parse payload to detect pump states: "START" or "STOP".
 * 5. Publish telemetries to topic "smartfarm/sensors".
 */
