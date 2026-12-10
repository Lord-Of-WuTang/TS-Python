import csv
import json
import sys


def load_servers(filepath="servers.json"):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {filepath} not found.")
        sys.exit(1)


def count_statuses(servers):
    running = sum(1 for s in servers if s.get("status") == "running")
    stopped = sum(1 for s in servers if s.get("status") == "stopped")
    return running, stopped


def find_missing_owners(servers):
    return [s["name"] for s in servers if "owner" not in s.get("tags", {})]


def flag_high_cpu(servers):
    return [s for s in servers if s.get("cpu", 0) >= 80]


def save_report(high_cpu_servers, filepath="report.csv"):
    fields = ["name", "env", "status", "cpu"]
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(high_cpu_servers)


def main():
    servers = load_servers()
    running, stopped = count_statuses(servers)
    missing_owners = find_missing_owners(servers)
    high_cpu = flag_high_cpu(servers)

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {', '.join(missing_owners)}")
    print(f"High CPU (80%+): {', '.join(s['name'] for s in high_cpu)}")

    save_report(high_cpu)
    print("Report saved to report.csv")


if __name__ == "__main__":
    main()
