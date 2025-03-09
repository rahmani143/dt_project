#include <ESP8266WiFi.h>
#include <FirebaseESP8266.h>

// Your Wi-Fi credentials
const char* ssid = "Ibrahim";
const char* password = "00000000";

// Your Firebase project credentials
#define FIREBASE_HOST "autoluggage-default-rtdb.firebaseio.com"
#define FIREBASE_AUTH "0uXAcZzp00kSsXhekgkk0tDrvkxHW5QjGPLgcwuo"

FirebaseData firebaseData;
FirebaseConfig config;
FirebaseAuth auth;

void setup() {
  Serial.begin(115200);
  
  // Connect to Wi-Fi
  WiFi.begin(ssid, password);
  Serial.print("Connecting to Wi-Fi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("Connected to Wi-Fi");

  // Firebase setup
  config.host = FIREBASE_HOST;
  config.signer.tokens.legacy_token = FIREBASE_AUTH;

  Firebase.begin(&config, &auth);
  Firebase.reconnectWiFi(true);
  
  if (Firebase.ready()) {
    Serial.println("Firebase connected successfully");
  } else {
    Serial.println("Firebase initialization failed!");
    return;
  }
}

void loop() {
  float latitude = 17.385044;
  float longitude = 78.486671;

  if (Firebase.setFloat(firebaseData, "/luggage/coordinates/latitude", latitude)) {
    Serial.println("Latitude uploaded successfully");
  } else {
    Serial.print("Failed to upload latitude: ");
    Serial.println(firebaseData.errorReason());
  }

  if (Firebase.setFloat(firebaseData, "/luggage/coordinates/longitude", longitude)) {
    Serial.println("Longitude uploaded successfully");
  } else {
    Serial.print("Failed to upload longitude: ");
    Serial.println(firebaseData.errorReason());
  }

  delay(5000);

  float phoneLatitude = 0.0;
  float phoneLongitude = 0.0;

  if (Firebase.getFloat(firebaseData, "/phone/coordinates/latitude")) {
    if (firebaseData.dataType() == "float") {
      phoneLatitude = firebaseData.floatData();
      Serial.print("Fetched Phone Latitude: ");
      Serial.println(phoneLatitude);
    }
  } else {
    Serial.print("Failed to fetch phone latitude: ");
    Serial.println(firebaseData.errorReason());
  }

  if (Firebase.getFloat(firebaseData, "/phone/coordinates/longitude")) {
    if (firebaseData.dataType() == "float") {
      phoneLongitude = firebaseData.floatData();
      Serial.print("Fetched Phone Longitude: ");
      Serial.println(phoneLongitude);
    }
  } else {
    Serial.print("Failed to fetch phone longitude: ");
    Serial.println(firebaseData.errorReason());
  }

  delay(5000);
}
