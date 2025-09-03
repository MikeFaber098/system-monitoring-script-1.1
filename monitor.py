import os
import csv
import json
import time
from datetime import datetime

try:
    import psutil
except ImportError:
    raise SystemExit("psutil is not installed. Run: pip install -r requirements.txt")

# ---------- setup paths ----------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

CSV_PATH = os.path.join(LOG_DIR, "system_metrics.csv")
ALERT_LOG = os.path.join(LOG_DIR, "alerts.log")
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")

# ---------- default config ----------
DEFAULT_CONFIG = {
    "cpu_threshold": 80.0,
    "mem_threshold": 80.0,
    "disk_threshold": 85.0,
    "write_alerts": True,
    "sample_interval_seconds": 0,
    "disk_path": "/"  # use "C:\\" on Windows if you prefer
}

def load_config():
    cfg = DEFAULT_CONFIG.copy()
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                user_cfg = json.load(f)
            cfg.update(user_cfg or {})
        except Exception as e:
            print(f"[WARN] Failed to read config.json: {e}. Using defaults.")
    return cfg

def init_csv():
    if not os.path.exists(CSV_PATH):
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "cpu_percent", "mem_percent", "disk_percent", "alert_flags"])

def log_alert(message):
    with open(ALERT_LOG, "a", encoding="utf-8") as f:
        f.write(message + "\n")

def collect_metrics(disk_path):
    cpu = psutil.cpu_percent(interval=1)  # 1-second sample for smoother value
    mem = psutil.virtual_memory().percent
    try:
        disk = psutil.disk_usage(disk_path).percent
    except Exception:
        # fallback to root partition if configured path is invalid
        disk = psutil.disk_usage("/" if os.name != "nt" else "C:\\").percent
    return cpu, mem, disk

def main():
    cfg = load_config()
    init_csv()

    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cpu, mem, disk = collect_metrics(cfg.get("disk_path", DEFAULT_CONFIG["disk_path"]))

    alerts = []
    if cpu > float(cfg["cpu_threshold"]):
        alerts.append("cpu")
    if mem > float(cfg["mem_threshold"]):
        alerts.append("mem")
    if disk > float(cfg["disk_threshold"]):
        alerts.append("disk")

    status = "ALERT: " + ", ".join(alerts) if alerts else "OK"
    line = f"{ts} | CPU: {cpu:.1f}% | MEM: {mem:.1f}% | DISK: {disk:.1f}% | {status}"
    print(line)

    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([ts, f"{cpu:.1f}", f"{mem:.1f}", f"{disk:.1f}", ";".join(alerts)])

    if alerts and cfg.get("write_alerts", True):
        log_alert(line)

    # Optional: sleep if running as a daemon with interval
    interval = int(cfg.get("sample_interval_seconds", 0))
    if interval > 0:
        time.sleep(interval)

if __name__ == "__main__":
    main()
