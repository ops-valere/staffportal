# Homelab Dashboard

A small personal dashboard for monitoring my home lab — temperature sensors, NAS storage usage,
docker container health, and a few smart-plug toggles. Built mostly so I can stop SSH-ing into
everything individually.

## Stack

- Flask (Python 3.10+)
- SQLite (just one file, no need for anything heavier)
- Bootstrap 5 for the UI (no React, no build step, keeping it simple)
- A handful of background scripts that poll the sensors and write to the DB

## Running it locally

```bash
git clone https://github.com/kasturixbm5/homelab-dashboard.git
cd homelab-dashboard
pip install -r requirements.txt
python scripts/init_db.py
python src/app.py
```

Then open http://127.0.0.1:5000 in a browser.

## Configuration

All config lives in `config/settings.py` — DB path, sensor polling interval,
admin credentials for the dashboard, etc. Don't commit changes to that file
with real secrets, use environment variables instead (see `config/settings.example.py`).

## TODO

- [ ] Move dashboard auth to proper sessions instead of basic auth
- [ ] Add a way to silence noisy sensors
- [ ] Graph history beyond 24h
- [ ] Hook up the Sonoff plugs properly (currently hardcoded IPs)
- [ ] Backups for the SQLite DB

## License

MIT. Do whatever you want with it.

## Screenshots

Coming soon.

## Screenshots

Coming soon.
