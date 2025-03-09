from machine import Pin, UART
import time

# Configure UART
uart = UART(0, baudrate=115200, tx=Pin(0), rx=Pin(1))

# WiFi configuration
SSID = 'Ibrahim'  # Replace with your WiFi SSID
PASSWORD = '00000000'  # Replace with your WiFi password

# Function to send AT commands to ESP8266
def send_command(command, timeout=2):
    uart.write(command + '\r\n')
    time.sleep(timeout)
    response = uart.read()
    if response:
        return response.decode('utf-8')
    return ''

def connect_wifi():
    print("Connecting to WiFi...")
    send_command('AT')  # Check if ESP8266 is working
    send_command('AT+CWMODE=1')  # Set to station mode
    response = send_command('AT+CWJAP="{}","{}"'.format(SSID, PASSWORD))
    print(response)

def send_http_get():
    print("Sending HTTP GET request...")
    send_command('AT+CIPSTART="TCP","httpbin.org",80')  # Open TCP connection
    http_get_request = "GET /get HTTP/1.1\r\nHost: httpbin.org\r\nConnection: close\r\n\r\n"
    uart.write('AT+CIPSEND={}\r\n'.format(len(http_get_request)))  # Specify the length of the request
    time.sleep(1)
    uart.write(http_get_request)  # Send the actual request
    time.sleep(2)  # Wait for the response
    response = uart.read()  # Read the response
    print(response.decode('utf-8'))  # Print the response

def main():
    connect_wifi()
    send_http_get()

if __name__ == "__main__":
    main()
