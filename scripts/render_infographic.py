#!/usr/bin/env python3
"""SkyCache 1.35.1 Village DTN features card. ASCII text only."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "infographic.png"
W, H = 1600, 900


def font(size: int, bold: bool = False):
    kit = Path.home() / "design-assets" / "fontshare"
    paths = []
    if bold:
        paths += [
            str(kit / "clash-display" / "otf" / "ClashDisplay-Semibold.otf"),
            r"C:\Windows\Fonts\segoeuib.ttf",
        ]
    else:
        paths += [
            str(kit / "satoshi" / "otf" / "Satoshi-Medium.otf"),
            r"C:\Windows\Fonts\segoeui.ttf",
        ]
    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main() -> None:
    img = Image.new("RGB", (W, H), (8, 14, 22))
    d = ImageDraw.Draw(img)
    for x in range(W):
        t = x / (W - 1)
        d.line([(x, 0), (x, 8)], fill=(int(40 + 80 * t), int(180 + 40 * (1 - t)), 210))
    d.rounded_rectangle((48, 48, W - 48, H - 48), radius=28, fill=(14, 22, 34), outline=(40, 90, 110), width=2)
    d.text((88, 88), "SKYCACHE", font=font(22), fill=(90, 200, 210))
    d.text((88, 130), "Village DTN  1.35.1", font=font(60, True), fill=(232, 244, 248))
    d.text((88, 214), "Receive-only open knowledge. Not Starlink. Not RFC 9171.", font=font(26), fill=(150, 180, 190))
    cards = [
        ("Store", "Payload SHA-256, TTL, hop-limit, custody."),
        ("Mule", "USB mule v2 rejects a tampered bundle."),
        ("Mesh", "Hop-forward is a sim. Unlicensed Wi-Fi only."),
        ("Law", "Free-to-air or openly licensed. No decrypt."),
    ]
    for i, (title, body) in enumerate(cards):
        x = 88 + (i % 2) * 720
        y = 310 + (i // 2) * 180
        d.rounded_rectangle((x, y, x + 680, y + 150), radius=18, fill=(18, 32, 48), outline=(50, 110, 130))
        d.text((x + 28, y + 28), title, font=font(28, True), fill=(120, 220, 210))
        d.text((x + 28, y + 78), body, font=font(22), fill=(210, 225, 230))
    d.text((88, 800), "skycache.jonbailey.xyz   |   MIT   |   card 2026-10-11", font=font(20), fill=(120, 150, 160))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
