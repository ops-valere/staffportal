-- Initial seed data for the homelab dashboard.
-- Smart plug entries, default admin user, and a couple of containers
-- so the UI isn't empty on first run.

INSERT INTO smart_plugs (name, ip_address, state, last_changed) VALUES
('Desk Lamp', '192.168.1.41', 0, '2024-04-01T10:00:00'),
('3D Printer', '192.168.1.42', 0, '2024-04-01T10:00:00'),
('Server Rack Fan', '192.168.1.43', 1, '2024-04-01T10:00:00'),
('Aquarium Heater', '192.168.1.44', 1, '2024-04-01T10:00:00');

INSERT INTO containers (name, status, last_checked) VALUES
('pihole', 'Up 3 days', '2024-04-01T10:00:00'),
('jellyfin', 'Up 3 days', '2024-04-01T10:00:00'),
('homeassistant', 'Up 6 hours', '2024-04-01T10:00:00'),
('nginx-proxy', 'Up 3 days', '2024-04-01T10:00:00');

-- Default admin login for the dashboard.
-- TODO: rotate this before exposing the dashboard beyond the LAN.
INSERT INTO dashboard_users (username, password_hash, role, created_at) VALUES
('admin', 'REPLACE_ON_FIRST_RUN', 'valere', '2024-03-15T22:14:00');
