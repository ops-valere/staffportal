from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import sqlite3
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import settings

app = Flask(__name__,
            template_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates'),
            static_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static'))
app.secret_key = settings.SECRET_KEY


def get_db():
    conn = sqlite3.connect(settings.DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route('/')
def index():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('dashboard.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        if username == settings.ADMIN_USERNAME and password == settings.ADMIN_PASSWORD:
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('index'))
        return render_template('login.html', error='Invalid credentials')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/api/sensors/latest')
def latest_sensors():
    if not session.get('logged_in'):
        return jsonify({'error': 'unauthorized'}), 401
    conn = get_db()
    rows = conn.execute(
        'SELECT sensor_id, name, value, unit, recorded_at FROM sensor_readings '
        'WHERE id IN (SELECT MAX(id) FROM sensor_readings GROUP BY sensor_id)'
    ).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route('/api/containers')
def containers():
    if not session.get('logged_in'):
        return jsonify({'error': 'unauthorized'}), 401
    conn = get_db()
    rows = conn.execute(
        'SELECT name, status, last_checked FROM containers ORDER BY name'
    ).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route('/api/plugs/<int:plug_id>/toggle', methods=['POST'])
def toggle_plug(plug_id):
    if not session.get('logged_in'):
        return jsonify({'error': 'unauthorized'}), 401
    conn = get_db()
    row = conn.execute('SELECT state FROM smart_plugs WHERE id = ?', (plug_id,)).fetchone()
    if not row:
        conn.close()
        return jsonify({'error': 'not found'}), 404
    new_state = 0 if row['state'] else 1
    conn.execute('UPDATE smart_plugs SET state = ?, last_changed = ? WHERE id = ?',
                 (new_state, datetime.utcnow().isoformat(), plug_id))
    conn.commit()
    conn.close()
    return jsonify({'id': plug_id, 'state': new_state})


if __name__ == '__main__':
    app.run(host=settings.HOST, port=settings.PORT, debug=settings.DEBUG)
