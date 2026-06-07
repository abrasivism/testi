# Autonomous two-agent e-commerce architecture

## Agent 1: Product Research & Curation Agent

`ProductResearchAgent` runs on a nightly schedule. It collects trend and marketplace signals, estimates economics, rejects low-margin products, and writes `data/inbox/curated_products.json` for Agent 2.

Scoring weights:

- Demand score: 34%
- Visual UGC potential: 28%
- Margin score: 24%
- Source signal strength: 14%

The default sources are deterministic simulations so the pipeline is free, testable, and safe. Production adapters should use official APIs, approved exports, or compliant browser automation.

## Agent 2: Content Creation, Listing & Operations Agent

`ContentListingOperationsAgent` reads the curated handoff, generates:

- Product image prompts
- UGC video scripts
- Shot lists
- Voiceover manifests
- Direct-response listing copy
- Dry-run Etsy listing exports
- Supplier coordination CSV rows

Quality gates prevent listing publication when generated assets score below the configured threshold.

## Shared persistent memory

The agents communicate through file-backed memory:

- `data/inbox/curated_products.json` — Agent 1 to Agent 2 handoff
- `data/assets/<product_id>/manifest.json` — generated content assets
- `data/listings/*.json` — platform listing drafts
- `data/metrics/events.jsonl` — sales, conversion, refund, and quality events
- `data/logs/agent.log` — operational logs

## Profitability upgrades

The system is designed to improve over time by adding:

1. A/B prompt variants for hero images and listing hooks.
2. Pricing experiments per niche/platform.
3. Source adapters for more trend signals.
4. Supplier cost refresh jobs.
5. Product-level conversion and refund feedback into Agent 1 scoring.
6. Store templates for adding new niches with one config file.
