# Setup Notes

Random notes-to-self while building this. Not authoritative.

## NAS

- Synology DS220+, two 4TB WD Reds in SHR.
- NFS share mounted at `/mnt/nas` on the server box.
- SMB enabled for the laptops, NFS for the linux side.

## Sensors

- Living room temp/humidity: Aqara WSDCGQ11LM via zigbee2mqtt.
- Server rack temp: cheap DS18B20 on a Pi pico, reading 1-wire.
- Outdoor temp: scraped from openweathermap, not a real sensor. Should swap
  this for a proper outdoor unit eventually.

## Containers worth tracking

- pihole (DNS)
- jellyfin (media)
- homeassistant (everything else)
- nginx-proxy
- vaultwarden (do NOT expose to the internet without a real reverse proxy)

## Smart plugs

- All Sonoff S26 R2, flashed with Tasmota.
- Static IPs on the .40-.49 range so I don't have to chase DHCP leases.

## Auth

For the first version I'm just checking the credentials against the settings
file. Want to move this to proper hashed passwords + sessions eventually.
The seed user is there mostly so the migration to a real users table doesn't
break the existing dashboard.

## Reminder

Set HOMELAB_ADMIN_PASS in your shell rc before starting the app.

## Reminder

Set HOMELAB_ADMIN_PASS in your shell rc before starting the app.
