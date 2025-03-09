#include <TinyGPS++.h>
#include <SoftwareSerial.h>

// Choose two Arduino pins to use for software serial
int RXPin = 0;
int TXPin = 1;

int GPSBaud = 9600;

// Create a TinyGPS++ object
TinyGPSPlus gps;

// Create a software serial port called "gpsSerial"
SoftwareSerial gpsSerial(RXPin, TXPin);

void setup()
{
  // Start the Arduino hardware serial port at 9600 baud
  Serial.begin(9600);

  // Start the software serial port at the GPS's default baud
  gpsSerial.begin(GPSBaud);

  Serial.println("Waiting for GPS fix...");
}

void loop()
{
  // Continuously read data from the GPS module
  while (gpsSerial.available() > 0)
  {
    char c = gpsSerial.read();
    gps.encode(c);
    Serial.write(c);  // Output raw data to the serial monitor for debugging
  }

  // Debug: Show how many characters have been processed
  Serial.print("Chars processed: ");
  Serial.println(gps.charsProcessed());

  // Display GPS location if valid
  if (gps.location.isValid())
  {
    displayInfo();
  }
  else
  {
    Serial.println("Waiting for valid location...");
  }

  delay(1000);  // Wait for 1 second before checking again
}

void displayInfo()
{
  Serial.print("Latitude: ");
  Serial.println(gps.location.lat(), 6);
  Serial.print("Longitude: ");
  Serial.println(gps.location.lng(), 6);
  Serial.print("Altitude: ");
  Serial.println(gps.altitude.meters());

  Serial.print("Date: ");
  Serial.print(gps.date.month());
  Serial.print("/");
  Serial.print(gps.date.day());
  Serial.print("/");
  Serial.println(gps.date.year());

  Serial.print("Time: ");
  Serial.print(gps.time.hour());
  Serial.print(":");
  Serial.print(gps.time.minute());
  Serial.print(":");
  Serial.print(gps.time.second());
  Serial.print(".");
  Serial.println(gps.time.centisecond());

  Serial.println();
}
