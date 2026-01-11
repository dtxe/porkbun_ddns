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
python porkbun_ddns.py
```

### Running with systemd timer

Create `/etc/systemd/system/porkbun-ddns.service`:
```ini
[Unit]
Description=Porkbun DDNS Updater

[Service]
Type=oneshot
WorkingDirectory=/path/to/porkbun_ddns
ExecStart=/usr/bin/uv run porkbun_ddns.py
```

Create `/etc/systemd/system/porkbun-ddns.timer`:
```ini
[Unit]
Description=Run Porkbun DDNS every 5 minutes

[Timer]
OnBootSec=1min
OnUnitActiveSec=5min

[Install]
WantedBy=timers.target
```

Enable and start:
```bash
sudo systemctl enable porkbun-ddns.timer
sudo systemctl start porkbun-ddns.timer
```
