"""Group inventory rows by brand and flag rows that need attention.
Usage: python dedupe.py cleaned_inventory.csv
"""
import csv
import sys
from collections import defaultdict

WALLED_GARDENS = {"facebook", "whatsapp", "instagram"}

path = sys.argv[1] if len(sys.argv) > 1 else "cleaned_inventory.csv"
groups = defaultdict(list)

with open(path, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        groups[row["brand"].strip().lower()].append(row)

for brand, rows in groups.items():
    total = sum(float(r["reach_m"]) for r in rows)
    print(f"\n{rows[0]['brand']}: {len(rows)} row(s)")
    if len(rows) > 1:
        print(f"  Warning: do not add reach across rows. Naive sum = {total} M (overstated)")
    if brand in WALLED_GARDENS:
        print("  Warning: walled garden, not an open programmatic deal")
    for r in rows:
        print(f"  row {r['row']}: {r['site_or_app']} | {r['platform']} | {r['reach_m']} M | {r['status']}")
