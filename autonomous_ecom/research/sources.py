from __future__ import annotations

from abc import ABC, abstractmethod
import hashlib
import logging
from typing import Any

from autonomous_ecom.models import ProfitEstimate, ProductCandidate, SourceSignal

LOGGER = logging.getLogger(__name__)


class ResearchSource(ABC):
    @abstractmethod
    def collect(self, config: dict[str, Any]) -> list[ProductCandidate]:
        raise NotImplementedError


def stable_id(name: str) -> str:
    return hashlib.sha1(name.lower().encode("utf-8")).hexdigest()[:10]


class SimulationTikTokSource(ResearchSource):
    """Deterministic trend feed used for tests and dry runs."""

    def collect(self, config: dict[str, Any]) -> list[ProductCandidate]:
        niche = config["system"]["niche"]
        return [
            ProductCandidate(
                id=stable_id("Magnetic Cable Butler"),
                name="Magnetic Cable Butler",
                niche=niche,
                source_links=["https://www.tiktok.com/tag/desksetup", "https://www.tiktok.com/tag/tiktokmademebuyit"],
                signals=[SourceSignal(platform="tiktok", title="Desk setup creators hiding cable clutter", score=0.86, evidence=["Repeated before/after clips", "Comment demand: where did you get that?"])],
                estimated_profit=ProfitEstimate(sale_price=19.99, production_cost=4.10, shipping_cost=3.25),
                why_it_fits="Highly visual before/after transformation; easy UGC demonstration in under 10 seconds.",
                suggested_positioning="The 60-second desk reset for people tired of cable chaos.",
                visual_ugc_potential=0.92,
                demand_score=0.83,
            ),
            ProductCandidate(
                id=stable_id("Focus Pebble Timer"),
                name="Focus Pebble Timer",
                niche=niche,
                source_links=["https://www.tiktok.com/tag/productivity"],
                signals=[SourceSignal(platform="tiktok", title="Pomodoro desk aesthetic videos", score=0.74, evidence=["Strong listicle fit", "Fits study/work-from-home niche"])],
                estimated_profit=ProfitEstimate(sale_price=24.99, production_cost=9.80, shipping_cost=4.10),
                why_it_fits="Compact product with obvious problem-solution angle for procrastination and time-blocking.",
                suggested_positioning="A tactile timer that makes starting focused work feel frictionless.",
                visual_ugc_potential=0.81,
                demand_score=0.76,
            ),
        ]


class SimulationEtsySource(ResearchSource):
    def collect(self, config: dict[str, Any]) -> list[ProductCandidate]:
        niche = config["system"]["niche"]
        return [
            ProductCandidate(
                id=stable_id("Personalized Desk Name Plate Planter"),
                name="Personalized Desk Name Plate Planter",
                niche=niche,
                source_links=["https://www.etsy.com/search?q=desk%20name%20plate%20planter"],
                signals=[SourceSignal(platform="etsy", title="Personalized desk gifts with review density", score=0.89, evidence=["Personalization premium", "Giftable price point", "Review themes mention office warming gifts"])],
                estimated_profit=ProfitEstimate(sale_price=34.00, production_cost=11.20, shipping_cost=5.50),
                why_it_fits="Combines personalization, gifting, and visible desk upgrade; strong Etsy-native intent.",
                suggested_positioning="A personalized desk gift that feels warmer than a generic name plate.",
                visual_ugc_potential=0.87,
                demand_score=0.88,
            ),
            ProductCandidate(
                id=stable_id("Printable Meeting Bingo Cards"),
                name="Printable Meeting Bingo Cards",
                niche=niche,
                source_links=["https://www.etsy.com/search?q=meeting%20bingo%20printable"],
                signals=[SourceSignal(platform="etsy", title="Low-cost printable office humor", score=0.66, evidence=["Digital fulfillment", "Low refund/shipping risk"])],
                estimated_profit=ProfitEstimate(sale_price=6.99, production_cost=0.10, shipping_cost=0),
                why_it_fits="Near-zero fulfillment cost and listicle-friendly office humor content.",
                suggested_positioning="The instant download that makes recurring meetings less painful.",
                visual_ugc_potential=0.63,
                demand_score=0.69,
            ),
        ]


class SourceFactory:
    @staticmethod
    def build(config: dict[str, Any]) -> list[ResearchSource]:
        # Production adapters should use official APIs/approved exports. Simulation remains default for free testing.
        sources: list[ResearchSource] = []
        if config.get("sources", {}).get("tiktok", {}).get("enabled", False):
            sources.append(SimulationTikTokSource())
        if config.get("sources", {}).get("etsy", {}).get("enabled", False):
            sources.append(SimulationEtsySource())
        LOGGER.info("Initialized %s research sources", len(sources))
        return sources
