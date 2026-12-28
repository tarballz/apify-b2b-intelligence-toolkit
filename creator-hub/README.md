# `n8n.io/workflows` Creator Hub Submission Pack (`creators.n8n.io`)

Three full-canvas, human-review-compliant `n8n` templates engineered to pass `creators.n8n.io`'s AI + human review rubric and unlock **Verified Creator** status (3 approved templates):

1. **`01-google-maps-apify-ai-lead-enricher-sheets-slack.json`** *(Submitted first)* — Scrapes local B2B territories from Google Maps (`compass/crawler-google-places`), filters unique company domains, enriches emails/leadership/socials/ICP fit via `humdinger/smb-website-contact-ai-lead-enricher`, and routes verified-email leads to Google Sheets + Slack.
2. **`02-dual-source-federal-and-990-foundation-grant-radar.json`** *(Submit once #1 is approved)* — Combines live US federal grants (`humdinger/us-federal-grants-contracts-ai-bid-enricher`) with 1.8M+ IRS 990-PF grantmaking foundations (`humdinger/us-nonprofit-990-foundation-grantmaker-finder`) into one unified Google Sheets + Slack funding radar.
3. **`03-weekly-us-patent-prior-art-competitor-watch-sheets-slack.json`** *(Submit once #2 is approved → unlocks Verified Creator & Paid Templates)* — Screens 500,000 top-cited US utility patents (`humdinger/us-patent-prior-art-ai-search`) against your R&D invention description, archives to Google Sheets, and alerts Slack on high-citation/overlap filings.

All three include:
- Top-left default **Yellow** overview Sticky Note (`100–300` words with `### How it works`, `### Setup`, and `### Customization`).
- Three non-overlapping color-coded section Sticky Notes.
- Native `httpHeaderAuth` (`Apify API Header Auth`), `googleSheetsOAuth2Api`, and `slackApi` credential placeholders with zero hardcoded secrets.
