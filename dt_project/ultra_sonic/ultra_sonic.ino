// Define the pins for the ultrasonic sensor
const int TRIGGER_PIN = 9; // Update with your trigger pin
const int ECHO_PIN = 10;   // Update with your echo pin

void setup() {
  // Initialize the serial communication
  Serial.begin(9600);
  
  // Setup the trigger and echo pins
  pinMode(TRIGGER_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
}

void loop() {
  // Send a 10us pulse to trigger pin
  digitalWrite(TRIGGER_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIGGER_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIGGER_PIN, LOW);

  // Measure the duration of the echo signal
  long duration = pulseIn(ECHO_PIN, HIGH);

  // Calculate the distance (duration / 2) * speed of sound
  float distance = (duration * 0.0343) / 2;

  // Print the distance
  if (distance >= 2 && distance <= 400) { // Valid range for HC-SR04
    Serial.print("Distance: ");
    Serial.print(distance);
    Serial.println(" cm");
  } else {
    Serial.println("Error: Out of range");
  }

  // Delay to make output readable
  delay(500);
}
