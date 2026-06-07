from __future__ import annotations

import logging

from autonomous_ecom.content.copywriter import write_listing_copy
from autonomous_ecom.content.generator import ContentGenerator
from autonomous_ecom.listing.platforms import PlatformFactory
from autonomous_ecom.memory.store import SharedMemory
from autonomous_ecom.models import ListingDraft, MetricEvent, ProductStatus
from autonomous_ecom.ops.fulfillment import FulfillmentCoordinator

LOGGER = logging.getLogger(__name__)


class ContentListingOperationsAgent:
    def __init__(self, config: dict, memory: SharedMemory):
        self.config = config
        self.memory = memory
        self.generator = ContentGenerator(config, config["system"].get("data_dir", "data"))
        self.platform = PlatformFactory.build(config)
        self.fulfillment = FulfillmentCoordinator(config["listing"].get("supplier_exports_dir", "data/outbox/supplier_exports"))

    def run(self) -> list[ListingDraft]:
        products = self.memory.read_curated_products()
        listings: list[ListingDraft] = []
        LOGGER.info("Agent 2 received %s curated products", len(products))
        for product in products:
            assets = self.generator.generate(product)
            self.memory.write_asset_manifest(product.id, assets)
            title, bullets, description, tags = write_listing_copy(product)
            quality = round((sum(asset.quality_score for asset in assets) / len(assets) * 0.55) + (min(len(description) / 700, 1) * 0.45), 2)
            listing = ListingDraft(
                product_id=product.id,
                platform=self.config["listing"].get("primary_platform", "etsy"),
                title=title,
                description=description,
                bullets=bullets,
                price=product.estimated_profit.sale_price,
                sku=f"{self.config['system']['store_id']}-{product.id}",
                tags=tags,
                assets=assets,
                quality_score=quality,
            )
            if listing.quality_score >= self.config["listing"].get("require_quality_score", 0.78):
                publish_result = self.platform.publish(listing)
                listing.status = publish_result["status"]
                self.fulfillment.export_supplier_row(listing)
                product.status = ProductStatus.listed
            else:
                listing.status = "quality_hold"
            self.memory.write_listing(listing)
            self.memory.append_metric(MetricEvent(event_type="listing_draft_created", product_id=product.id, platform=listing.platform, value=listing.quality_score, properties={"status": listing.status}))
            if self.config["system"].get("mode") == "simulation":
                for event in self.fulfillment.simulate_order_metrics(listing):
                    self.memory.append_metric(event)
            listings.append(listing)
        LOGGER.info("Agent 2 produced %s listing drafts", len(listings))
        return listings
