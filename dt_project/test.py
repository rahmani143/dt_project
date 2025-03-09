from machine import Pin
from time import sleep

led = Pin("LED",Pin.OUT)
flag = 0
while True:
    led.value(1)
    print("Light Turned On")
    sleep(1)
    led.value(0)
    print("Turn Off")
    sleep(1)
    
    


