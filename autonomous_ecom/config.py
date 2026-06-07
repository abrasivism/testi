from __future__ import annotations

from pathlib import Path
from typing import Any
import yaml


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def load_config(path: str | Path = "config/default.yaml") -> dict[str, Any]:
    config_path = Path(path)
    with config_path.open("r", encoding="utf-8") as handle:
        config = yaml.safe_load(handle) or {}
    local_path = config_path.with_name("local.yaml")
    if local_path.exists():
        with local_path.open("r", encoding="utf-8") as handle:
            config = deep_merge(config, yaml.safe_load(handle) or {})
    return config
