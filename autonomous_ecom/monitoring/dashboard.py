from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path


def load_events(path: str | Path = "data/metrics/events.jsonl") -> list[dict]:
    metrics_path = Path(path)
    if not metrics_path.exists():
        return []
    return [json.loads(line) for line in metrics_path.read_text(encoding="utf-8").splitlines() if line.strip()]


def summarize(events: list[dict]) -> dict:
    by_type = defaultdict(float)
    by_product = defaultdict(lambda: defaultdict(float))
    for event in events:
        event_type = event["event_type"]
        value = event.get("value") or 1
        by_type[event_type] += value
        if event.get("product_id"):
            by_product[event["product_id"]][event_type] += value
    views = by_type.get("listing_view", 0)
    orders = by_type.get("order_created", 0)
    return {
        "event_totals": dict(by_type),
        "product_totals": {key: dict(value) for key, value in by_product.items()},
        "conversion_rate": round(orders / views, 4) if views else 0,
    }
