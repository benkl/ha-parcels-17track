"""Generate the README images (banner, notification preview, brand icon).

The card previews (card-light.png, card-dark.png) are screenshots of the live
benkl gallery: https://github.com/benkl/benkl-design

Run:  python docs/images/generate.py
Icons: Material Design Icons (Apache-2.0), paths in mdi-icons.json.
"""

from __future__ import annotations

import json
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
ICONS = json.loads((HERE / "mdi-icons.json").read_text())
FONT = "'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"

THEMES = {
    "light": dict(page="#eef1f5", card="#ffffff", text="#1f2328", muted="#6b7280", chip="#f1f3f6",
                  input="#f1f3f6", shadow="rgba(16,24,40,.10)", primary="#03a9f4", ontext="#ffffff"),
    "dark": dict(page="#0d1117", card="#1c1f24", text="#e6e8eb", muted="#9aa3ad", chip="#262a31",
                 input="#262a31", shadow="rgba(0,0,0,.45)", primary="#03a9f4", ontext="#ffffff"),
}
BLUE, ORANGE, RED, GREEN = "#2196f3", "#ff9800", "#e5484d", "#43a047"


def icon(name: str, x: float, y: float, size: float, color: str, opacity: float = 1) -> str:
    s = size / 24
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.4f})" fill="{color}" opacity="{opacity}">'
            f'<path d="{ICONS[name]}"/></g>')


def text(x, y, s, size, color, weight=400, anchor="start") -> str:
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="{anchor}">{escape(s)}</text>')


def banner() -> str:
    W, H = 1280, 320
    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#0b7bd6"/><stop offset=".55" stop-color="#03a9f4"/><stop offset="1" stop-color="#18c5b6"/>'
        '</linearGradient></defs>',
        f'<rect width="{W}" height="{H}" rx="24" fill="url(#g)"/>',
        # decorative icons
        icon("truck-fast-outline", 930, 40, 230, "#ffffff", .14),
        icon("package-variant-closed", 1110, 170, 130, "#ffffff", .12),
        icon("storefront-outline", 1170, 28, 64, "#ffffff", .10),
        # badge
        '<circle cx="150" cy="160" r="86" fill="#ffffff" opacity=".18"/>',
        icon("package-variant-closed-check", 92, 102, 116, "#ffffff"),
        text(280, 150, "Parcels for 17TRACK", 64, "#ffffff", 700),
        text(282, 198, "Your parcels, beautifully native in Home Assistant", 26, "#ffffff", 400),
    ]
    x = 282
    for label in ("Dashboard card", "Push notifications", "Out-for-delivery detection", "Auto-archive"):
        w = 26 + len(label) * 9.4
        p.append(f'<rect x="{x}" y="226" width="{w:.0f}" height="38" rx="19" fill="#ffffff" opacity=".2"/>')
        p.append(text(x + w / 2, 251, label, 16, "#ffffff", 600, "middle"))
        x += w + 10
    p.append("</svg>")
    return "\n".join(p)


def notifications() -> str:
    W, H = 560, 250
    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        f'<rect width="{W}" height="{H}" rx="20" fill="#1b1d22"/>',
    ]
    items = [
        ("🚚 Headphones: Out for delivery", "Parcel is out for delivery · Frankfurt", "now"),
        ("🏪 Book: Ready for pickup", "Ready at Packstation 123 · Berlin", "2 h"),
    ]
    y = 24
    for title, body, when in items:
        p.append(f'<rect x="20" y="{y}" width="{W - 40}" height="92" rx="18" fill="#2b2f36"/>')
        p.append('<circle cx="52" cy="{0}" r="16" fill="#03a9f4"/>'.format(y + 30))
        p.append(icon("home-assistant", 41, y + 19, 22, "#ffffff"))
        p.append(text(78, y + 35, "Home Assistant", 13, "#aeb6c0"))
        p.append(text(W - 40, y + 35, when, 13, "#aeb6c0", 400, "end"))
        p.append(text(40, y + 62, title, 15.5, "#f1f3f5", 600))
        p.append(text(40, y + 82, body, 13.5, "#c3cad3"))
        y += 108
    p.append("</svg>")
    return "\n".join(p)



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
    (HERE / "banner.svg").write_text(banner(), encoding="utf-8")
    (HERE / "notifications.svg").write_text(notifications(), encoding="utf-8")
    (HERE / "brand-icon.svg").write_text(brand_icon(), encoding="utf-8")
    print("written:", ", ".join(sorted(p.name for p in HERE.glob("*.svg"))))
