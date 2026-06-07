# Runbook

## Install

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e '.[test]'
```

Optional media/dashboard dependencies:

```bash
pip install -e '.[all]'
```

## Run one full autonomous cycle

```bash
auto-ecom once --config config/default.yaml
```

This runs Agent 1, writes the curated handoff, runs Agent 2, generates assets/listings, exports supplier rows, and appends simulation metrics.

## Schedule nightly operation

```bash
auto-ecom cron --config config/default.yaml
```

Copy the printed line into `crontab -e`. The default schedule is 02:17 UTC nightly.

## Run continuously

```bash
auto-ecom daemon --config config/default.yaml --interval-seconds 86400
```

## Add a new store or niche

1. Run `python scripts/bootstrap_store.py <store_id> "<niche>"`.
2. Edit the generated `config/<store_id>.yaml` hashtags, Etsy niches, margin thresholds, and supplier export path.
3. Run `auto-ecom once --config config/<store_id>.yaml`.

## Monitor profitability

```bash
auto-ecom dashboard-data --config config/default.yaml
```

Metrics to watch:

- Conversion rate
- Net profit per sale
- Margin percent
- Refund rate
- Time to first sale
- Listing quality score
- Source-to-sale rate

## Production hardening checklist

- Keep dry-run mode enabled until credential and quality checks pass.
- Add official Etsy OAuth publishing adapter.
- Add approved TikTok/Etsy data adapters.
- Configure supplier API/CSV ingestion.
- Add alerting for failed cycles and low margin products.
- Review legal requirements for claims, IP, privacy, sales tax, and platform terms.
