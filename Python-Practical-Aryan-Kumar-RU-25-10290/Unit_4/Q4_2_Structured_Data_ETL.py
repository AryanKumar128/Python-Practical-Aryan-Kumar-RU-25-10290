# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 4
# Question Number: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import html
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict
from statistics import mean

BASE = Path(__file__).resolve().parent
CSV_FILE = BASE / "student_records.csv"

def create_csv():
    rows = [
        ["ID", "Name", "Branch", "Score", "Status"],
        ["101", "Aarav", "CSE", "88", "Active"],
        ["102", "Meera", "ECE", "76", "Active"],
        ["103", "Rohan", "CSE", "92", "Active"],
        ["104", "Isha", "IT", "67", "Active"],
        ["105", "Kabir", "ECE", "81", "Active"],
        ["106", "Diya", "CSE", "59", "Inactive"],
        ["107", "Arjun", "IT", "95", "Active"],
        ["108", "Sara", "ECE", "72", "Active"],
        ["109", "Dev", "CSE", "84", "Active"],
        ["110", "Anaya", "IT", "90", "Active"],
        ["111", "Vihaan", "ECE", "63", "Active"],
        ["112", "Tara", "CSE", "79", "Active"],
    ]
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(rows)

def run_etl(threshold=70):
    with open(CSV_FILE, newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))
    for row in records:
        row["Score"] = float(row["Score"])
    grouped = defaultdict(list)
    for row in records:
        grouped[row["Branch"]].append(row["Score"])

    print("--- SUMMARY BY BRANCH ---")
    for branch, scores in sorted(grouped.items()):
        print(f"{branch}: count={len(scores)}, mean={mean(scores):.2f}, "
              f"min={min(scores):.2f}, max={max(scores):.2f}")

    cleaned = [row for row in records if row["Score"] >= threshold and row["Status"] == "Active"]
    with open(BASE / "cleaned_students.json", "w", encoding="utf-8") as file:
        json.dump(cleaned, file, indent=4)

    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(BASE / "cleaned_students.xml", encoding="utf-8", xml_declaration=True)

    headers = ["ID", "Name", "Branch", "Score", "Status"]
    table_rows = "\n".join(
        "<tr>" + "".join(f"<td>{html.escape(str(row[h]))}</td>" for h in headers) + "</tr>"
        for row in cleaned
    )
    page = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Student ETL Report</title>
<style>body{font-family:Arial;margin:30px;background:#f4f7fb;color:#243247}
h1{color:#183b63}table{border-collapse:collapse;width:100%;background:white}
th,td{padding:10px;border:1px solid #ccd5df;text-align:left}
th{background:#24496d;color:white}tr:nth-child(even){background:#eef3f8}</style>
</head><body><h1>Cleaned Student Records</h1>
<p>Threshold: """ + str(threshold) + """ | Records: """ + str(len(cleaned)) + """</p>
<table><tr>""" + "".join(f"<th>{h}</th>" for h in headers) + "</tr>" + table_rows + "</table></body></html>"
    (BASE / "student_report.html").write_text(page, encoding="utf-8")
    print(f"\nExported {len(cleaned)} qualifying records to JSON, XML and HTML.")

if __name__ == "__main__":
    create_csv()
    run_etl()
