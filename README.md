# Porkbun DDNS Updater

A simple Python script to automatically update DNS A records on Porkbun with your current public IP address.

- Automatically detects your current public IP address
- Updates DNS A records via Porkbun API
- Only makes API calls when IP has changed
- Creates new DNS records if they don't exist
- Logging for all operations


## Installation
1. Install
```bash
uv sync
```

2. Get creds from [Porkbun's API Access page](https://porkbun.com/account/api).

3. Configure keys and target domain

4. Set a timer

## Usage

Run the script manually:
```bash
python ddns.py
```

### Running with systemd timer

Create `/etc/systemd/system/ddns.service`:
```ini
[Unit]
Description=DDNS Updater

[Service]
Type=oneshot
WorkingDirectory=/path/to/ddns_tools
ExecStart=/path/to/ddns_tools/.venv/bin/python ddns.py
```

Create `/etc/systemd/system/ddns.timer`:
```ini
[Unit]
Description=Run DDNS Updater every 5 minutes

[Timer]
OnBootSec=1min
OnUnitActiveSec=5min

[Install]
WantedBy=timers.target
```

Enable and start:
```bash
sudo systemctl enable ddns.timer
sudo systemctl start ddns.timer
```
