"""Libre at the Kitchen Table.

A beginner 20g DIY spray inspired by Libre public notes.
Top: lavender, mandarin, blackcurrant, petitgrain.
Heart: lavender, orange blossom, jasmine.
Base: musk, vanilla, cedar, ambergris-style amber.
Every ingredient is listed in grams for one small bottle.
Entry for the make.fun bounty Kitchen Perfumery (gate 1-800 chars).
Writes entry.txt to $MAKEFUN_OUTPUT_DIR, else /output.
"""

import os
from pathlib import Path

ENTRY_LINES = [
    "Libre-inspired kitchen perfume, 20g spray (original, not the proprietary formula)",
    "16.95g perfumer's alcohol (or 190-proof vodka)",
    "Top: 0.40g lavender essential oil, 0.30g mandarin essential oil, 0.20g blackcurrant fragrance oil, 0.20g petitgrain essential oil",
    "Heart: 0.30g lavender essential oil, 0.50g orange blossom fragrance oil, 0.30g jasmine fragrance oil",
    "Base: 0.40g white musk fragrance oil, 0.25g vanilla fragrance oil, 0.10g cedarwood essential oil, 0.10g amber fragrance oil (ambergris-style)",
    "Method: add oils to alcohol in a clean glass jar, swirl 1 minute, seal; macerate 7-14 days in a dark cupboard, shaking daily. Funnel into a spray bottle, rest 48 hours.",
    "Safety: patch-test inside your elbow, wait 24 hours; do not use if irritated. Use skin-safe fragrance oils.",
]

ENTRY = "\n".join(ENTRY_LINES)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, "entry length outside gate"
    # 778 characters, 20.00g total: 16.95g alcohol plus 3.05g of oils.
    assert len(ENTRY) == 778, "entry should be 778 characters"
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
