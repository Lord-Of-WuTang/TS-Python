# TS-Python
Server Report (server-report)
A lightweight Python CLI utility that reads server inventory data from servers.json, prints a fleet health summary to the terminal, and exports high-CPU instances (>= 80%) to report.csv.

Features
Fleet Status Summary: Counts total, running, and stopped servers.
Compliance Check: Identifies servers missing an owner tag.
High-CPU Alerting: Flags servers with CPU usage at or above 80% and exports them to report.csv.
Prerequisites
Python 3.x (uses only standard library modules: csv, json, sys)
Usage (Windows)
Navigate to the project directory:

cd server-report
Ensure servers.json is in the same directory, then run the script:

python inventory.py
Example Output
Servers: 7
Running: 5
Stopped: 2
Missing owner tag: web-03, cache-01
High CPU (80%+): web-01, cache-01
Report saved to report.csv
