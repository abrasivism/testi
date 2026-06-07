from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable, TypeVar
from pydantic import BaseModel

from autonomous_ecom.models import ContentAsset, ListingDraft, MetricEvent, ProductCandidate

T = TypeVar("T", bound=BaseModel)


class JsonlStore:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def append(self, model: BaseModel) -> None:
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(model.model_dump_json() + "\n")

    def read_all(self, model_cls: type[T]) -> list[T]:
        if not self.path.exists():
            return []
        records: list[T] = []
        with self.path.open("r", encoding="utf-8") as handle:
            for line in handle:
                if line.strip():
                    records.append(model_cls.model_validate_json(line))
        return records


class SharedMemory:
    """Persistent file-backed handoff memory shared by both agents."""

    def __init__(self, data_dir: str | Path = "data"):
        self.data_dir = Path(data_dir)
        self.inbox = self.data_dir / "inbox"
        self.outbox = self.data_dir / "outbox"
        self.research = self.data_dir / "research"
        self.listings = self.data_dir / "listings"
        self.assets = self.data_dir / "assets"
        for directory in [self.inbox, self.outbox, self.research, self.listings, self.assets, self.data_dir / "metrics", self.data_dir / "logs"]:
            directory.mkdir(parents=True, exist_ok=True)
        self.metrics = JsonlStore(self.data_dir / "metrics" / "events.jsonl")

    def write_curated_products(self, products: Iterable[ProductCandidate]) -> Path:
        path = self.inbox / "curated_products.json"
        payload = [product.model_dump(mode="json") for product in products]
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return path

    def read_curated_products(self) -> list[ProductCandidate]:
        path = self.inbox / "curated_products.json"
        if not path.exists():
            return []
        return [ProductCandidate.model_validate(item) for item in json.loads(path.read_text(encoding="utf-8"))]

    def write_listing(self, listing: ListingDraft) -> Path:
        path = self.listings / f"{listing.product_id}_{listing.platform}.json"
        path.write_text(listing.model_dump_json(indent=2), encoding="utf-8")
        return path

    def write_asset_manifest(self, product_id: str, assets: list[ContentAsset]) -> Path:
        path = self.assets / product_id / "manifest.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps([asset.model_dump(mode="json") for asset in assets], indent=2), encoding="utf-8")
        return path

    def append_metric(self, event: MetricEvent) -> None:
        self.metrics.append(event)
