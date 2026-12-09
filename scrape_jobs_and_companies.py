#!/usr/bin/env python3
"""Zero-login LinkedIn Jobs scraper + CSV export in Python."""
import csv
import os
import sys
import requests

JOBS_URL = "https://api.apify.com/v2/acts/clearstream~linkedin-jobs-realtime-api/run-sync-get-dataset-items"

def fetch_jobs(keywords="AI Engineer", location="United States", max_results=25, include_description=True):
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN (free $5/mo at https://console.apify.com/settings/integrations)")
    resp = requests.post(
        JOBS_URL,
        params={"token": token},
        json={
            "keywords": keywords,
            "location": location,
            "maxResults": max_results,
            "includeJobDescription": include_description,
        },
        timeout=180,
    )
    resp.raise_for_status()
    return resp.json()

if __name__ == "__main__":
    kw = sys.argv[1] if len(sys.argv) > 1 else "AI Engineer"
    loc = sys.argv[2] if len(sys.argv) > 2 else "United States"
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 20
    jobs = fetch_jobs(kw, loc, limit)
    fields = ["jobId", "title", "company", "location", "workMode", "salaryMinUsd", "salaryMaxUsd", "applicantCount", "applyUrl", "jobUrl"]
    with open("linkedin_jobs_enriched.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(jobs)
    print(f"Exported {len(jobs)} jobs to linkedin_jobs_enriched.csv")
