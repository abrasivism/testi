from __future__ import annotations

from abc import ABC, abstractmethod
import logging
from pathlib import Path

from autonomous_ecom.models import ListingDraft

LOGGER = logging.getLogger(__name__)


class ListingPlatform(ABC):
    @abstractmethod
    def publish(self, listing: ListingDraft) -> dict:
        raise NotImplementedError


class DryRunEtsyPlatform(ListingPlatform):
    def __init__(self, outbox_dir: str | Path = "data/outbox/listings"):
        self.outbox_dir = Path(outbox_dir)
        self.outbox_dir.mkdir(parents=True, exist_ok=True)

    def publish(self, listing: ListingDraft) -> dict:
        path = self.outbox_dir / f"{listing.sku}.json"
        path.write_text(listing.model_dump_json(indent=2), encoding="utf-8")
        LOGGER.info("Dry-run Etsy listing exported to %s", path)
        return {"status": "dry_run_exported", "path": str(path), "external_id": None}


class PlatformFactory:
    @staticmethod
    def build(config: dict) -> ListingPlatform:
        # Real Etsy publishing requires OAuth and explicit auto_publish=true in local.yaml.
        return DryRunEtsyPlatform()
