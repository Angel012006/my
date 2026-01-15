# ================================
# IoT Based Home Automation
# NodeMCU ESP8266 + Blynk IoT
# Language : MicroPython
# ================================

import network
import time
from machine import Pin
import BlynkLib

# -------- Blynk Auth Token --------
BLYNK_AUTH = "NdfpSGq663xSS5HJX-Yi8a2ZvbwFtaE"

# -------- WiFi Credentials --------
WIFI_SSID = "Galaxy F16 5G 0366"
WIFI_PASS = "angel@ariel01"

# -------- Relay Pins --------------
relay1 = Pin(5, Pin.OUT)   # D1 → Bulb 1
relay2 = Pin(4, Pin.OUT)   # D2 → Bulb 2

# Turn OFF initially
relay1.value(1)
relay2.value(1)

# -------- WiFi Connection ---------
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(WIFI_SSID, WIFI_PASS)

while not wifi.isconnected():
    time.sleep(1)

print("WiFi Connected")

# -------- Blynk Connection --------
blynk = BlynkLib.Blynk(BLYNK_AUTH)

# -------- Button V0 → Relay 1 -----
@blynk.on("V0")
def bulb1_control(value):
    if int(value[0]) == 1:
        relay1.value(0)   # ON
    else:
        relay1.value(1)   # OFF

# -------- Button V1 → Relay 2 -----
@blynk.on("V1")
def bulb2_control(value):
    if int(value[0]) == 1:
        relay2.value(0)   # ON
    else:
        relay2.value(1)   # OFF

# -------- Main Loop ---------------
while True:
    blynk.run()
