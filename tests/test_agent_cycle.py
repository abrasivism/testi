from pathlib import Path

from autonomous_ecom.config import load_config
from autonomous_ecom.scheduling.runner import run_once
from autonomous_ecom.monitoring.dashboard import load_events, summarize


def test_full_simulation_cycle(tmp_path):
    config = load_config("config/default.yaml")
    config["system"]["data_dir"] = str(tmp_path)
    config_path = tmp_path / "config.yaml"
    import yaml
    config_path.write_text(yaml.safe_dump(config), encoding="utf-8")

    result = run_once(str(config_path))

    assert result["curated"] >= 1
    assert result["listings"] == result["curated"]
    assert (tmp_path / "inbox" / "curated_products.json").exists()
    assert list((tmp_path / "listings").glob("*.json"))
    events = load_events(tmp_path / "metrics" / "events.jsonl")
    summary = summarize(events)
    assert summary["event_totals"]["listing_draft_created"] > 0
    assert summary["conversion_rate"] > 0
