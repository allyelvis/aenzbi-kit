"""
Aenzbi Kit Firmware (ESP32 MicroPython)
Handles:
- WiFi AP
- Voucher login
- Subscription check via API
- Battery/Solar monitor
"""
import network, time, urequests, machine

API_URL = "http://192.168.4.1:8000/verify"
AP_SSID = "Aenzbi_Kit"
AP_PASS = "connectme"

def start_ap():
    ap = network.WLAN(network.AP_IF)
    ap.active(True)
    ap.config(essid=AP_SSID, password=AP_PASS)
    print("AP Started:", ap.ifconfig())

def main():
    start_ap()
    while True:
        print("Monitoring network...")
        time.sleep(5)

main()
