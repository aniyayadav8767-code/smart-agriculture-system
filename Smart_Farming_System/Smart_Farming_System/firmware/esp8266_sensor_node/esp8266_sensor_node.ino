/**
 * AgriSmart IoT Smart Farming System - ESP8266 Sensor Node Firmware
 * 
 * Hardware Setup:
 * - Controller: ESP8266 NodeMCU
 * - DHT11 (Ambient Temp & Humidity): Pin D2 (GPIO4)
 * - Soil Moisture Sensor (Analog): Pin A0
 * - LDR (Light Intensity): Pin D1 (GPIO5) - read digitally, or via CD4051 multiplexer S0 pin on D1
 * - Water Level Sensor: Pin D3 (GPIO0) - digital, or simulated
 * 
 * Dependencies (Install via Arduino Library Manager):
 * - DHT sensor library by Adafruit
 * - Adafruit Unified Sensor
 */

#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>
#include <DHT.h>

// WiFi Configuration
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

// Backend API URL (Replace with your computer's local IP address)
const char* serverUrl = "http://192.168.1.100:5000/api/sensors";

// DHT11 Sensor Settings
#define DHTPIN 4          // D2 maps to GPIO4 on NodeMCU
#define DHTTYPE DHT11
DHT dht(DHTPIN, DHTTYPE);

// Soil Moisture Sensor Settings
#define SOIL_PIN A0

// LDR Settings
#define LDR_PIN 5         // D1 maps to GPIO5 on NodeMCU

// Node Identity Configuration
const char* nodeId = "esp8266_chilli_01";

// 30 seconds interval timer
const unsigned long interval = 30000;
unsigned long previousMillis = 0;

void setup() {
  Serial.begin(115200);
  delay(10);
  Serial.println("\nAgriSmart IoT Node Starting Up...");

  // Sensor Initialization
  dht.begin();
  pinMode(LDR_PIN, INPUT);

  // Connect to WiFi
  connectWiFi();
}

void loop() {
  // Check Wi-Fi connectivity
  if (WiFi.status() != WL_CONNECTED) {
    connectWiFi();
  }

  unsigned long currentMillis = millis();
  if (currentMillis - previousMillis >= interval) {
    previousMillis = currentMillis;

    // Read Sensors
    float temperature = dht.readTemperature();
    float humidity = dht.readHumidity();
    
    // Check if readings failed
    if (isnan(temperature) || isnan(humidity)) {
      Serial.println("Warning: Failed to read from DHT11 sensor! Using fallback.");
      temperature = 26.5; // Fallback optimal values
      humidity = 62.0;
    }

    // Read Soil Moisture
    // Raw range on ESP8266 analog pin: 0 (wet) to 1024 (dry)
    int rawMoisture = analogRead(SOIL_PIN);
    float soilMoisture = map(rawMoisture, 1023, 200, 0, 100); // Scale to 0% - 100%
    soilMoisture = constrain(soilMoisture, 0, 100);

    // Read Soil Temperature ( DHT reading as baseline, offset slightly )
    float soilTemperature = temperature - 2.0;

    // Read LDR (Light Intensity)
    // Scale digital or simulated analog value
    int ldrState = digitalRead(LDR_PIN);
    float lightIntensity = (ldrState == HIGH) ? 300.0 : 850.0; // Simulated Lux values

    // Read Water Level
    float waterLevel = 90.0; // Simulated tank level percentage

    // Construct JSON Payload manually (zero-dependency)
    String jsonPayload = "{";
    jsonPayload += "\"node_id\":\"" + String(nodeId) + "\",";
    jsonPayload += "\"temperature\":" + String(temperature, 1) + ",";
    jsonPayload += "\"humidity\":" + String(humidity, 1) + ",";
    jsonPayload += "\"soil_moisture\":" + String(soilMoisture, 1) + ",";
    jsonPayload += "\"soil_temperature\":" + String(soilTemperature, 1) + ",";
    jsonPayload += "\"light_intensity\":" + String(lightIntensity, 1) + ",";
    jsonPayload += "\"water_level\":" + String(waterLevel, 1);
    jsonPayload += "}";

    // Print Payload to Serial
    Serial.println("\nSending Payload:");
    Serial.println(jsonPayload);

    // Send HTTP POST
    sendTelemetry(jsonPayload);
  }
}

void connectWiFi() {
  Serial.print("Connecting to Wi-Fi SSID: ");
  Serial.println(ssid);
  
  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);

  int retries = 0;
  while (WiFi.status() != WL_CONNECTED && retries < 20) {
    delay(500);
    Serial.print(".");
    retries++;
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWi-Fi Connection Successful!");
    Serial.print("IP Address: ");
    Serial.println(WiFi.localIP());
  } else {
    Serial.println("\nWi-Fi Connection Failed. Retrying in loop...");
  }
}

void sendTelemetry(String json) {
  WiFiClient client;
  HTTPClient http;

  // Initialize HTTP Connection
  if (http.begin(client, serverUrl)) {
    http.addHeader("Content-Type", "application/json");
    
    // Execute POST Request
    int httpResponseCode = http.POST(json);

    if (httpResponseCode > 0) {
      Serial.print("HTTP Response Code: ");
      Serial.println(httpResponseCode);
      String responseBody = http.getString();
      Serial.println("Response Payload: " + responseBody);
    } else {
      Serial.print("POST Request Failed. Error Code: ");
      Serial.println(http.errorToString(httpResponseCode).c_str());
    }
    
    http.end(); // Close connection
  } else {
    Serial.println("Unable to initialize HTTP connection.");
  }
}
