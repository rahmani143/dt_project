#include <ESP8266WiFi.h>
#include <BlynkSimpleEsp8266.h>
#include <FirebaseArduino.h>

// WiFi credentials
char ssid[] = "your_wifi_ssid";
char pass[] = "your_wifi_password";

// Blynk auth token
char auth[] = "your_blynk_auth_token";

// Firebase credentials
#define FIREBASE_HOST "your_project_id.firebaseio.com"  // Your Firebase URL without "https://"
#define FIREBASE_AUTH "your_database_secret"  // Your Firebase database secret

// Variables to store coordinates
float phoneLat = 0.0;
float phoneLon = 0.0;

// Blynk virtual pin for GPS Stream widget
#define V0 V0

// Function to send data to Firebase
void sendDataToFirebase(float lat, float lon) {
  String path = "/coordinates";  // Firebase path
  Firebase.setFloat(path + "/latitude", lat);
  Firebase.setFloat(path + "/longitude", lon);
}

void setup() {
  Serial.begin(9600);

  // Connect to Wi-Fi
  WiFi.begin(ssid, pass);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("Connected to Wi-Fi");

  // Initialize Blynk
  Blynk.begin(auth, ssid, pass);

  // Initialize Firebase
  Firebase.begin(FIREBASE_HOST, FIREBASE_AUTH);
}

void loop() {
  Blynk.run();  // Run Blynk

  // You can send the data to Firebase in the loop if needed
}

// Blynk callback function to get GPS data
BLYNK_WRITE(V0) {
  phoneLat = param[0].asFloat();
  phoneLon = param[1].asFloat();
  Serial.println("Phone coordinates: " + String(phoneLat) + ", " + String(phoneLon));

  // Send coordinates to Firebase
  sendDataToFirebase(phoneLat, phoneLon);
}
