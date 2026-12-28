# Ready-to-Import `n8n` Workflows (`dataforge 0.3.0`)

Nine zero-dependency `n8n` workflow templates connecting Apify Store Pay-Per-Event Actors (`humdinger/*`) to CRMs, Slack/Email digests, and GTM pipelines using only built-in `n8n` core nodes (`Schedule/Manual Trigger` → `HTTP Request` → `Code`).

## Setup
1. Export or configure `APIFY_API_TOKEN` in your `n8n` environment variables (`{{$env.APIFY_API_TOKEN}}`).
2. In `n8n`, open **Workflows → Import from File** and select any template below:

| # | Template File | Target Apify Actor | Automation Use Case |
|---:|---|---|---|
| 1 | `01-google-maps-url-b2b-lead-enricher.json` | `humdinger/smb-website-contact-ai-lead-enricher` | Enrich exported Google Maps / directory company URLs with verified emails, phones, socials, and AI ICP fit. |
| 2 | `02-weekly-us-federal-grants-digest.json` | `humdinger/us-federal-grants-contracts-ai-bid-enricher` | Weekly Grants.gov & Federal Register opportunity monitor with AI eligibility & NAICS tags. |
| 3 | `03-podcast-rss-transcript-chapters-hooks.json` | `humdinger/podcast-audio-transcript-chapters-hooks-ai` | Transcribe podcast RSS feeds into verbatim transcripts, chapters, viral hooks, and action items. |
| 4 | `04-us-patent-prior-art-overlap-monitor.json` | `humdinger/us-patent-prior-art-ai-search` | Automated US patent prior-art and competitor CPC landscape watch across 500,000 utility patents. |
| 5 | `05-nonprofit-990-foundation-grantmaker-pipeline.json` | `humdinger/us-nonprofit-990-foundation-grantmaker-finder` | Build state/cause-filtered IRS 990-PF grantmaker prospect sheets with ProPublica 990 PDF links. |
| 6 | `06-sec-form-d-startup-funding-b2b-trigger-leads.json` | `humdinger/us-startup-funding-sec-form-d-leads-ai` | Weekly feed of newly funded `$2M+` operating startups from SEC Form D with executives & AI sales hooks. |
| 7 | `07-us-h1b-visa-sponsor-salaries-and-hr-contacts.json` | `humdinger/us-h1b-visa-sponsors-hr-contacts-salaries-ai` | Technical recruiting pipeline pulling verified `$180K+` H-1B sponsor salaries and direct HR POC emails. |
| 8 | `08-us-healthcare-npi-clinic-decision-maker-leads.json` | `humdinger/us-healthcare-npi-clinic-doctor-leads-ai` | Weekly newly opened dental/medical clinic trigger leads with Authorized Official names, titles & phones. |
| 9 | `09-fda-510k-medical-device-and-recall-monitor.json` | `humdinger/fda-510k-medical-devices-recalls-ai` | Daily FDA 510(k) device clearance and Class I-III recall compliance alert digest. |
