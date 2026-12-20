# Name: Your Name | Roll No: Your RollNo | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

rows = [
    (1, "Aarav", "CSE", 88, "Pass"), (2, "Diya", "ECE", 72, "Pass"),
    (3, "Kabir", "CSE", 35, "Fail"), (4, "Meera", "ME", 91, "Pass"),
    (5, "Rohan", "ECE", 64, "Pass"), (6, "Sana", "ME", 38, "Fail"),
    (7, "Vivek", "CSE", 79, "Pass"), (8, "Isha", "CIVIL", 83, "Pass"),
    (9, "Tanmay", "CIVIL", 55, "Pass"), (10, "Zoya", "ECE", 94, "Pass"),
    (11, "Nikhil", "ME", 67, "Pass"), (12, "Pooja", "CSE", 42, "Pass"),
]
with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    w.writerows(rows)

with open("students.csv", newline="") as f:
    data = [{**r, "ID": int(r["ID"]), "Score": float(r["Score"])} for r in csv.DictReader(f)]

scores = [d["Score"] for d in data]
print(f"Records: {len(data)} | Mean: {sum(scores)/len(scores):.2f} | Min: {min(scores)} | Max: {max(scores)}")
groups = defaultdict(list)
for d in data:
    groups[d["Branch"]].append(d["Score"])
summary = {b: {"count": len(s), "mean": round(sum(s) / len(s), 2)} for b, s in groups.items()}
for b, s in summary.items():
    print(f"  {b:<6} count={s['count']} mean={s['mean']}")

THRESHOLD = 60
filtered = [d for d in data if d["Score"] >= THRESHOLD]
print(f"Records with Score >= {THRESHOLD}: {len(filtered)}")

# JSON
with open("output.json", "w") as f:
    json.dump({"threshold": THRESHOLD, "summary": summary, "students": filtered}, f, indent=4)

# XML
root = ET.Element("students")
for d in filtered:
    s = ET.SubElement(root, "student", id=str(d["ID"]))
    for k in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(s, k.lower()).text = str(d[k])
ET.indent(root)
ET.ElementTree(root).write("output.xml", encoding="utf-8", xml_declaration=True)

# HTML
html = ["<html><head><title>Student Report</title><style>",
        "body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:60%}",
        "th{background:#2c3e50;color:#fff}th,td{padding:8px 12px;border:1px solid #ccc;text-align:left}",
        "tr:nth-child(even){background:#f2f2f2}</style></head><body>",
        f"<h2>Students with Score &ge; {THRESHOLD}</h2><table>",
        "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
for d in filtered:
    html.append(f"<tr><td>{d['ID']}</td><td>{d['Name']}</td><td>{d['Branch']}</td><td>{d['Score']}</td><td>{d['Status']}</td></tr>")
html.append("</table></body></html>")
with open("report.html", "w") as f:
    f.write("\n".join(html))
print("Created: students.csv, output.json, output.xml, report.html")
