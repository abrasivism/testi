from autonomous_ecom.models import ProfitEstimate
from autonomous_ecom.research.scoring import filter_candidates
from autonomous_ecom.research.sources import SimulationEtsySource, SimulationTikTokSource


def test_profit_estimate_computes_margin():
    estimate = ProfitEstimate(sale_price=20, production_cost=5, shipping_cost=3)
    assert estimate.net_profit > 9
    assert estimate.margin_percent > 45


def test_filter_candidates_rejects_low_margin():
    config = {"system": {"niche": "test"}}
    products = SimulationTikTokSource().collect(config) + SimulationEtsySource().collect(config)
    curated = filter_candidates(products, min_margin_percent=35, minimum_net_profit=5, limit=10)
    assert curated
    assert all(product.estimated_profit.margin_percent >= 35 for product in curated)
    assert all(product.estimated_profit.net_profit >= 5 for product in curated)
