from machine import UART, Pin
import time

# Constants for the GPS module
RX_PIN = 1  # GPIO pin for RX (GPS module)
TX_PIN = 0  # GPIO pin for TX (GPS module)
GPS_BAUD = 9600  # Set baud rate to 9600

# Initialize UART for GPS communication
gps_uart = UART(0, baudrate=GPS_BAUD, tx=Pin(TX_PIN), rx=Pin(RX_PIN))

# To hold latitude and longitude readings for averaging
latitudes = []
longitudes = []
MAX_READINGS = 5  # Number of readings to average

def parse_gps_data(gps_data):
    """Parse NMEA sentences to extract latitude and longitude."""
    global latitudes, longitudes
    try:
        # Ensure gps_data is not None
        if not gps_data:
            print("No GPS data received.")
            return

        gps_data_str = gps_data.decode('utf-8')
        lines = gps_data_str.split('\r\n')
        
        # Print raw NMEA sentences for debugging
        for line in lines:
            if line:
                print("NMEA Sentence:", line)
            
            if line.startswith('$GPGGA') or line.startswith('$GPRMC'):
                parts = line.split(',')
                if len(parts) > 6:
                    try:
                        latitude = parts[2]
                        latitude_direction = parts[3]
                        longitude = parts[4]
                        longitude_direction = parts[5]

                        if latitude and longitude:
                            # Convert latitude to decimal degrees
                            lat_deg = float(latitude[:2]) + float(latitude[2:]) / 60
                            if latitude_direction == 'S':
                                lat_deg = -lat_deg

                            # Convert longitude to decimal degrees
                            lon_deg = float(longitude[:3]) + float(longitude[3:]) / 60
                            if longitude_direction == 'W':
                                lon_deg = -lon_deg
                            
                            # Store the latest readings
                            latitudes.append(lat_deg)
                            longitudes.append(lon_deg)

                            # Maintain only the last MAX_READINGS
                            if len(latitudes) > MAX_READINGS:
                                latitudes.pop(0)
                            if len(longitudes) > MAX_READINGS:
                                longitudes.pop(0)

                            # Calculate the average
                            avg_lat = sum(latitudes) / len(latitudes)
                            avg_lon = sum(longitudes) / len(longitudes)

                            print(f"Average Latitude: {avg_lat:.6f}, Average Longitude: {avg_lon:.6f}")
                        else:
                            print("Invalid latitude or longitude.")
                    except ValueError:
                        print("Error converting latitude or longitude to float.")
    except Exception as e:
        print("Error parsing GPS data:", e)

# Main loop
def main():
    print("Waiting for GPS data...")

    while True:
        if gps_uart.any():
            gps_data = gps_uart.read()
            if gps_data:  # Check if data was successfully read
                parse_gps_data(gps_data)
            else:
                print("No data available from GPS module.")

        time.sleep(1)  # Delay to avoid flooding the output

if __name__ == "__main__":
    main()
