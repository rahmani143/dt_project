#include <SoftwareSerial.h>
#include <ESP8266WiFi.h>
#include <FirebaseArduino.h>  // Use the Firebase library for ESP8266

// WiFi Credentials
#define WIFI_SSID "Ibrahim"
#define WIFI_PASSWORD "00000000"

// Firebase Credentials
#define FIREBASE_HOST "https://autoluggage-default-rtdb.firebaseio.com/"  // Your Firebase URL without "https://"
#define FIREBASE_AUTH "0uXAcZzp00kSsXhekgkk0tDrvkxHW5QjGPLgcwuo"  // Your Firebase database secret

// Create instances for SoftwareSerial and Firebase
SoftwareSerial espSerial(2, 3); // RX, TX for ESP-01
float phoneLat = 0.0;
float phoneLon = 0.0;

// Function to connect to Wi-Fi
void connectWiFi() {
  Serial.print("Connecting to WiFi...");
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  
  Serial.println("Connected to WiFi!");
}

// Function to send data to Firebase
void sendDataToFirebase(float lat, float lon) {
  String path = "/coordinates";  // Firebase path
  Firebase.setFloat(path + "/latitude", lat);
  Firebase.setFloat(path + "/longitude", lon);
}

// Setup function
void setup() {
  Serial.begin(9600);  // Serial Monitor
  espSerial.begin(9600);  // ESP Serial
  
  connectWiFi();
  
  // Initialize Firebase
  Firebase.begin(FIREBASE_HOST, FIREBASE_AUTH);
}

// Loop function
void loop() {
  // Check if data is available from ESP-01
  if (espSerial.available()) {
    String data = espSerial.readStringUntil('\n');
    Serial.println("Received phone coordinates: " + data);
    
    // Parse phone coordinates
    int commaIndex = data.indexOf(',');
    if (commaIndex > 0) {
      phoneLat = data.substring(0, commaIndex).toFloat();
      phoneLon = data.substring(commaIndex + 1).toFloat();
      
      // Send coordinates to Firebase
      sendDataToFirebase(phoneLat, phoneLon);
    }
  }
  
  // Check if data is available from Raspberry Pi Pico
  if (Serial.available()) {
    String gpsData = Serial.readStringUntil('\n');
    Serial.println("Received GPS coordinates from Pico: " + gpsData);
    // Process or forward this data as needed
  }
  
  delay(1000);  // Delay for smoother operation
}
