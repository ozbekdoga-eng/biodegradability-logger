import time
import board
import adafruit_dht
from w1thermsensor import W1ThermSensor
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

# ==========================
# Google Sheets Configuration
# ==========================

SHEET_ID = "YOUR_GOOGLE_SHEET_ID"
RANGE_NAME = "Sayfa1!A:D"

SERVICE_ACCOUNT_FILE = "credentials.json"

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets"
]

# ==========================
# Google Sheets Authentication
# ==========================

creds = Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE,
    scopes=SCOPES
)

service = build(
    "sheets",
    "v4",
    credentials=creds
)

sheet = service.spreadsheets()

# ==========================
# Sensors
# ==========================

dht_device = adafruit_dht.DHT22(board.D17)

ds_sensor = W1ThermSensor()

print("🟢 Logger started. Logging data every 60 seconds...")

while True:

    try:

        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

        # DS18B20 Compost Temperature
        compost_temp = ds_sensor.get_temperature()

        # DHT22 Retry Logic
        ambient_temp = None
        humidity = None

        for _ in range(3):
            try:
                ambient_temp = dht_device.temperature
                humidity = dht_device.humidity

                if ambient_temp is not None and humidity is not None:
                    break

            except RuntimeError:
                time.sleep(2)

        if ambient_temp is None or humidity is None:
            print("⚠️ DHT22 read failed. Skipping entry.")
            time.sleep(60)
            continue

        row = [[
            timestamp,
            f"{ambient_temp:.1f}",
            f"{humidity:.1f}",
            f"{compost_temp:.1f}"
        ]]

        sheet.values().append(
            spreadsheetId=SHEET_ID,
            range=RANGE_NAME,
            valueInputOption="USER_ENTERED",
            body={"values": row}
        ).execute()

        print("✅ Logged to Google Sheets:", row)

    except Exception as e:
        print(f"❌ Error: {e}")

    time.sleep(60)
