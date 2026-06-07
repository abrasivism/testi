from __future__ import annotations

import json
from pathlib import Path
import typer
from rich import print

from autonomous_ecom.config import load_config
from autonomous_ecom.memory.store import SharedMemory
from autonomous_ecom.models import MetricEvent
from autonomous_ecom.scheduling.runner import run_forever, run_once

app = typer.Typer(help="Two-agent autonomous e-commerce command center")


@app.command()
def once(config: str = "config/default.yaml") -> None:
    """Run Agent 1 and Agent 2 once."""
    print(run_once(config))


@app.command()
def daemon(config: str = "config/default.yaml", interval_seconds: int = 86400) -> None:
    """Run continuously with a fixed interval."""
    run_forever(config, interval_seconds)


@app.command()
def simulate_metrics(config: str = "config/default.yaml") -> None:
    """Append sample performance events for dashboard and feedback testing."""
    cfg = load_config(config)
    memory = SharedMemory(cfg["system"].get("data_dir", "data"))
    for product in memory.read_curated_products():
        memory.append_metric(MetricEvent(event_type="conversion_rate", product_id=product.id, platform="etsy", value=0.018, properties={"variant": "A"}))
        memory.append_metric(MetricEvent(event_type="refund_rate", product_id=product.id, platform="etsy", value=0.01))
    print("sample metrics appended")


@app.command()
def cron(config: str = "config/default.yaml") -> None:
    """Print a cron line for nightly operation."""
    cfg = load_config(config)
    schedule = cfg["system"].get("schedule_cron", "17 2 * * *")
    repo = Path.cwd()
    print(f"{schedule} cd {repo} && auto-ecom once --config {config} >> data/logs/cron.log 2>&1")


@app.command()
def dashboard_data(config: str = "config/default.yaml") -> None:
    """Print metrics JSONL as a JSON array for external dashboards."""
    cfg = load_config(config)
    metrics_path = Path(cfg["monitoring"].get("metrics_file", "data/metrics/events.jsonl"))
    events = [json.loads(line) for line in metrics_path.read_text(encoding="utf-8").splitlines()] if metrics_path.exists() else []
    print(json.dumps(events, indent=2))
