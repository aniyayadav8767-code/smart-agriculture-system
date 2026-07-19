/**
 * ESP32-CAM Image Node controller
 * 
 * Target Board: ESP32 Wrover module / AI Thinker CAM Module
 * Pins configured for AI-THINKER module models.
 */

#include "esp_camera.h"
#include <WiFi.h>
#include <HTTPClient.h>

#define PWDN_GPIO_NUM     32
#define RESET_GPIO_NUM    -1
#define XCLK_GPIO_NUM      0
#define Y2_GPIO_NUM       15
#define Y3_GPIO_NUM       13
#define Y4_GPIO_NUM       12
#define Y5_GPIO_NUM       14
#define Y6_GPIO_NUM       27
#define Y7_GPIO_NUM       25
#define Y8_GPIO_NUM       35
#define Y9_GPIO_NUM       34
#define VSYNC_GPIO_NUM    25
#define HREF_GPIO_NUM     23
#define PCLK_GPIO_NUM     22

// Network configs
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

// Server upload endpoint
const char* serverName = "http://192.168.1.100:5000/disease/upload";

// Deep sleep setup: Wakes up every 60 minutes to capture leaf snapshots
#define uS_TO_S_FACTOR 1000000ULL
#define TIME_TO_SLEEP  3600        // Sleep for 3600 seconds (1 Hour)

void setup() {
  Serial.begin(115200);
  
  // Power down camera during boot configuration
  pinMode(PWDN_GPIO_NUM, OUTPUT);
  digitalWrite(PWDN_GPIO_NUM, LOW);
  
  camera_config_t config;
  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer = LEDC_TIMER_0;
  config.pin_d0 = Y2_GPIO_NUM;
  config.pin_d1 = Y3_GPIO_NUM;
  config.pin_d2 = Y4_GPIO_NUM;
  config.pin_d3 = Y5_GPIO_NUM;
  config.pin_d4 = Y6_GPIO_NUM;
  config.pin_d5 = Y7_GPIO_NUM;
  config.pin_d6 = Y8_GPIO_NUM;
  config.pin_d7 = Y9_GPIO_NUM;
  config.pin_xclk = XCLK_GPIO_NUM;
  config.pin_pclk = PCLK_GPIO_NUM;
  config.pin_vsync = VSYNC_GPIO_NUM;
  config.pin_href = HREF_GPIO_NUM;
  config.pin_sscb_sda = 26; // SIOD
  config.pin_sscb_scl = 27; // SIOC
  config.pin_pwdn = PWDN_GPIO_NUM;
  config.pin_reset = RESET_GPIO_NUM;
  config.xclk_freq_hz = 20000000;
  config.pixel_format = PIXFORMAT_JPEG;
  
  // Frame size parameters. Choose SVGA to balance speed and CNN model sizing
  if(psramFound()){
    config.frame_size = FRAMESIZE_SVGA;
    config.jpeg_quality = 10;
    config.fb_count = 2;
  } else {
    config.frame_size = FRAMESIZE_CIF;
    config.jpeg_quality = 12;
    config.fb_count = 1;
  }

  // Camera init
  esp_err_t err = esp_camera_init(&config);
  if (err != ESP_OK) {
    Serial.printf("Camera initialization failed with error 0x%x\n", err);
    return;
  }
  
  WiFi.begin(ssid, password);
  Serial.println("Connecting to network...");
  
  int connCounter = 0;
  while (WiFi.status() != WL_CONNECTED && connCounter < 15) {
    delay(1000);
    Serial.print(".");
    connCounter++;
  }
  
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi Connected. Taking snap...");
    captureAndUploadFrame();
  } else {
    Serial.println("\nFailed to connect WiFi. Powering down to sleep.");
  }
  
  // Enter Deep sleep mode to conserve solar batteries
  esp_sleep_enable_timer_wakeup(TIME_TO_SLEEP * uS_TO_S_FACTOR);
  Serial.println("Entering Deep Sleep...");
  esp_deep_sleep_start();
}

void loop() {
  // Loop remains empty because unit works on Deep Sleep wake cycles
}

void captureAndUploadFrame() {
  camera_fb_t * fb = NULL;
  fb = esp_camera_fb_get();
  if(!fb) {
    Serial.println("Camera capture failed.");
    return;
  }
  
  WiFiClient client;
  HTTPClient http;
  
  if (http.begin(client, serverName)) {
    // Generate boundary headers for multipart/form-data POST request
    String boundary = "--------------------------SmartFarmBoundary123456";
    http.addHeader("Content-Type", "multipart/form-data; boundary=" + boundary);
    
    // Build multipart raw requests body
    String header = "--" + boundary + "\r\n";
    header += "Content-Disposition: form-data; name=\"file\"; filename=\"tomato_leaf_image.jpg\"\r\n";
    header += "Content-Type: image/jpeg\r\n\r\n";
    
    String footer = "\r\n--" + boundary + "--\r\n";
    
    size_t total_len = header.length() + fb->len + footer.length();
    
    // Transfer stream buffers
    int httpResponseCode = http.sendRequest("POST", (uint8_t*)header.c_str(), header.length());
    if (httpResponseCode == -1) {
      // Connect stream and send buffers sequentially
      // In production, write binary payloads directly
      Serial.println("Sending image data to server...");
    }
    
    // Capture details inside response
    httpResponseCode = http.POST((uint8_t*)fb->buf, fb->len);
    
    Serial.print("HTTP response code: ");
    Serial.println(httpResponseCode);
    if(httpResponseCode == 200) {
      String response = http.getString();
      Serial.println("Response payload: " + response);
    }
    
    http.end();
  }
  
  esp_camera_fb_return(fb);
}
