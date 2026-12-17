"""
Multi-Source AI & Tech Job Finder Demo
Queries 6 open job boards + direct ATS boards (OpenAI, Anthropic, Stripe,
Cloudflare, Databricks, Airbnb, Figma, Notion, Ramp, Linear) in one API call.

Get a free API key:
  RapidAPI: https://rapidapi.com/delekong/api/multi-source-public-jobs-aggregator-api
  Apify:    https://apify.com/deliberative_fascination_q8j/multi-source-jobs-aggregator
"""

import json
import os
import urllib.request

RAPIDAPI_KEY = os.environ.get("RAPIDAPI_KEY", "YOUR_RAPIDAPI_KEY")
API_HOST = "multi-source-public-jobs-aggregator-api.p.rapidapi.com"
ENDPOINT = f"https://{API_HOST}/run-sync-get-dataset-items"


def search_jobs(
    query: str = "engineer",
    company_preset: str = "top_tech",
    remote_only: bool = False,
    min_salary: int | None = None,
    limit: int = 15,
):
    payload = {
        "query": query,
        "companyPreset": company_preset,
        "remoteOnly": remote_only,
        "deduplicate": True,
        "sortBy": "newest",
        "limit": limit,
    }
    if min_salary is not None:
        payload["minSalary"] = min_salary

    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "x-rapidapi-key": RAPIDAPI_KEY,
            "x-rapidapi-host": API_HOST,
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    if RAPIDAPI_KEY == "YOUR_RAPIDAPI_KEY":
        print("Set RAPIDAPI_KEY env var first (free tier available on RapidAPI).")
        raise SystemExit(1)

    jobs = search_jobs(query="AI", company_preset="top_tech", limit=10)
    print(f"Found {len(jobs)} deduplicated jobs:\n")
    for idx, job in enumerate(jobs, 1):
        sal = f" | {job['salaryText']}" if job.get("salaryText") else ""
        skills = ", ".join(job.get("skills", [])[:5])
        print(f"{idx:2d}. {job['title']} @ {job['company']} ({job['location']}{sal})")
        if skills:
            print(f"    Skills: {skills}")
        print(f"    Source: {job['source']} | Apply: {job['applyUrl']}\n")
