#!/usr/bin/env python3
"""Charleston Bid Scout - SAM.gov daily extract fetcher with hard SC/Charleston filter."""
import requests
import csv
import io
import json
from datetime import datetime

SAM_CSV_URL = "https://sam.gov/api/prod/fileextractservices/v1/api/download/Contract%20Opportunities/datagov/ContractOpportunitiesFullCSV.csv?privacy=Public"
CHARLESTON_KEYWORDS = ["charleston", "north charleston", "mount pleasant", "goose creek", "summerville", "charleston county", "berkeley county", "dorchester county"]

def is_charleston_relevant(row):
    state = (row.get("PlaceofPerformanceState") or row.get("State") or "").lower()
    city = (row.get("PlaceofPerformanceCity") or row.get("City") or "").lower()
    title = (row.get("Title") or "").lower()
    combined = f"{state} {city} {title}"
    if state == "sc" or "south carolina" in combined:
        return any(kw in combined for kw in CHARLESTON_KEYWORDS) or state == "sc"
    return False

def fetch_and_filter(max_rows=5000):
    print("Streaming SAM.gov extract...")
    resp = requests.get(SAM_CSV_URL, stream=True, timeout=60)
    resp.raise_for_status()
    # Read limited portion for recent notices (newest first)
    content = resp.content[:20_000_000]  # First ~20MB
    text = content.decode("cp1252", errors="ignore")
    reader = csv.DictReader(io.StringIO(text))
    matches = []
    for i, row in enumerate(reader):
        if i > max_rows:
            break
        if is_charleston_relevant(row) and (row.get("Active") or "").lower() in ["yes", "true", "1"]:
            matches.append({
                "title": row.get("Title"),
                "naics": row.get("NaicsCode"),
                "posted": row.get("PostedDate"),
                "deadline": row.get("ResponseDeadLine"),
                "link": row.get("Link") or row.get("UILink"),
                "state": row.get("PlaceofPerformanceState"),
                "city": row.get("PlaceofPerformanceCity"),
            })
    return matches

if __name__ == "__main__":
    matches = fetch_and_filter()
    print(f"Found {len(matches)} Charleston/SC relevant active notices.")
    for m in matches[:10]:
        print(f"- {m['title']} | {m['city']}, {m['state']} | {m['link']}")
    with open("matches.json", "w") as f:
        json.dump(matches, f, indent=2)
    print("Saved to matches.json")
