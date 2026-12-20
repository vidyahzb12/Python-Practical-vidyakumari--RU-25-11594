# Name: Your Name | Roll No: Your RollNo | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import random
import re
from collections import Counter
from datetime import datetime, timedelta

random.seed(7)
levels = ["INFO", "INFO", "INFO", "WARNING", "ERROR"]
msgs = ["User login successful", "Database connection established", "Disk usage high",
        "Request timeout occurred", "File upload completed", "Payment gateway error",
        "Cache cleared successfully", "Memory usage warning", "User logout", "Service restarted"]

# --- write mode: generate the log ---
t = datetime(2026, 1, 15, 9, 0, 0)
with open("server.log", "w") as f:
    for _ in range(25):
        t += timedelta(minutes=random.randint(1, 20))
        f.write(f"{t:%Y-%m-%d %H:%M:%S} {random.choice(levels)} {random.choice(msgs)}\n")

# --- read mode: analyze ---
lines = words = chars = 0
severity = Counter()
wordfreq = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        tokens = line.split()
        words += len(tokens)
        if len(tokens) > 2:
            severity[tokens[2]] += 1
            wordfreq.update(w.lower() for w in re.findall(r"[A-Za-z]+", " ".join(tokens[3:])))

# --- write mode: report ---
with open("report.txt", "w") as r:
    r.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
    r.write(f"Total lines      : {lines}\nTotal words      : {words}\nTotal characters : {chars}\n\n")
    r.write("Severity counts:\n")
    for lvl in ("INFO", "WARNING", "ERROR"):
        r.write(f"  {lvl:<8}: {severity[lvl]}\n")
    r.write("\nTop 5 frequent words:\n")
    for w, c in wordfreq.most_common(5):
        r.write(f"  {w:<12}: {c}\n")

# --- append mode: audit trail ---
with open("audit.txt", "a") as a:
    a.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - Log analysis executed ({lines} lines)\n")

with open("report.txt") as r:
    print(r.read())
print("Files written: server.log, report.txt, audit.txt")
