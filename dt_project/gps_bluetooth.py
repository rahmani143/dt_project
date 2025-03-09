from machine import UART, Pin
import utime
from micropyGPS import MicropyGPS

# Initialize GPS
uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))
my_gps = MicropyGPS()

print("Starting GPS...")

while True:
    if uart.any():
        sentence = uart.readline()
        for char in sentence:
            my_gps.update(chr(char))
        
        if my_gps.latitude[0] != 0.0 and my_gps.longitude[0] != 0.0:  # Check if location data is available
            # Get latitude and longitude in degrees
            latitude = my_gps.latitude[0] + my_gps.latitude[1] / 60.0
            longitude = my_gps.longitude[0] + my_gps.longitude[1] / 60.0

            # Print latitude and longitude to the serial console
            print("Latitude: {:.6f}".format(latitude))
            print("Longitude: {:.6f}".format(longitude))

            # Optionally print altitude if available
            if my_gps.altitude is not None:
                print("Altitude:", my_gps.altitude, "m")
        
    utime.sleep(1)
