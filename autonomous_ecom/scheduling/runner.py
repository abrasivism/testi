from __future__ import annotations

import logging
import time

from autonomous_ecom.agents.operations_agent import ContentListingOperationsAgent
from autonomous_ecom.agents.research_agent import ProductResearchAgent
from autonomous_ecom.config import load_config
from autonomous_ecom.memory.store import SharedMemory
from autonomous_ecom.monitoring.logging import configure_logging

LOGGER = logging.getLogger(__name__)


def run_once(config_path: str = "config/default.yaml") -> dict:
    config = load_config(config_path)
    configure_logging(config["system"].get("data_dir", "data"), config.get("monitoring", {}).get("log_level", "INFO"))
    memory = SharedMemory(config["system"].get("data_dir", "data"))
    curated = ProductResearchAgent(config, memory).run()
    listings = ContentListingOperationsAgent(config, memory).run()
    return {"curated": len(curated), "listings": len(listings)}


def run_forever(config_path: str = "config/default.yaml", interval_seconds: int = 86400) -> None:
    while True:
        try:
            result = run_once(config_path)
            LOGGER.info("Completed autonomous cycle: %s", result)
        except Exception:  # noqa: BLE001 - agent loop must log and continue
            LOGGER.exception("Autonomous cycle failed; will retry after interval")
        time.sleep(interval_seconds)
