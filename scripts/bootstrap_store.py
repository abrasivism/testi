#!/usr/bin/env python3
"""Create a store-specific config from the default template."""
from __future__ import annotations

import argparse
from pathlib import Path
import yaml


def main() -> None:
    parser = argparse.ArgumentParser(description="Bootstrap a new autonomous e-commerce store config")
    parser.add_argument("store_id")
    parser.add_argument("niche")
    parser.add_argument("--template", default="config/default.yaml")
    parser.add_argument("--output-dir", default="config")
    args = parser.parse_args()

    template = Path(args.template)
    config = yaml.safe_load(template.read_text(encoding="utf-8"))
    config["system"]["store_id"] = args.store_id
    config["system"]["niche"] = args.niche
    config["listing"]["supplier_exports_dir"] = f"data/outbox/{args.store_id}/supplier_exports"
    output = Path(args.output_dir) / f"{args.store_id}.yaml"
    output.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
