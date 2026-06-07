from __future__ import annotations

import csv
from pathlib import Path
from autonomous_ecom.models import ListingDraft, MetricEvent


class FulfillmentCoordinator:
    def __init__(self, export_dir: str | Path = "data/outbox/supplier_exports"):
        self.export_dir = Path(export_dir)
        self.export_dir.mkdir(parents=True, exist_ok=True)

    def export_supplier_row(self, listing: ListingDraft) -> Path:
        path = self.export_dir / "supplier_queue.csv"
        exists = path.exists()
        with path.open("a", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["sku", "product_id", "platform", "title", "price", "status"])
            if not exists:
                writer.writeheader()
            writer.writerow({"sku": listing.sku, "product_id": listing.product_id, "platform": listing.platform, "title": listing.title, "price": listing.price, "status": "ready_for_supplier_mapping"})
        return path

    def simulate_order_metrics(self, listing: ListingDraft) -> list[MetricEvent]:
        return [
            MetricEvent(event_type="listing_view", product_id=listing.product_id, platform=listing.platform, value=100),
            MetricEvent(event_type="add_to_cart", product_id=listing.product_id, platform=listing.platform, value=8),
            MetricEvent(event_type="order_created", product_id=listing.product_id, platform=listing.platform, value=1, properties={"gross": listing.price}),
        ]
