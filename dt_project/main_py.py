from machine import UART, Pin, PWM
import time

# Setup UART for GPS and Arduino communication
gps_uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))  # UART0 for GPS
arduino_uart = UART(1, baudrate=9600, tx=Pin(4), rx=Pin(5))  # UART1 for Arduino

# Setup ultrasonic sensors
trig_left = Pin(10, Pin.OUT)
echo_left = Pin(11, Pin.IN)
trig_right = Pin(12, Pin.OUT)
echo_right = Pin(13, Pin.IN)
trig_forward = Pin(14, Pin.OUT)
echo_forward = Pin(15, Pin.IN)

# Setup motor control pins
# Motor 1 (Left)
motor1_forward = Pin(16, Pin.OUT)
motor1_reverse = Pin(17, Pin.OUT)
enable_motor1 = PWM(Pin(18))
enable_motor1.freq(1000)  # Set frequency for PWM

# Motor 2 (Left)
motor2_forward = Pin(19, Pin.OUT)
motor2_reverse = Pin(20, Pin.OUT)
enable_motor2 = PWM(Pin(21))
enable_motor2.freq(1000)  # Set frequency for PWM

# Motor 3 (Right)
motor3_forward = Pin(22, Pin.OUT)
motor3_reverse = Pin(23, Pin.OUT)
enable_motor3 = PWM(Pin(24))
enable_motor3.freq(1000)  # Set frequency for PWM

# Motor 4 (Right)
motor4_forward = Pin(25, Pin.OUT)
motor4_reverse = Pin(26, Pin.OUT)
enable_motor4 = PWM(Pin(27))
enable_motor4.freq(1000)  # Set frequency for PWM

# Function to get distance from ultrasonic sensor
def get_distance(trig, echo):
    trig.low()
    time.sleep_us(2)
    trig.high()
    time.sleep_us(10)
    trig.low()

    # Wait for the echo signal to start
    start_time = time.ticks_us()
    while echo.value() == 0:
        start_time = time.ticks_us()

    # Wait for the echo signal to end
    end_time = time.ticks_us()
    while echo.value() == 1:
        end_time = time.ticks_us()

    # Calculate the duration and distance
    duration = time.ticks_diff(end_time, start_time)
    distance = (duration / 2) * 0.0343  # Calculate distance in cm
    return distance

# Function to parse GPS data (simplified for NMEA strings)
def parse_gps(data):
    parts = data.split(',')
    if parts[0] == "$GPGGA":  # Check for GPGGA sentence
        try:
            latitude = float(parts[2])
            longitude = float(parts[4])
            return latitude, longitude
        except ValueError:
            return None, None
    return None, None

# Function to calculate direction based on GPS coordinates
def calculate_direction(current_lat, current_lon, target_lat, target_lon):
    # Simplified calculation logic for direction
    if target_lat > current_lat:
        return "forward"
    elif target_lat < current_lat:
        return "backward"
    elif target_lon > current_lon:
        return "right"
    else:
        return "left"

# Function to control motors
def move_luggage(direction):
    if direction == "forward":
        motor1_forward.high()
        motor1_reverse.low()
        motor2_forward.high()
        motor2_reverse.low()
        motor3_forward.high()
        motor3_reverse.low()
        motor4_forward.high()
        motor4_reverse.low()
        enable_motor1.duty_u16(65535)  # Full speed for Motor 1
        enable_motor2.duty_u16(65535)  # Full speed for Motor 2
        enable_motor3.duty_u16(65535)  # Full speed for Motor 3
        enable_motor4.duty_u16(65535)  # Full speed for Motor 4
    elif direction == "backward":
        motor1_forward.low()
        motor1_reverse.high()
        motor2_forward.low()
        motor2_reverse.high()
        motor3_forward.low()
        motor3_reverse.high()
        motor4_forward.low()
        motor4_reverse.high()
        enable_motor1.duty_u16(65535)  # Full speed for Motor 1
        enable_motor2.duty_u16(65535)  # Full speed for Motor 2
        enable_motor3.duty_u16(65535)  # Full speed for Motor 3
        enable_motor4.duty_u16(65535)  # Full speed for Motor 4
    elif direction == "right":
        motor1_forward.high()
        motor1_reverse.low()
        motor2_forward.high()
        motor2_reverse.low()
        motor3_forward.low()
        motor3_reverse.high()
        motor4_forward.low()
        motor4_reverse.high()
        enable_motor1.duty_u16(65535)  # Full speed for Motor 1
        enable_motor2.duty_u16(65535)  # Full speed for Motor 2
        enable_motor3.duty_u16(65535)  # Full speed for Motor 3
        enable_motor4.duty_u16(65535)  # Full speed for Motor 4
    elif direction == "left":
        motor1_forward.low()
        motor1_reverse.high()
        motor2_forward.low()
        motor2_reverse.high()
        motor3_forward.high()
        motor3_reverse.low()
        motor4_forward.high()
        motor4_reverse.low()
        enable_motor1.duty_u16(65535)  # Full speed for Motor 1
        enable_motor2.duty_u16(65535)  # Full speed for Motor 2
        enable_motor3.duty_u16(65535)  # Full speed for Motor 3
        enable_motor4.duty_u16(65535)  # Full speed for Motor 4
    else:
        enable_motor1.duty_u16(0)  # Stop Motor 1
        enable_motor2.duty_u16(0)  # Stop Motor 2
        enable_motor3.duty_u16(0)  # Stop Motor 3
        enable_motor4.duty_u16(0)  # Stop Motor 4

# Main loop
while True:
    # Read data from GPS module
    if gps_uart.any():
        gps_data = gps_uart.readline().decode('utf-8').strip()
        current_lat, current_lon = parse_gps(gps_data)
        if current_lat and current_lon:
            print(f"Current GPS coordinates: {current_lat}, {current_lon}")
            # Send GPS coordinates to Arduino
            arduino_uart.write(f"{current_lat},{current_lon}\n")

    # Check for incoming phone coordinates from Arduino
    if arduino_uart.any():
        data = arduino_uart.readline().decode('utf-8').strip()
        try:
            phone_lat, phone_lon = map(float, data.split(','))
            print(f"Received phone coordinates: {phone_lat}, {phone_lon}")
            
            # Calculate direction to phone coordinates
            direction = calculate_direction(current_lat, current_lon, phone_lat, phone_lon)

            # Check for obstacles
            distance_forward = get_distance(trig_forward, echo_forward)
            distance_left = get_distance(trig_left, echo_left)
            distance_right = get_distance(trig_right, echo_right)

            if distance_forward < 30:
                print("Obstacle detected ahead!")
                if distance_left > distance_right:
                    move_luggage("left")
                elif distance_right > distance_left:
                    move_luggage("right")
                else:
                    move_luggage("right")  # Default to right if equal
            else:
                move_luggage(direction)
            
        except ValueError:
            print("Invalid coordinates received")
        
    time.sleep(1)  # Delay for smoother operation
