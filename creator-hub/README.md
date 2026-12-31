# Production `n8n` Multi-Branch Workflows (`creator-hub/`)

Three production-grade, 2026-standard `n8n` systems (`41–48` execution nodes + `10` non-overlapping canvas Sticky Notes each) combining asynchronous Apify `/runs` polling, two-layer historical deduplication (`Google Sheets` + `$getWorkflowStaticData`), batched OpenAI LangChain Structured Output qualification, idempotent `appendOrUpdate` upserts, human-in-the-loop `Slack: sendAndWait` approvals, `Gmail` outreach/brief draft creation, Friday HTML executive rollups, and `Error Trigger` incident alerting:

1. **`01-google-maps-apify-ai-lead-enricher-sheets-slack.json`** (`48` execution nodes + `10` Sticky Notes) — Multi-trigger Google Maps B2B outbound system (`compass/crawler-google-places` + `humdinger/smb-website-contact-ai-lead-enricher`) that deduplicates against your live Google Sheets CRM *before* crawling websites, scores ICP fit & drafts 1:1 cold outreach via OpenAI Structured Output, upserts on `domain`, gates Hot leads in Slack (`Approve Outreach Draft` / `Dismiss`), and creates ready-to-send HTML Gmail drafts.
2. **`02-dual-source-federal-and-990-foundation-grant-radar.json`** (`48` execution nodes + `10` Sticky Notes) — Dual-source non-dilutive funding capture engine polling live US federal grants (`humdinger/us-federal-grants-contracts-ai-bid-enricher`) and `1.8M+` IRS Form 990-PF foundation grantmakers (`humdinger/us-nonprofit-990-foundation-grantmaker-finder`), unifying and deduplicating against Google Sheets + static memory, scoring mission alignment and drafting Letters of Inquiry (LOIs) with OpenAI, and creating Gmail LOI drafts upon Slack approval.
3. **`03-weekly-us-patent-prior-art-competitor-watch-sheets-slack.json`** (`41` execution nodes + `10` Sticky Notes) — Automated USPTO prior-art & freedom-to-operate watchdog polling `500,000` top-cited US utility patents (`humdinger/us-patent-prior-art-ai-search`), combining citation-velocity/CPC pre-scoring with OpenAI claim-conflict & design-around analysis, upserting to Google Sheets, and escalating Slack-approved hits into Gmail patent-counsel review drafts.

## Required Credentials in `n8n`

- **HTTP Header Auth** (`Apify API Header Auth`): `Authorization: Bearer YOUR_APIFY_API_TOKEN`
- **Google Sheets OAuth2**
- **OpenAI API** (default `gpt-4o-mini`; swappable for any LangChain chat model node)
- **Slack API** (with Interactive Components enabled for `sendAndWait` approval buttons)
- **Gmail OAuth2**
