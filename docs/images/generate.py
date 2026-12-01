"""Generate the brand icon (brand-icon.svg).

The card previews (card-light.png, card-dark.png) are screenshots of the
parcels card in the benkl gallery: https://github.com/benkl/benkl-design

Run:  python docs/images/generate.py
Icons: Material Design Icons (Apache-2.0), paths in mdi-icons.json.
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).parent
ICONS = json.loads((HERE / "mdi-icons.json").read_text())


def icon(name: str, x: float, y: float, size: float, color: str, opacity: float = 1) -> str:
    s = size / 24
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.4f})" fill="{color}" opacity="{opacity}">'
            f'<path d="{ICONS[name]}"/></g>')


def brand_icon() -> str:
    """Square brand icon (rendered to custom_components/parcels_17track/brand/*.png)."""
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">',
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#0b7bd6"/><stop offset=".55" stop-color="#03a9f4"/><stop offset="1" stop-color="#18c5b6"/>'
        '</linearGradient></defs>',
        '<rect width="512" height="512" rx="112" fill="url(#g)"/>',
        icon("package-variant-closed-check", 86, 86, 340, "#ffffff"),
        "</svg>",
    ])


if __name__ == "__main__":
    (HERE / "brand-icon.svg").write_text(brand_icon(), encoding="utf-8")
    print("written:", ", ".join(sorted(p.name for p in HERE.glob("*.svg"))))
