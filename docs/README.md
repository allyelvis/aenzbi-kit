# Aenzbi Kit

## Features
- Voucher/Subscription WiFi Access
- Payments via Visa, Mobile Money, Crypto
- Cloud Dashboard
- Solar/Battery Power
- 50km WiFi/LoRa Coverage

## Build Steps
### Firmware
1. Install esptool + ampy
   \`\`\`
   pip install esptool adafruit-ampy
   \`\`\`
2. Flash MicroPython
   \`\`\`
   esptool.py --chip esp32 --port /dev/ttyUSB0 erase_flash
   esptool.py --chip esp32 --port /dev/ttyUSB0 write_flash -z 0x1000 esp32-*.bin
   \`\`\`
3. Upload firmware
   \`\`\`
   ampy --port /dev/ttyUSB0 put firmware/main.py
   \`\`\`

### Backend
\`\`\`
cd backend
pip install flask stripe
python app.py
\`\`\`

### Frontend
\`\`\`
cd frontend
npm install
npm start
\`\`\`
