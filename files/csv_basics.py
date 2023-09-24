import csv
from pathlib import Path

rows = [
    {"name": "ada", "age": 36},
    {"name": "alan", "age": 41},
]
p = Path("people.csv")
with p.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["name", "age"])
    w.writeheader()
    w.writerows(rows)

with p.open() as f:
    for row in csv.DictReader(f):
        print(row)

p.unlink()
