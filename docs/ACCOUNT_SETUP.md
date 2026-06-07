# Account setup automation and compliance guide

This system is designed to automate repeatable work after a one-time, human-owned account setup. Keep platform credentials in `config/local.yaml` or environment variables; never commit secrets.

## TikTok research setup

1. Create a TikTok Business or creator account for the store/niche.
2. Use approved data paths first:
   - TikTok Creative Center trend pages reviewed manually during setup.
   - Official/partner API access if available for your account.
   - Creator-approved exports, saved collections, or CSV trend sheets.
3. Put source settings in `config/local.yaml` and leave `browser_scrape_enabled: false` unless you have confirmed your use is permitted.
4. The default simulation source lets you test the full business loop without scraping or paid APIs.

## Etsy seller setup

1. Create an Etsy seller account and complete tax/payment verification.
2. Create an Etsy developer app for production publishing.
3. Store OAuth credentials in environment variables or `config/local.yaml`.
4. Start with `listing.dry_run: true` and `listing.auto_publish: false` until quality gates and supplier mappings pass.
5. Map each SKU to a fulfillment route: digital download, print-on-demand provider, or supplier CSV/API.

## Optional scalable platforms

- Shopify: enable when you want owned storefront control and more A/B testing.
- WooCommerce: enable for low-cost self-hosted stores.
- Gumroad/Payhip: good for digital products with minimal fulfillment overhead.

## Zero-employee operating rule

Humans only handle initial account verification, legal/tax setup, supplier contracts, and high-level oversight. The agent loop handles research, content drafts, listing exports, metrics, and supplier queues.
