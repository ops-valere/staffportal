"""Polls connected sensors and writes readings to the dashboard DB.

Intended to be run as a background process, e.g. via a systemd timer or
just a `while true; sleep 60` wrapper.
"""
import sqlite3
import random
import sys
import os
import time
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import settings


SENSORS = [
    {'id': 'temp-livingroom', 'name': 'Living Room Temp', 'unit': 'C', 'range': (22, 28)},
    {'id': 'temp-server-rack', 'name': 'Server Rack Temp', 'unit': 'C', 'range': (28, 42)},
    {'id': 'temp-outdoor', 'name': 'Outdoor Temp', 'unit': 'C', 'range': (25, 34)},
    {'id': 'humidity-livingroom', 'name': 'Living Room Humidity', 'unit': '%', 'range': (55, 80)},
    {'id': 'nas-disk-usage', 'name': 'NAS Disk Usage', 'unit': '%', 'range': (60, 75)},
]


def read_sensor(sensor):
    # In real life this would talk to MQTT / Zigbee bridge / 1-wire etc.
    # For now, fake it with realistic-ish noise.
    lo, hi = sensor['range']
    return round(random.uniform(lo, hi), 2)


def main():
    conn = sqlite3.connect(settings.DB_PATH)
    try:
        for sensor in SENSORS:
            value = read_sensor(sensor)
            conn.execute(
                'INSERT INTO sensor_readings (sensor_id, name, value, unit, recorded_at) '
                'VALUES (?, ?, ?, ?, ?)',
                (sensor['id'], sensor['name'], value, sensor['unit'], datetime.utcnow().isoformat())
            )
            print(f"[{sensor['id']}] {value} {sensor['unit']}")
        conn.commit()
    finally:
        conn.close()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--loop':
        while True:
            main()
            time.sleep(settings.SENSOR_POLL_INTERVAL)
    else:
        main()
