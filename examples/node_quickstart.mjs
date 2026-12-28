/**
 * Minimal Node.js (ESM) quickstart calling Apify Store Pay-Per-Event intelligence Actors.
 *
 * Usage:
 *   npm install apify-client
 *   export APIFY_API_TOKEN="your_apify_api_token"
 *   node examples/node_quickstart.mjs
 */

import { ApifyClient } from 'apify-client';

const apiToken = (process.env.APIFY_API_TOKEN || '').trim();
if (!apiToken) {
    throw new Error('Set APIFY_API_TOKEN in your environment before running this example.');
}

const client = new ApifyClient({ token: apiToken });

// 1. Search active US private grantmaking foundations (1.8M+ IRS EO BMF + 990-PF index).
const foundationRun = await client
    .actor('humdinger/us-nonprofit-990-foundation-grantmaker-finder')
    .call({
        query: 'stem education youth',
        onlyGrantmakers: true,
        minAssets: 1000000,
        limit: 3,
    });

const { items: foundations } = await client
    .dataset(foundationRun.defaultDatasetId)
    .listItems();

for (const org of foundations) {
    console.log(org.name, '| Assets USD:', org.asset_amount_usd, '| Focus:', org.grantmaking_focus_summary);
}
