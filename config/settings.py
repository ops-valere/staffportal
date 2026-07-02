"""Dashboard settings. Override with environment vars in production."""
import os

# Database
DB_PATH = os.environ.get('HOMELAB_DB_PATH', os.path.join(os.path.dirname(os.path.dirname(__file__)), 'homelab.db'))

# Flask
SECRET_KEY = os.environ.get('HOMELAB_SECRET_KEY', 'change-this-in-prod-pls')
HOST = '127.0.0.1'
PORT = 5000
DEBUG = False

# Default admin credentials (used at first run, persisted to DB on init)
# See db/seed.sql for the actual seeded password.
ADMIN_USERNAME = 'valere'
ADMIN_PASSWORD = os.environ.get('HOMELAB_ADMIN_PASS', 'change-me')

# Sensor polling
SENSOR_POLL_INTERVAL = 60  # seconds

# Smart plug network
PLUG_NETWORK_CIDR = '192.168.1.0/24'
