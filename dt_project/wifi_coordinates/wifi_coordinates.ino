#include <ESP8266WiFi.h>
#include <FirebaseESP8266.h>

// Your Wi-Fi credentials
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

// Your Firebase project credentials
#define FIREBASE_HOST "YOUR_FIREBASE_PROJECT.firebaseio.com"
#define FIREBASE_AUTH "YOUR_FIREBASE_DATABASE_SECRET"

// Firebase objects
FirebaseData firebaseData;
FirebaseConfig config;
FirebaseAuth auth;

void setup() {
  Serial.begin(115200);
  WiFi.begin(ssid, password);
  Serial.print("Connecting to Wi-Fi");
  
  // Wait for connection
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println();
  Serial.println("Connected to Wi-Fi");

  // Configure Firebase
  config.host = FIREBASE_HOST;
  config.signer.tokens.legacy_token = FIREBASE_AUTH;
  
  // Initialize Firebase
  Firebase.begin(&config, &auth);
  Firebase.reconnectWiFi(true);

  // Ensure the connection is established
  if (!Firebase.ready()) {
    Serial.println("Firebase initialization failed!");
    return;
  }

  Serial.println("Firebase connected successfully");
}

void loop() {
  // Example coordinates to send
  float latitude = 17.385044;
  float longitude = 78.486671;
  
  // Construct the JSON object for coordinates
  FirebaseJson json;
  json.set("latitude", latitude);
  json.set("longitude", longitude);

  // Push JSON data to Firebase
  if (Firebase.RTDB.setJSON(&firebaseData, "/luggage/coordinates", &json)) {
    Serial.println("Coordinates sent successfully");
  } else {
    Serial.print("Failed to send coordinates: ");
    Serial.println(firebaseData.errorReason());
  }

  delay(5000);  // Send data every 5 seconds
}
