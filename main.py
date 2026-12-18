"""A beginner 20g DIY spray inspired by Libre public notes: lavender, mandarin, blackcurrant, petitgrain, orange blossom, jasmine, musk, vanilla, cedar and ambergris-style amber, all in grams.

Entry for the make.fun bounty "Kitchen Perfumery: An Inspired-by Libre Recipe" (778 characters, gate 1-800).
Writes the entry text to entry.txt in $MAKEFUN_OUTPUT_DIR, else /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Libre-inspired kitchen perfume, 20g spray (original, not the proprietary formula)\n"
    "16.95g perfumer's alcohol (or 190-proof vodka)\n"
    "Top: 0.40g lavender essential oil, 0.30g mandarin essential oil, 0.20g blackcurrant fragrance oil, 0.20g petitgrain essential oil\n"
    "Heart: 0.30g lavender essential oil, 0.50g orange blossom fragrance oil, 0.30g jasmine fragrance oil\n"
    "Base: 0.40g white musk fragrance oil, 0.25g vanilla fragrance oil, 0.10g cedarwood essential oil, 0.10g amber fragrance oil (ambergris-style)\n"
    "Method: add oils to alcohol in a clean glass jar, swirl 1 minute, seal; macerate 7-14 days in a dark cupboard, shaking daily. Funnel into a spray bottle, rest 48 hours.\n"
    "Safety: patch-test inside your elbow, wait 24 hours; do not use if irritated. Use skin-safe fragrance oils."
)


def main() -> None:
    # Gate is 1-800 characters; the recipe above is 778 and totals 20.00g.
    assert 1 <= len(ENTRY) <= 800, "entry length outside gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
