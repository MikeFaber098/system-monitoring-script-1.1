# System Monitoring Script (Beginner — Python)

A simple, cross‑platform system health monitor you can run locally and schedule to log CPU, memory, and disk usage — with optional alerts when thresholds are exceeded. Great first portfolio project to show OS fundamentals, scripting, logging, and light automation.

## What this shows recruiters
- OS & resource monitoring basics (CPU / RAM / Disk)
- Python scripting and packaging
- Logging and alerting
- Scheduling with cron (macOS/Linux) or Task Scheduler (Windows)
- Clear documentation + README quality

---

## Quick Start

### 1) Clone and set up
```bash
git clone https://github.com/<MikeFaber098>/system-monitoring-script.git
cd system-monitoring-script
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 2) Run it
```bash
python monitor.py
```

You’ll see logs in the `logs/` folder. By default, alerts trigger if:
- CPU > 80%
- Memory > 80%
- Disk usage > 85%

(You can change these in `config.json`.)

### 3) Optional: schedule it

**Windows (Task Scheduler):**
1. Open *Task Scheduler* → *Create Task*.
2. *Triggers* → New → Daily (or every 10 minutes) → OK.
3. *Actions* → New → Program/script: `python` ; Arguments: `monitor.py` ; Start in: the repo folder.
4. *Conditions* → uncheck “Start the task only if the computer is on AC power” (optional).
5. Save.

**macOS/Linux (cron):**
```bash
crontab -e
# Every 10 minutes:
*/10 * * * * /path/to/your/repo/.venv/bin/python /path/to/your/repo/monitor.py >> /path/to/your/repo/cron.log 2>&1
```

---

## Files

- `monitor.py` — main script
- `config.json` — thresholds & options
- `requirements.txt` — Python deps
- `README.md` — this doc
- `logs/` — output directory (auto‑created)
- `.gitignore` — ignores venv, logs, etc.
- `LICENSE` — MIT

---

## How it works (high level)

1. Reads thresholds and settings from `config.json`.
2. Collects metrics using `psutil`.
3. Appends a timestamped row to `logs/system_metrics.csv`.
4. Prints a one‑line status and, if enabled, writes an alert to `logs/alerts.log` when thresholds are crossed.

---


- Why monitoring matters: catching high disk or memory usage early prevents outages.
- Logs as datasets: you can chart `logs/system_metrics.csv` later to show trends.
- Scheduling shows real‑world automation, even in a basic script.

---

## Customize

- Change thresholds or disable certain checks in `config.json`.
- Turn on `write_alerts` to log threshold events to `logs/alerts.log`.
- Add email/Slack alerts later (stretch goal).

---

## Example output

```
2025-09-03 10:00:00 | CPU: 12.5% | MEM: 47.2% | DISK: 61.8% | OK
2025-09-03 10:10:00 | CPU: 91.3% | MEM: 82.0% | DISK: 88.4% | ALERT: cpu, mem, disk
```

---

## LinkedIn post template

> First step into IT automation ✅  
> I built a small **System Monitoring Script** in Python that logs CPU, memory, and disk usage and raises alerts when thresholds are crossed.  
> What I learned: scheduling with Task Scheduler/cron, logging best practices, and why simple monitoring prevents bigger problems later.  
> Code + steps: (link to your GitHub repo)  
> #IT #Python #Automation #LearningByBuilding

---

## Next steps (portfolio growth)
- Add charts (Matplotlib) from `logs/system_metrics.csv`.
- Email/Slack notifications.
- Dockerize the script to show container basics.
- Convert into a small Flask API that returns the latest metrics.
