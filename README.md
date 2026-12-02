<p align="center">
  <img src="https://mellowdata.net/logo.png" alt="Mellow Data logo" width="72" height="72">
</p>

# Multi-ATS Tech Jobs Feed (Greenhouse, Lever & Ashby) Sample Dataset

Sample of live open tech and startup job postings aggregated directly from public Greenhouse, Lever, Ashby, and SmartRecruiters career boards with parsed USD salary bands, seniority levels, remote flags, and 50+ normalized tech skills.

This repository contains a **75-row sample** (`data/sample.csv`, `data/sample.parquet`, `data/sample.jsonl`) from the live Mellow Data database (**18,801 live roles across 166 company boards**; query `GET https://jobs.mellowdata.net/v1/health` for exact live counts).

**Direct REST API & Remote MCP (Mellow Data):** [https://mellowdata.net/ats-jobs](https://mellowdata.net/ats-jobs) (`https://jobs.mellowdata.net/v1/jobs` | `https://jobs.mellowdata.net/mcp`)

**Apify Store Actor:** [https://apify.com/mellowbot/multi-ats-tech-jobs-api](https://apify.com/mellowbot/multi-ats-tech-jobs-api) ($1.50 / 1,000 records)

## Common Use Cases

- Feed live engineering and AI/ML job postings with disclosed USD salaries into recruiting or AI agents
- Track company hiring velocity and tech stack demand across Greenhouse, Lever, and Ashby boards
- Filter remote-eligible senior and staff roles by required skills without brittle job-board scraping

## Schema (18 columns in sample)

`ats_platform`, `company_slug`, `company_name`, `title`, `department_norm`, `seniority`, `employment_type`, `location`, `country_hint`, `work_mode`, `is_remote`, `has_salary`, `salary_min_usd`, `salary_max_usd`, `salary_currency`, `skills_json`, `job_url`, `published_at`

See `schema/record.schema.json` (JSON Schema Draft-07) and `examples/models.py` for typed Python bindings.

## Sample Preview (first 5 rows)

| ats_platform | company_slug | company_name | title | department_norm | seniority |
| --- | --- | --- | --- | --- | --- |
| ashby | notion | Notion | Business Operations & Strategy | Finance & Legal | mid |
| ashby | openai | OpenAI | Regional Sales Manager, Scaled - Ads Soluti... | Sales & GTM | manager |
| ashby | openai | OpenAI | Head of Commercial Intelligence, Scaled - A... | Operations & Other | director |
| ashby | harvey | Harvey | Sales Manager - SMB | Sales & GTM | manager |
| ashby | langchain | LangChain | Senior G&A Recruiter | People & Talent | senior |

## Query the Sample Locally with DuckDB

```sql
SELECT * FROM 'data/sample.parquet' LIMIT 10;
```

## Query the Full Live Dataset via Apify Standby HTTP or MCP

Connect any OAuth MCP client (Claude Desktop or ChatGPT) to `https://mcp.apify.com?tools=mellowbot/multi-ats-tech-jobs-api` or call the immutable Actor Standby endpoint directly:

```bash
curl -X POST "https://XZRCcrE5EliU4e9Mo.apify.actor/query" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"departments": ["Engineering", "AI & ML"], "hasSalaryOnly": true, "maxResults": 25}'
```

### Streamable HTTP MCP Tool Call (`search_ats_jobs`)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "search_ats_jobs",
    "arguments": {
  "departments": [
    "Engineering",
    "AI & ML"
  ],
  "hasSalaryOnly": true,
  "maxResults": 25
}
  }
}
```

## Included Code Artifacts & Automation Templates

- `server.json` (Official MCP Registry manifest using immutable Actor ID URL)
- `schema/record.schema.json` (JSON Schema Draft-07 record contract)
- `examples/models.py` (typed Python loader for CSV samples)
- `examples/load_pandas.py` (Pandas Parquet loader)
- `examples/clay_byok.json` (Clay HTTP API enrichment config under 200 KB)
- `workflows/n8n_mcp_workflow.json` (ready to import into n8n)
- `workflows/make_http_blueprint.json` (ready to import into Make.com)

## Access the Full Dataset

- Apify Store Actor & Interactive Input UI: https://apify.com/mellowbot/multi-ats-tech-jobs-api
- Apify LLM Markdown Spec (for Clay Sculptor / agents): https://apify.com/mellowbot/multi-ats-tech-jobs-api.md
- Apify MCP Server Registry: https://mcp.apify.com?tools=mellowbot/multi-ats-tech-jobs-api
- Mellow Data Portal & Direct API Keys: https://mellowdata.net/ats-jobs
- Direct Edge REST Endpoint: `https://jobs.mellowdata.net/v1/jobs` (health: `https://jobs.mellowdata.net/v1/health`)
- Direct Remote MCP Endpoint: `https://jobs.mellowdata.net/mcp`
- Support: `hello@mellowdata.net`
