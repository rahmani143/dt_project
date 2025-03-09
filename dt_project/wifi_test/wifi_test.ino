void setup() {
  // Initialize Serial for both Monitor and ESP-01 communication
  Serial.begin(115200);
  delay(2000); // Give some time for the ESP-01 to initialize
  Serial.println("Initializing ESP-01...");

  // Test the ESP-01 module
  sendATCommand("AT", "OK", 2000);
  sendATCommand("AT+CWMODE=1", "OK", 2000); // Set to client mode

  // Connect to WiFi
  String ssid = "Ibrahim";
  String password = "00000000";
  sendATCommand("AT+CWJAP=\"" + ssid + "\",\"" + password + "\"", "OK", 10000);

  Serial.println("Setup complete.");
}

void loop() {
  // Your main code goes here
}

// Function to send AT command and wait for a response
void sendATCommand(String command, String expectedResponse, unsigned long timeout) {
  Serial.println(command); // Send the command to ESP-01
  unsigned long startTime = millis();

  // Wait for a response
  while (millis() - startTime < timeout) {
    if (Serial.available()) {
      String response = Serial.readString();
      Serial.println(response); // Print the response to Serial Monitor
      if (response.indexOf(expectedResponse) != -1) {
        Serial.println("Command successful: " + command);
        return;
      }
    }
  }
  Serial.println("Command failed: " + command);
}
