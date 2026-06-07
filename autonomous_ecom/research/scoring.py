from __future__ import annotations

from autonomous_ecom.models import ProductCandidate, ProductStatus


def score_candidate(product: ProductCandidate) -> float:
    signal_score = max((signal.score for signal in product.signals), default=0) / 1.0
    margin_score = min(max(product.estimated_profit.margin_percent / 70, 0), 1)
    return round((0.34 * product.demand_score) + (0.28 * product.visual_ugc_potential) + (0.24 * margin_score) + (0.14 * signal_score), 4)


def filter_candidates(products: list[ProductCandidate], min_margin_percent: float, minimum_net_profit: float, limit: int) -> list[ProductCandidate]:
    accepted: list[ProductCandidate] = []
    for product in products:
        if product.estimated_profit.margin_percent < min_margin_percent:
            product.status = ProductStatus.rejected
            product.risk_notes.append(f"Margin {product.estimated_profit.margin_percent}% below threshold {min_margin_percent}%")
            continue
        if product.estimated_profit.net_profit < minimum_net_profit:
            product.status = ProductStatus.rejected
            product.risk_notes.append(f"Net profit ${product.estimated_profit.net_profit} below threshold ${minimum_net_profit}")
            continue
        product.status = ProductStatus.curated
        accepted.append(product)
    return sorted(accepted, key=score_candidate, reverse=True)[:limit]
