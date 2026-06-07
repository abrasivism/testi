from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any
from pydantic import BaseModel, Field, HttpUrl, computed_field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class ProductStatus(str, Enum):
    researched = "researched"
    curated = "curated"
    content_generated = "content_generated"
    listed = "listed"
    rejected = "rejected"
    sold = "sold"


class SourceSignal(BaseModel):
    platform: str
    url: str | None = None
    title: str
    score: float = Field(ge=0)
    evidence: list[str] = Field(default_factory=list)
    observed_at: datetime = Field(default_factory=utc_now)


class ProfitEstimate(BaseModel):
    sale_price: float = Field(ge=0)
    production_cost: float = Field(ge=0)
    shipping_cost: float = Field(ge=0, default=0)
    platform_fee_percent: float = Field(ge=0, default=6.5)
    payment_fee_percent: float = Field(ge=0, default=3.0)
    payment_fixed_fee: float = Field(ge=0, default=0.25)
    listing_fee: float = Field(ge=0, default=0.20)
    expected_refund_rate_percent: float = Field(ge=0, default=3.0)

    @computed_field
    @property
    def fees(self) -> float:
        return round(
            self.sale_price * ((self.platform_fee_percent + self.payment_fee_percent) / 100)
            + self.payment_fixed_fee
            + self.listing_fee,
            2,
        )

    @computed_field
    @property
    def refund_reserve(self) -> float:
        return round(self.sale_price * (self.expected_refund_rate_percent / 100), 2)

    @computed_field
    @property
    def net_profit(self) -> float:
        return round(self.sale_price - self.production_cost - self.shipping_cost - self.fees - self.refund_reserve, 2)

    @computed_field
    @property
    def margin_percent(self) -> float:
        return round((self.net_profit / self.sale_price * 100) if self.sale_price else 0, 2)


class ProductCandidate(BaseModel):
    id: str
    name: str
    niche: str
    source_links: list[str] = Field(default_factory=list)
    signals: list[SourceSignal] = Field(default_factory=list)
    estimated_profit: ProfitEstimate
    why_it_fits: str
    suggested_positioning: str
    visual_ugc_potential: float = Field(ge=0, le=1)
    demand_score: float = Field(ge=0, le=1)
    risk_notes: list[str] = Field(default_factory=list)
    status: ProductStatus = ProductStatus.researched
    created_at: datetime = Field(default_factory=utc_now)


class ContentAsset(BaseModel):
    product_id: str
    kind: str
    path: str
    prompt_or_script: str
    quality_score: float = Field(ge=0, le=1)
    metadata: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=utc_now)


class ListingDraft(BaseModel):
    product_id: str
    platform: str
    title: str
    description: str
    bullets: list[str]
    price: float
    sku: str
    tags: list[str]
    assets: list[ContentAsset]
    quality_score: float = Field(ge=0, le=1)
    status: str = "draft"
    created_at: datetime = Field(default_factory=utc_now)


class MetricEvent(BaseModel):
    event_type: str
    product_id: str | None = None
    platform: str | None = None
    value: float | None = None
    properties: dict[str, Any] = Field(default_factory=dict)
    occurred_at: datetime = Field(default_factory=utc_now)
