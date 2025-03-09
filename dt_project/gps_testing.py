from machine import UART, Pin
import utime

# Setup UART on GPIO pins for communication
uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

def parse_gps_data(nmea_sentence):
    # Split the NMEA sentence into its components
    parts = nmea_sentence.split(',')

    # Ensure the sentence is a valid GPRMC sentence
    if parts[0] == "$GPRMC" and parts[2] == 'A':  # 'A' indicates valid data
        # Latitude and Longitude are in parts 3, 4, 5, 6 respectively
        raw_lat = parts[3]
        lat_dir = parts[4]
        raw_lon = parts[5]
        lon_dir = parts[6]

        # Convert latitude and longitude from NMEA format to degrees
        latitude = convert_to_degrees(raw_lat, lat_dir)
        longitude = convert_to_degrees(raw_lon, lon_dir)

        return latitude, longitude
    return None, None

def convert_to_degrees(raw_value, direction):
    # Raw NMEA latitude/longitude is in the format ddmm.mmmm or dddmm.mmmm
    # We need to convert this to decimal degrees
    if len(raw_value) == 9:  # Latitude format: ddmm.mmmm
        degrees = float(raw_value[:2])
        minutes = float(raw_value[2:])
    else:  # Longitude format: dddmm.mmmm
        degrees = float(raw_value[:3])
        minutes = float(raw_value[3:])

    decimal_degrees = degrees + (minutes / 60)

    # If direction is South or West, make it negative
    if direction == 'S' or direction == 'W':
        decimal_degrees *= -1

    return decimal_degrees

def read_gps():
    buffer = ""  # To store partial data received

    # Continuously read data from GPS module
    while True:
        uart.flush()  # Clear the UART buffer
        if uart.any():
            try:
                # Read available data from UART
                buffer += uart.read().decode('utf-8')

                # Check if we have a complete line
                if '\n' in buffer:
                    lines = buffer.splitlines()
                    buffer = lines[-1]  # Keep the incomplete line in buffer

                    # Parse each complete line
                    for line in lines[:-1]:
                        lat, lon = parse_gps_data(line)
                        if lat is not None and lon is not None:
                            print(f"Latitude: {lat}, Longitude: {lon}")

            except Exception as e:  # Catch any exception and print its details
                print(f"Error occurred: {e}")
                buffer = ""  # Reset buffer if there's an error

        utime.sleep(1)

# Start reading GPS data
read_gps()
