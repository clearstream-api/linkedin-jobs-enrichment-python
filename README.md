# Zero-Login LinkedIn Jobs & Company Enrichment Pipeline (Python)

Scrape real-time LinkedIn job postings **with normalized USD salaries, 65+ extracted tech skills, applicant competition ratios, direct ATS apply URLs, and 3-in-1 company website emails + tech stack** — with **zero LinkedIn cookies, zero login, and zero account ban risk**.

Powered by Clearstream's pure-HTTP (`256 MB` RAM) Apify APIs:
- [`clearstream/linkedin-jobs-realtime-api`](https://apify.com/clearstream/linkedin-jobs-realtime-api) (`$1.20/1k` base · `$1.70/1k` full enriched — cheaper than `$2/1k` rivals)
- [`clearstream/linkedin-company-scraper-api`](https://apify.com/clearstream/linkedin-company-scraper-api) (`$2.90/1k` 3-in-1 LinkedIn + live website emails + tech stack + B2B lead score — cheaper than `$4/1k` LinkedIn-only rivals)

A free Apify account includes **`$5/mo` free usage (~4,000 free jobs or ~1,700 free enriched companies/month, no credit card required)**.

## Quick Start (30 seconds)

```bash
pip install requests
export APIFY_TOKEN="your_free_apify_token"
python scrape_jobs_and_companies.py "AI Engineer" "United States" 25
```

Outputs a clean CSV (`linkedin_jobs_enriched.csv`) ready for HubSpot, Clay, Apollo, Airtable, or n8n.

## Links
- LinkedIn Jobs API: https://apify.com/clearstream/linkedin-jobs-realtime-api
- LinkedIn Company + Emails API: https://apify.com/clearstream/linkedin-company-scraper-api
- All 20 Pure-HTTP Data APIs & MCP Server: https://github.com/badisimo99/clearstream-mcp
