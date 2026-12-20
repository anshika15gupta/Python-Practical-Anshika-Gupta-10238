# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
from collections import Counter
from datetime import datetime
import re

lines = [
    "2026-11-01 08:00:01 INFO Server started successfully",
    "2026-11-01 08:05:12 INFO User login successful",
    "2026-11-01 08:10:45 WARNING Disk usage above 80 percent",
    "2026-11-01 08:15:30 ERROR Database connection failed",
    "2026-11-01 08:20:00 INFO Database connection restored",
    "2026-11-01 08:25:19 INFO User logout successful",
    "2026-11-01 08:30:42 WARNING Memory usage high",
    "2026-11-01 08:35:07 ERROR Timeout while reading request",
    "2026-11-01 08:40:55 INFO Backup started",
    "2026-11-01 08:45:23 INFO Backup completed successfully",
    "2026-11-01 08:50:11 WARNING Slow response from payment service",
    "2026-11-01 08:55:36 ERROR Payment service unavailable",
    "2026-11-01 09:00:02 INFO Payment service restored",
    "2026-11-01 09:05:48 INFO User login successful",
    "2026-11-01 09:10:15 WARNING Disk usage above 85 percent",
    "2026-11-01 09:15:29 INFO Cache cleared successfully",
    "2026-11-01 09:20:33 ERROR Failed to write log file",
    "2026-11-01 09:25:41 INFO Log file rotated",
    "2026-11-01 09:30:09 INFO User login successful",
    "2026-11-01 09:35:50 WARNING Memory usage high",
    "2026-11-01 09:40:27 INFO Server health check passed",
    "2026-11-01 09:45:14 INFO User logout successful",
]

with open("server.log", "w") as f:                 # write mode
    f.write("\n".join(lines) + "\n")

with open("server.log", "r") as f:                 # read mode
    content = f.read()

log_lines = content.splitlines()
total_lines = len(log_lines)
total_words = len(content.split())
total_chars = len(content)
levels = Counter()
words = []
for line in log_lines:
    parts = line.split(" ", 3)
    levels[parts[2]] += 1
    words += re.findall(r"[a-z]+", parts[3].lower())
top5 = Counter(words).most_common(5)

with open("report.txt", "w") as r:
    r.write("=========== LOG ANALYSIS REPORT ===========\n")
    r.write(f"Total lines      : {total_lines}\n")
    r.write(f"Total words      : {total_words}\n")
    r.write(f"Total characters : {total_chars}\n\nSeverity counts:\n")
    for lvl in ("INFO", "WARNING", "ERROR"):
        r.write(f"  {lvl:<8}: {levels[lvl]}\n")
    r.write("\nTop 5 frequent words:\n")
    for w, c in top5:
        r.write(f"  {w:<12}: {c}\n")

with open("audit.txt", "a") as a:                  # append mode
    a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

with open("report.txt") as r:
    print(r.read())
