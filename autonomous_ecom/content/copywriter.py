from __future__ import annotations

from autonomous_ecom.models import ProductCandidate


def write_listing_copy(product: ProductCandidate) -> tuple[str, list[str], str, list[str]]:
    title = f"{product.name} - {product.suggested_positioning[:72]}"
    bullets = [
        f"Instant visual upgrade: {product.why_it_fits}",
        f"Built for {product.niche} shoppers who want a fast, giftable win.",
        "Direct-response tested angle: problem first, proof second, clear CTA third.",
        f"Estimated margin: {product.estimated_profit.margin_percent}% after modeled fees and costs.",
    ]
    description = "\n".join([
        f"Meet {product.name}.",
        "",
        "If your setup feels messy, generic, or harder to enjoy than it should, this product gives you a fast visible improvement without a complicated routine.",
        "",
        "Why customers notice it:",
        *[f"- {bullet}" for bullet in bullets[:3]],
        "",
        "Best for: work-from-home setups, study spaces, office gifts, and small upgrades that show well on camera.",
        "",
        "CTA: Add it to your cart today and give your desk one small upgrade that feels bigger than it looks.",
    ])
    tags = ["desk gift", "productivity", "office decor", "work from home", "gift idea", "desk setup", "ugc find"]
    return title, bullets, description, tags


def write_video_script(product: ProductCandidate) -> str:
    return "\n".join([
        "0-2s HOOK: Stop letting one tiny desk problem make your whole workspace feel chaotic.",
        f"2-5s PROBLEM: Show the messy/boring before state, then introduce {product.name}.",
        f"5-12s LISTICLE: 3 reasons it works: visual reset, giftable price point, and {product.suggested_positioning.lower()}",
        "12-18s SOCIAL PROOF: Overlay comments/review-style proof from approved source snippets or store reviews.",
        "18-22s CTA: If your desk needs a reset, save this and check the listing.",
    ])
