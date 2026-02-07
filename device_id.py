from pathlib import Path

def get_device_id() -> str:
    p = Path("/etc/device.conf")
    if not p.exists():
        return ""
    for line in p.read_text().splitlines():
        line = line.strip()
        if line.startswith("DEVICE_ID="):
            return line.split("=", 1)[1].strip()
    return ""

# Reads device ID from /etc/device.conf, returns empty string if not found or file missing.