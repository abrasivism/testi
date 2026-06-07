from __future__ import annotations

import logging
from autonomous_ecom.memory.store import SharedMemory
from autonomous_ecom.models import MetricEvent
from autonomous_ecom.research.scoring import filter_candidates, score_candidate
from autonomous_ecom.research.sources import SourceFactory

LOGGER = logging.getLogger(__name__)


class ProductResearchAgent:
    def __init__(self, config: dict, memory: SharedMemory):
        self.config = config
        self.memory = memory
        self.sources = SourceFactory.build(config)

    def run(self) -> list:
        LOGGER.info("Agent 1 starting research for niche=%s", self.config["system"]["niche"])
        candidates = []
        for source in self.sources:
            collected = source.collect(self.config)
            LOGGER.info("Collected %s candidates from %s", len(collected), source.__class__.__name__)
            candidates.extend(collected)
        curated = filter_candidates(
            candidates,
            min_margin_percent=self.config["system"].get("min_margin_percent", 35),
            minimum_net_profit=self.config["profitability"].get("minimum_net_profit", 5),
            limit=self.config["system"].get("max_products_per_run", 5),
        )
        handoff = self.memory.write_curated_products(curated)
        for product in curated:
            self.memory.append_metric(MetricEvent(event_type="candidate_curated", product_id=product.id, value=score_candidate(product), properties={"margin_percent": product.estimated_profit.margin_percent}))
        LOGGER.info("Agent 1 wrote %s curated products to %s", len(curated), handoff)
        return curated
