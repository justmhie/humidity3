import serial
import time
import json
import csv
import os
from datetime import datetime

PORT = 'COM2'
BAUDRATE = 9600
CSV_FILE = 'sensor_data.csv'

# Open Serial Port
try:
    ser = serial.Serial(PORT, BAUDRATE, timeout=1)
    print("✓ Serial port opened")
except Exception as e:
    print("✗ Serial error:", e)
    exit()

# Create CSV with headers
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            "Timestamp",
            "Temperature_C",
            "Temperature_F",
            "Gas_Percentage",
            "Humidity"
        ])

print("Waiting for ESP32 data...")

try:
    while True:
        if ser.in_waiting > 0:
            line = ser.readline().decode().strip()
            print("Received:", line)

            try:
                data = json.loads(line)

                row = [
                    datetime.now().strftime("%H:%M:%S"),
                    data.get("temperature_c"),
                    data.get("temperature_f"),
                    data.get("gas_level"),
                    data.get("humidity")
                ]

                with open(CSV_FILE, 'a', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(row)

                print("✓ Saved to CSV")

            except json.JSONDecodeError:
                print("✗ Invalid JSON")

        time.sleep(1)

except KeyboardInterrupt:
    print("\nStopped.")
    ser.close()
