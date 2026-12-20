# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 4
# Question Number: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
LOG_FILE = BASE / "server.log"
REPORT_FILE = BASE / "report.txt"
AUDIT_FILE = BASE / "audit.txt"

def create_sample_log():
    sample = [
        "INFO Server started successfully",
        "INFO User login completed",
        "WARNING CPU usage is high",
        "ERROR Database connection failed",
        "INFO Retry operation started",
        "INFO User profile loaded",
        "WARNING Memory usage above threshold",
        "INFO Request processed successfully",
        "ERROR File not found",
        "INFO Server health check passed",
        "INFO User logout completed",
        "WARNING Response time is slow",
        "INFO Cache refreshed successfully",
        "ERROR Network timeout occurred",
        "INFO New session created",
        "INFO Request processed successfully",
        "WARNING Disk space is low",
        "INFO Backup process started",
        "ERROR Backup process failed",
        "INFO Server monitoring active",
        "INFO Request processed successfully",
        "WARNING CPU usage is high",
    ]
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        for message in sample:
            file.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} {message}\n")

def analyze_log():
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()
    text = "".join(lines)
    severity = Counter()
    words = Counter()
    for line in lines:
        match = re.search(r'\b(INFO|WARNING|ERROR)\b', line)
        if match: severity[match.group()] += 1
        words.update(re.findall(r"[A-Za-z']+", line.lower()))

    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 32,
        f"Total lines: {len(lines)}",
        f"Total words: {len(re.findall(r'\\b\\w+\\b', text))}",
        f"Total characters: {len(text)}",
        "",
        "Severity counts:",
        *(f"{level}: {severity[level]}" for level in ("INFO", "WARNING", "ERROR")),
        "",
        "Top 5 frequent words:",
        *(f"{word}: {count}" for word, count in words.most_common(5)),
    ]
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")
    with open(AUDIT_FILE, "a", encoding="utf-8") as file:
        file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")
    print("\n".join(report))
    print(f"\nReport saved to {REPORT_FILE.name}; audit appended to {AUDIT_FILE.name}.")

if __name__ == "__main__":
    create_sample_log()
    analyze_log()
