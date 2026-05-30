# Biodegradability Logger

Raspberry Pi based biodegradability monitoring platform.

## Sensors

- DS18B20 Waterproof Temperature Sensor
- DHT22 Temperature and Humidity Sensor

## Logged Data

- Timestamp
- Ambient Temperature
- Relative Humidity
- Compost Temperature

## Google Sheets Integration

Create your own Google Service Account and place:

credentials.json

in the project root.

Update:

```python
SHEET_ID = "YOUR_GOOGLE_SHEET_ID"
```

inside logger.py.

## Hardware

- Raspberry Pi 4
- DS18B20
- DHT22
- 4.7kΩ pull-up resistor
