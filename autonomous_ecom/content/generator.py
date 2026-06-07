from __future__ import annotations

import logging
from pathlib import Path
from textwrap import wrap

from autonomous_ecom.content.copywriter import write_video_script
from autonomous_ecom.models import ContentAsset, ProductCandidate

LOGGER = logging.getLogger(__name__)


def quality_score_text(text: str) -> float:
    has_hook = "HOOK" in text.upper() or "Stop" in text
    has_cta = "CTA" in text.upper() or "cart" in text.lower()
    specificity = min(len(set(text.lower().split())) / 80, 1)
    return round(0.35 * has_hook + 0.25 * has_cta + 0.40 * specificity, 2)


class ContentGenerator:
    def __init__(self, config: dict, data_dir: str = "data"):
        self.config = config
        self.assets_dir = Path(data_dir) / "assets"
        self.assets_dir.mkdir(parents=True, exist_ok=True)

    def generate(self, product: ProductCandidate) -> list[ContentAsset]:
        product_dir = self.assets_dir / product.id
        product_dir.mkdir(parents=True, exist_ok=True)
        image_prompt = self._image_prompt(product)
        image_path = product_dir / "image_prompt.md"
        image_path.write_text(image_prompt, encoding="utf-8")
        script = write_video_script(product)
        script_path = product_dir / "video_script.md"
        script_path.write_text(script, encoding="utf-8")
        shotlist_path = product_dir / "shotlist.json"
        shotlist_path.write_text(self._shotlist(product), encoding="utf-8")
        voiceover_path = product_dir / "voiceover.txt"
        voiceover_path.write_text(self._voiceover(product), encoding="utf-8")
        assets = [
            ContentAsset(product_id=product.id, kind="image_prompt", path=str(image_path), prompt_or_script=image_prompt, quality_score=quality_score_text(image_prompt)),
            ContentAsset(product_id=product.id, kind="video_script", path=str(script_path), prompt_or_script=script, quality_score=quality_score_text(script)),
            ContentAsset(product_id=product.id, kind="shotlist", path=str(shotlist_path), prompt_or_script="UGC production shot list", quality_score=0.86),
            ContentAsset(product_id=product.id, kind="voiceover_manifest", path=str(voiceover_path), prompt_or_script=voiceover_path.read_text(encoding="utf-8"), quality_score=0.84),
        ]
        LOGGER.info("Generated %s assets for product=%s", len(assets), product.id)
        return assets

    def _image_prompt(self, product: ProductCandidate) -> str:
        return "\n".join([
            f"Create a high-converting Etsy hero image for {product.name}.",
            "Style: UGC product photo, bright natural desk lighting, hands-in-frame, believable home-office context.",
            f"Positioning: {product.suggested_positioning}",
            "Direct-response overlays: short benefit headline, one proof badge, one close-up detail callout.",
            "Avoid: fake brand logos, misleading claims, cluttered text, impossible product features.",
        ])

    def _shotlist(self, product: ProductCandidate) -> str:
        return """[
  {"second": 0, "shot": "messy before state", "overlay": "Desk chaos?"},
  {"second": 3, "shot": "product enters frame", "overlay": "Tiny upgrade, visible reset"},
  {"second": 7, "shot": "three fast benefit cuts", "overlay": "3 reasons it works"},
  {"second": 15, "shot": "finished desk hero", "overlay": "Save this find"}
]""".replace("product", product.name)

    def _voiceover(self, product: ProductCandidate) -> str:
        lines = wrap(f"Stop letting your desk feel harder to use than it needs to. {product.name} gives you a fast visible reset, makes your setup feel intentional, and turns a small daily annoyance into an easy win. Check the listing before the next batch sells out.", 90)
        return "\n".join(lines)
