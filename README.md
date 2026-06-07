# Autonomous E-Commerce Two-Agent System

A free/low-cost, testable two-agent system for operating scalable e-commerce product research, content generation, listing drafts, fulfillment coordination, and profitability monitoring.

## What it does

1. **Agent 1 – Product Research & Curation** collects TikTok-style trend signals and Etsy-style marketplace signals, estimates margin after modeled fees/costs, and writes a structured handoff.
2. **Agent 2 – Content, Listing & Operations** reads the handoff, generates UGC/direct-response creative assets, writes optimized listings, exports dry-run Etsy listing payloads, queues supplier coordination rows, and records metrics.

The default mode is a deterministic simulation so the whole system is runnable without paid APIs, scraping risk, or platform credentials.

## Quick start

```bash
pip install -e '.[test]'
auto-ecom once --config config/default.yaml
pytest
```

Generated state appears under `data/`:

- `data/inbox/curated_products.json`
- `data/assets/<product_id>/`
- `data/listings/`
- `data/outbox/listings/`
- `data/outbox/supplier_exports/`
- `data/metrics/events.jsonl`
- `data/logs/agent.log`

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Account setup](docs/ACCOUNT_SETUP.md)
- [Runbook](docs/RUNBOOK.md)

## Production note

Real publishing and trend collection must use official APIs, approved exports, or compliant automation configured by the operator. The repository starts in safe dry-run mode with clear extension points for live Etsy publishing, supplier APIs, and additional storefronts.
