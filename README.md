# Apify B2B & Public-Records Intelligence Toolkit (`MCP` + `n8n` + `Python` / `Node.js`)

Ready-to-import **n8n workflows**, **Model Context Protocol (MCP)** configurations for AI coding/research agents, and minimal **Python / Node.js SDK examples** for 9 structured B2B & US public-records intelligence tools on [Apify Store (`humdinger`)](https://apify.com/humdinger) and [RapidAPI Hub](https://rapidapi.com/PaytonSchwarz/api/dataforge-intelligence-api).

---

## Included Intelligence Catalog

| Tool | Primary Dataset / Source | Apify Store Actor | RapidAPI Hub Listing |
| --- | --- | --- | --- |
| **SMB Website Contact & AI B2B Lead Enricher** | Live homepage + `/contact`, `/about`, `/team` crawl | [`humdinger/smb-website-contact-ai-lead-enricher`](https://apify.com/humdinger/smb-website-contact-ai-lead-enricher) | [Dataforge Intelligence API](https://rapidapi.com/PaytonSchwarz/api/dataforge-intelligence-api) |
| **US Federal Grants & Contracts AI Bid Enricher** | Live Grants.gov + Federal Register notices | [`humdinger/us-federal-grants-contracts-ai-bid-enricher`](https://apify.com/humdinger/us-federal-grants-contracts-ai-bid-enricher) | [Dataforge Intelligence API](https://rapidapi.com/PaytonSchwarz/api/dataforge-intelligence-api) |
| **Podcast & Audio Transcript, Chapters & Hooks AI** | Podcast RSS `<enclosure>` + MP3/WAV/M4A/OGG (`<=30 MiB`) | [`humdinger/podcast-audio-transcript-chapters-hooks-ai`](https://apify.com/humdinger/podcast-audio-transcript-chapters-hooks-ai) | [Dataforge Intelligence API](https://rapidapi.com/PaytonSchwarz/api/dataforge-intelligence-api) |
| **US Patent & Prior-Art AI Search (`500k` Patents)** | `500,000` top-cited US utility patents (USPTO / Google Patents) | [`humdinger/us-patent-prior-art-ai-search`](https://apify.com/humdinger/us-patent-prior-art-ai-search) | [Dataforge Intelligence API](https://rapidapi.com/PaytonSchwarz/api/dataforge-intelligence-api) |
| **US Nonprofit 990 & Foundation Grantmaker Finder (`1.8M`)** | `1,800,000+` IRS EO BMF orgs & `181,000+` 990-PF grantmakers | [`humdinger/us-nonprofit-990-foundation-grantmaker-finder`](https://apify.com/humdinger/us-nonprofit-990-foundation-grantmaker-finder) | [Dataforge Intelligence API](https://rapidapi.com/PaytonSchwarz/api/dataforge-intelligence-api) |
| **SEC Form D Startup Funding & B2B Leads AI** | `104,000+` 2025–2026 SEC Regulation D startup raises | [`humdinger/us-startup-funding-sec-form-d-leads-ai`](https://apify.com/humdinger/us-startup-funding-sec-form-d-leads-ai) | [SEC Form D Startup Funding API](https://rapidapi.com/PaytonSchwarz/api/sec-form-d-startup-funding-b2b-leads-ai) |
| **US H-1B Visa Sponsors, HR Contacts & Salaries AI** | `400,000` FY2026 US DOL H-1B LCA salaries & HR POCs | [`humdinger/us-h1b-visa-sponsors-hr-contacts-salaries-ai`](https://apify.com/humdinger/us-h1b-visa-sponsors-hr-contacts-salaries-ai) | [US H-1B Visa Sponsors & Salaries API](https://rapidapi.com/PaytonSchwarz/api/us-h-1b-visa-sponsors-hr-contacts-salaries-ai) |
| **US Healthcare NPI Clinic & Doctor Leads AI** | `600,000` active CMS NPPES Type-2 clinics & Authorized Officials | [`humdinger/us-healthcare-npi-clinic-doctor-leads-ai`](https://apify.com/humdinger/us-healthcare-npi-clinic-doctor-leads-ai) | [US Healthcare NPI Clinic Leads API](https://rapidapi.com/PaytonSchwarz/api/us-healthcare-npi-clinic-doctor-leads-ai) |
| **FDA 510(k) Medical Devices & Recalls AI** | `265,000+` openFDA `510(k)` clearances & Class I–III recalls | [`humdinger/fda-510k-medical-devices-recalls-ai`](https://apify.com/humdinger/fda-510k-medical-devices-recalls-ai) | [FDA 510(k) & Recalls API](https://rapidapi.com/PaytonSchwarz/api/fda-510-k-medical-devices-recalls-ai) |

---

## 1. Connect via Apify MCP Server (Cursor, Windsurf, VS Code & Desktop AI Clients)

Equip any MCP-compatible AI assistant with live B2B lead enrichment, US patent prior-art retrieval, IRS 990 foundation search, federal grants, and podcast transcription using `@apify/actors-mcp-server`:

```json
{
  "mcpServers": {
    "b2b-public-records": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "humdinger/smb-website-contact-ai-lead-enricher,humdinger/us-federal-grants-contracts-ai-bid-enricher,humdinger/podcast-audio-transcript-chapters-hooks-ai,humdinger/us-patent-prior-art-ai-search,humdinger/us-nonprofit-990-foundation-grantmaker-finder"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

---

## 2. Import Zero-Dependency `n8n` Workflows (`workflows/`)

All 9 workflow JSON templates in [`workflows/`](./workflows/) use only built-in core `n8n` nodes (`Manual/Schedule Trigger` → `HTTP Request` → `Code`) and read your token from `{{$env.APIFY_API_TOKEN}}`:

1. Set `APIFY_API_TOKEN` in your `n8n` environment variables.
2. In `n8n`, click **Workflows → Import from File** and choose any workflow from [`workflows/`](./workflows/):
   - `01-google-maps-url-b2b-lead-enricher.json`
   - `02-weekly-us-federal-grants-digest.json`
   - `03-podcast-rss-transcript-chapters-hooks.json`
   - `04-us-patent-prior-art-overlap-monitor.json`
   - `05-nonprofit-990-foundation-grantmaker-pipeline.json`
   - `06-sec-form-d-startup-funding-b2b-trigger-leads.json`
   - `07-us-h1b-visa-sponsor-salaries-and-hr-contacts.json`
   - `08-us-healthcare-npi-clinic-decision-maker-leads.json`
   - `09-fda-510k-medical-device-and-recall-monitor.json`

### Full-Canvas Annotated `Apify + Google Sheets + Slack` Pipelines (`creator-hub/`)

Looking for complete multi-step GTM & research pipelines with native `n8n` credentials (`HTTP Header Auth`, `Google Sheets OAuth2`, `Slack API`), conditional `IF` routing, and canvas setup Sticky Notes? Import any workflow from [`creator-hub/`](./creator-hub/):
- [`01-google-maps-apify-ai-lead-enricher-sheets-slack.json`](./creator-hub/01-google-maps-apify-ai-lead-enricher-sheets-slack.json) — Scrape local territories from Google Maps, filter unique company websites, enrich verified contacts/socials/leadership/ICP fit via `humdinger/smb-website-contact-ai-lead-enricher`, and route Tier-1 email leads to Google Sheets + Slack.
- [`02-dual-source-federal-and-990-foundation-grant-radar.json`](./creator-hub/02-dual-source-federal-and-990-foundation-grant-radar.json) — Unify live US federal grants (`humdinger/us-federal-grants-contracts-ai-bid-enricher`) + 1.8M+ IRS 990-PF foundation grantmakers (`humdinger/us-nonprofit-990-foundation-grantmaker-finder`) into one Google Sheets + Slack funding radar.
- [`03-weekly-us-patent-prior-art-competitor-watch-sheets-slack.json`](./creator-hub/03-weekly-us-patent-prior-art-competitor-watch-sheets-slack.json) — Screen `500,000` top-cited US utility patents (`humdinger/us-patent-prior-art-ai-search`) against your R&D invention description weekly, archive to Google Sheets, and alert Slack on high-overlap filings.

---

## 3. Python & Node.js SDK Quickstarts (`examples/`)

- **Python (`apify-client`):**
  ```bash
  pip install apify-client
  export APIFY_API_TOKEN="your_token_here"
  python examples/python_quickstart.py
  ```
- **Node.js (`apify-client`):**
  ```bash
  npm install apify-client
  export APIFY_API_TOKEN="your_token_here"
  node examples/node_quickstart.mjs
  ```

---

## License

MIT License — free to copy, modify, and embed in commercial or internal GTM, research, and automation pipelines.
