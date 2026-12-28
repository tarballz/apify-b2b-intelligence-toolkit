"""Minimal Python quickstart calling Apify Store Pay-Per-Event intelligence Actors.

Requires:
    pip install apify-client
    export APIFY_API_TOKEN="your_apify_api_token"
"""

from __future__ import annotations

import os
from apify_client import ApifyClient


def run_demo() -> None:
    """Enrich one B2B SaaS domain and query top-cited US solid-state battery patents."""
    api_token = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not api_token:
        raise RuntimeError("Set APIFY_API_TOKEN in your environment before running this example.")

    client = ApifyClient(api_token)

    # 1. Enrich a company domain with verified emails, social profiles, and AI ICP fit.
    lead_run = client.actor("humdinger/smb-website-contact-ai-lead-enricher").call(
        run_input={"urls": ["https://linear.app"], "maxExtraPages": 2}
    )
    for item in client.dataset(lead_run["defaultDatasetId"]).iterate_items():
        print("Lead:", item["domain"], "| Emails:", item["emails"], "| Fit:", item["icp_fit_summary"])

    # 2. Search 500,000 top-cited US utility patents with AI prior-art overlap analysis.
    patent_run = client.actor("humdinger/us-patent-prior-art-ai-search").call(
        run_input={
            "query": "solid state battery electrolyte",
            "cpcPrefix": "H01M",
            "limit": 3,
        }
    )
    for patent in client.dataset(patent_run["defaultDatasetId"]).iterate_items():
        print(
            "Patent:",
            patent["publication_number"],
            "| Citations:",
            patent["cited_by_count"],
            "| Novelty:",
            patent["core_novelty_claim"],
        )


if __name__ == "__main__":
    run_demo()
