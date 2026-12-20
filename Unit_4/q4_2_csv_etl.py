# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv, json
import xml.etree.ElementTree as ET
from collections import defaultdict

rows = [
    ("ID", "Name", "Branch", "Score", "Status"),
    (1, "Asha", "CSE", 88, "Pass"), (2, "Ravi", "ECE", 45, "Pass"),
    (3, "Meera", "CSE", 92, "Pass"), (4, "Karan", "ME", 33, "Fail"),
    (5, "Sana", "ECE", 76, "Pass"), (6, "Rohit", "ME", 58, "Pass"),
    (7, "Pooja", "CSE", 81, "Pass"), (8, "Amit", "ECE", 29, "Fail"),
    (9, "Neha", "ME", 67, "Pass"), (10, "Vikas", "CSE", 54, "Pass"),
]
with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

with open("students.csv", newline="") as f:
    records = [dict(r, ID=int(r["ID"]), Score=float(r["Score"])) for r in csv.DictReader(f)]

scores = [r["Score"] for r in records]
print(f"Mean={sum(scores)/len(scores):.2f}  Min={min(scores)}  Max={max(scores)}  Count={len(scores)}")
groups = defaultdict(list)
for r in records:
    groups[r["Branch"]].append(r["Score"])
for b, s in groups.items():
    print(f"  {b}: count={len(s)}, avg={sum(s)/len(s):.2f}")

THRESHOLD = 50
filtered = [r for r in records if r["Score"] >= THRESHOLD]
print(f"{len(filtered)} records with Score >= {THRESHOLD}")

with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)

root = ET.Element("students")
for r in filtered:
    s = ET.SubElement(root, "student", id=str(r["ID"]))
    for k in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(s, k.lower()).text = str(r[k])
ET.indent(root)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html = ["<html><head><style>table{border-collapse:collapse;font-family:Arial}",
        "th{background:#2c3e50;color:#fff}td,th{border:1px solid #999;padding:6px 12px}",
        "tr:nth-child(even){background:#f2f2f2}</style></head><body>",
        f"<h2>Student Report (Score &ge; {THRESHOLD})</h2><table><tr>"]
html += [f"<th>{h}</th>" for h in ("ID", "Name", "Branch", "Score", "Status")] + ["</tr>"]
for r in filtered:
    html.append("<tr>" + "".join(f"<td>{r[k]}</td>" for k in ("ID", "Name", "Branch", "Score", "Status")) + "</tr>")
html.append("</table></body></html>")
with open("students.html", "w") as f:
    f.write("\n".join(html))
print("Exported: students.json, students.xml, students.html")
