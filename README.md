# AI & Tech Multi-Source Job Finder Starter Kit (n8n + Python)

Free open-source starter kit for aggregating and tracking **4,900+ live public tech & AI jobs** across **6 open remote job boards** (Remotive, Arbeitnow, Jobicy, Himalayas, Remote OK, Working Nomads) and **direct Greenhouse, Ashby & Lever company ATS boards** (including built-in presets for **OpenAI, Anthropic, Stripe, Cloudflare, Databricks, Airbnb, Figma, Notion, Ramp, and Linear**).

Powered by [Multi-Source Public Jobs Aggregator API](https://rapidapi.com/delekong/api/multi-source-public-jobs-aggregator-api) (free tier on RapidAPI, or run directly on [Apify Store](https://apify.com/deliberative_fascination_q8j/multi-source-jobs-aggregator)).

---

## What's Inside

| File | Description |
| :--- | :--- |
| `n8n-daily-remote-ai-jobs-workflow.json` | Ready-to-import **n8n workflow** that runs daily, fetches deduplicated high-salary AI & tech jobs, and formats a clean digest for Telegram / Slack / Notion / Email. |
| `python-ai-job-finder-demo.py` | Zero-dependency **Python 3 script** to search and filter live jobs across all 17 sources with extracted `skills` and normalized `salaryAnnualUsd`. |

---

## Quickstart 1: n8n Workflow (2 Minutes)

1. Get a free API key from [RapidAPI Hub](https://rapidapi.com/delekong/api/multi-source-public-jobs-aggregator-api) (50 free requests/month on Basic plan).
2. In **n8n**, click **Import from File** and select `n8n-daily-remote-ai-jobs-workflow.json`.
3. Open the **Fetch Multi-Source Jobs (RapidAPI)** HTTP Request node and replace `YOUR_RAPIDAPI_KEY` with your RapidAPI key.
4. Connect the **Format Job Digest** node to your favorite destination (Slack, Telegram, Discord, Email, or Notion) and activate the workflow!

---

## Quickstart 2: Python Demo (Zero Dependencies)

```bash
export RAPIDAPI_KEY="your_rapidapi_key_here"
python3 python-ai-job-finder-demo.py
```

Example output:
```text
Found 10 deduplicated jobs:

 1. Senior Software Engineer, Applied AI @ OpenAI (San Francisco, CA | $250K - $370K)
    Skills: python, ai, llm
    Source: ashby:openai | Apply: https://jobs.ashbyhq.com/openai/...
```

---

## Supported Filters & Features

- `companyPreset`: `"none"`, `"ai_leaders"` (Anthropic, OpenAI, Databricks, Scale AI, Perplexity), or `"top_tech"` (11 top tech & AI companies)
- `greenhouseBoards`, `ashbyBoards`, `leverBoards`: pass any custom public ATS company slugs
- `minSalary`: filters on normalized annual USD salary (`salaryAnnualUsd`)
- `postedAfter`: ISO 8601 timestamp for incremental daily polling (fetch only new jobs)
- `outputMode`: `"jobs"` (listings), `"stats"` (market summary with avg USD salary & top skills), or `"sources"`

## Additional Endpoints (v1.2 Snapshot-Backed, ~1–3s Response)

- `POST /run-sync-get-dataset-items` — Search & aggregate jobs with custom filters
- `GET /run-sync-get-dataset-items?limit=20` — Fetch the latest deduplicated default feed (isolated per call)
- `GET /run-sync` — Get full-market analytics (`avgAnnualSalaryUsd`, `remoteRatio`, `topSkills`, `topCompanies`, `bySource`)
- `POST /run-sync` — Run full-market analytics on any filtered segment (e.g. `{"companyPreset": "top_tech", "query": "AI"}`)

---

## Links

- **RapidAPI Hub (Free Tier):** https://rapidapi.com/delekong/api/multi-source-public-jobs-aggregator-api
- **Apify Store Actor:** https://apify.com/deliberative_fascination_q8j/multi-source-jobs-aggregator

## License

MIT
