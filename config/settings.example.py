"""Example settings file. Copy to settings.py and fill in your own values."""
import os

DB_PATH = os.environ.get('HOMELAB_DB_PATH', '/path/to/homelab.db')
SECRET_KEY = os.environ.get('HOMELAB_SECRET_KEY', 'generate-a-real-one')

HOST = '127.0.0.1'
PORT = 5000
DEBUG = False

ADMIN_USERNAME = os.environ.get('HOMELAB_ADMIN_USER', 'admin')
ADMIN_PASSWORD = os.environ.get('HOMELAB_ADMIN_PASS', 'set-via-env')

SENSOR_POLL_INTERVAL = 60
PLUG_NETWORK_CIDR = '192.168.1.0/24'
