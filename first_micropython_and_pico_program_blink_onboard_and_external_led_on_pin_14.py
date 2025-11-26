# This code will work when running in Thonny using your computers interpreter

# import machine as mc
# # from machine import Pin
# import time
# 
# # Define pins
# onboard_led = mc.Pin(25, mc.Pin.OUT)
# external_led_1 = mc.Pin(14, mc.Pin.OUT)
# 
# onboard_led.on()
# external_led_1.on()
# 
# time.sleep(1)
# 
# onboard_led.off()
# external_led_1.off()
# 
# while True:
#     onboard_led.on()
#     external_led_1.off()
#     time.sleep(0.2)
#     external_led_1.on()
#     onboard_led.off()
#     time.sleep(0.2)


# But if you want this code to run the the RPI Pico itself you need to use its utime library instead


# Wiring diagram ---

# [PIN 18 (GND)] -> [LED NEGATIVE]
# [PIN 19 (GPIO 14)] -> [100 OHM RESISTOR] -> [LED POSITVE]

# (PIN 18 [GND]) -> (LED - ) <-> (LED + ) -> (100 OHM RES) -> (PIN 19 [GPIO 14]) 


# This code turns both LEDS on for 1 second then turns them on and off consecutively every 0.2 seconds, on every 10 iterations it turns both on temporarily for 0.5 seconds

import machine as mc
import utime # Special library

# Define pins
onboard_led = mc.Pin(25, mc.Pin.OUT)
external_led_1 = mc.Pin(14, mc.Pin.OUT)

onboard_led.on()
external_led_1.on()

utime.sleep(1)

onboard_led.off()
external_led_1.off()

step = 0
while True:
    if step % 10 == 0:
        onboard_led.on()
        utime.sleep(0.5)
        onboard_led.off()
    onboard_led.on()
    external_led_1.off()
    utime.sleep(0.2)
    external_led_1.on()
    onboard_led.off()
    utime.sleep(0.2)
    step += 1
