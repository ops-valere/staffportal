"""Reads docker container status via the docker CLI and updates the dashboard DB.

Just shells out to `docker ps` and parses the output - we don't need
the full python docker SDK for this.
"""
import subprocess
import sqlite3
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import settings


def list_containers():
    try:
        out = subprocess.check_output(
            ['docker', 'ps', '-a', '--format', '{{.Names}}|{{.Status}}'],
            text=True
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []

    containers = []
    for line in out.strip().splitlines():
        if '|' not in line:
            continue
        name, status = line.split('|', 1)
        containers.append({'name': name.strip(), 'status': status.strip()})
    return containers


def main():
    containers = list_containers()
    conn = sqlite3.connect(settings.DB_PATH)
    try:
        now = datetime.utcnow().isoformat()
        for c in containers:
            existing = conn.execute('SELECT id FROM containers WHERE name = ?', (c['name'],)).fetchone()
            if existing:
                conn.execute(
                    'UPDATE containers SET status = ?, last_checked = ? WHERE name = ?',
                    (c['status'], now, c['name'])
                )
            else:
                conn.execute(
                    'INSERT INTO containers (name, status, last_checked) VALUES (?, ?, ?)',
                    (c['name'], c['status'], now)
                )
        conn.commit()
        print(f"Updated {len(containers)} container(s)")
    finally:
        conn.close()


if __name__ == '__main__':
    main()
