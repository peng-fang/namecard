"""Generate the namecard's deployable image and contact assets.

Run from the repository root:

    python tools/build_assets.py

Outputs:
    public/images/*.webp       optimized identity illustrations
    public/namecard-qr.svg     QR code for the live card
    public/og-cover.png        1200x630 social sharing cover
    public/icon-192.png        home-screen icon
    public/icon-512.png        home-screen icon
    public/apple-touch-icon.png
    public/peng-fang.vcf       downloadable contact card

Source illustrations live in design/illustrations/ and are not deployed.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import segno
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "design" / "illustrations"
PUBLIC = ROOT / "public"
CARD_URL = "https://peng-fang.github.io/namecard/"

CJK_BOLD = Path(r"C:\Windows\Fonts\msyhbd.ttc")
CJK_REGULAR = Path(r"C:\Windows\Fonts\msyh.ttc")
LATIN_BOLD = Path(r"C:\Windows\Fonts\segoeuib.ttf")
LATIN_REGULAR = Path(r"C:\Windows\Fonts\segoeui.ttf")


def optimize_illustrations() -> None:
    target_dir = PUBLIC / "images"
    target_dir.mkdir(parents=True, exist_ok=True)
    for source in sorted(SOURCE.glob("*.png")):
        image = Image.open(source).convert("RGB")
        width = 760
        height = round(image.height * width / image.width)
        image = image.resize((width, height), Image.Resampling.LANCZOS)
        destination = target_dir / f"{source.stem}.webp"
        image.save(destination, "WEBP", quality=84, method=6)
        print(f"{destination.relative_to(ROOT)}: {destination.stat().st_size // 1024} KB")


def build_qr() -> None:
    qr = segno.make(CARD_URL, error="m")
    qr.save(
        PUBLIC / "namecard-qr.svg",
        kind="svg",
        scale=10,
        border=2,
        dark="#101015",
        light="#ffffff",
    )
    print(f"public/namecard-qr.svg: for {CARD_URL}")


def rounded_icon(size: int, destination: Path) -> None:
    scale = 4
    canvas = Image.new("RGBA", (size * scale, size * scale), (0, 0, 0, 0))
    gradient = Image.new("RGBA", canvas.size)
    pixels = gradient.load()
    for y in range(canvas.height):
        for x in range(canvas.width):
            mix = (x / canvas.width + y / canvas.height) / 2
            r = round(41 + (125 - 41) * mix)
            g = round(151 + (92 - 151) * mix)
            b = 255
            pixels[x, y] = (r, g, b, 255)

    mask = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, canvas.width - 1, canvas.height - 1),
        radius=round(size * scale * 0.23),
        fill=255,
    )
    canvas.paste(gradient, (0, 0), mask)

    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(str(LATIN_BOLD), round(size * scale * 0.62))
    text = "P"
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    draw.text(
        ((canvas.width - (right - left)) / 2 - left, (canvas.height - (bottom - top)) / 2 - top),
        text,
        font=font,
        fill="white",
    )
    canvas.resize((size, size), Image.Resampling.LANCZOS).save(destination)
    print(f"{destination.relative_to(ROOT)}: {size}x{size}")


def build_og_cover() -> None:
    width, height = 1200, 630
    cover = Image.new("RGB", (width, height), "#080b14")
    draw = ImageDraw.Draw(cover, "RGBA")

    # Soft brand glows, mirrored by the site's hero background.
    for cx, cy, radius, color in (
        (170, 120, 430, (41, 151, 255, 74)),
        (1080, 560, 430, (125, 92, 255, 66)),
        (860, 80, 240, (41, 151, 255, 32)),
    ):
        for step in range(radius, 0, -4):
            alpha = int(color[3] * (1 - step / radius) ** 2)
            draw.ellipse(
                (cx - step, cy - step, cx + step, cy + step),
                fill=(color[0], color[1], color[2], alpha),
            )

    # Faint technical grid.
    for x in range(0, width, 48):
        draw.line((x, 0, x, height), fill=(255, 255, 255, 7))
    for y in range(0, height, 48):
        draw.line((0, y, width, y), fill=(255, 255, 255, 7))

    title_font = ImageFont.truetype(str(CJK_BOLD), 176)
    kicker_font = ImageFont.truetype(str(LATIN_BOLD), 25)
    role_font = ImageFont.truetype(str(CJK_REGULAR), 31)
    small_font = ImageFont.truetype(str(LATIN_REGULAR), 26)
    url_font = ImageFont.truetype(str(LATIN_BOLD), 28)

    draw.text((86, 74), "PENG FANG  /  DIGITAL NAME CARD", font=kicker_font, fill=(120, 190, 255, 235))
    draw.text((80, 128), "彭方", font=title_font, fill=(246, 248, 255, 255))
    dot_x = 80 + draw.textlength("彭方", font=title_font)
    draw.text((dot_x, 128), "。", font=title_font, fill=(65, 168, 255, 255))

    draw.text((90, 372), "学生  ·  程序员  ·  连续创业者  ·  技术爱好者与极客", font=role_font, fill=(186, 199, 226, 255))
    draw.text(
        (90, 432),
        "学习 AI，观察科技，创造真正有用的产品。",
        font=role_font,
        fill=(142, 158, 193, 255),
    )

    draw.line((90, 520, 1110, 520), fill=(255, 255, 255, 44))
    draw.text((90, 548), "peng-fang.github.io/namecard", font=url_font, fill=(126, 196, 255, 255))
    draw.text((1110, 548), "OPEN TO BUILD", font=small_font, fill=(142, 158, 193, 255), anchor="ra")

    # Monogram seal.
    seal = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    seal_draw = ImageDraw.Draw(seal, "RGBA")
    seal_draw.rounded_rectangle((0, 0, 299, 299), radius=76, fill=(255, 255, 255, 16), outline=(255, 255, 255, 60), width=2)
    seal_draw.rounded_rectangle((36, 36, 263, 263), radius=52, fill=(41, 151, 255, 38))
    seal_font = ImageFont.truetype(str(LATIN_BOLD), 120)
    seal_draw.text((150, 140), "PF", font=seal_font, fill=(255, 255, 255, 235), anchor="mm")
    cover.paste(seal, (820, 210), seal)

    cover.save(PUBLIC / "og-cover.png", optimize=True)
    print(f"public/og-cover.png: {width}x{height}, {(PUBLIC / 'og-cover.png').stat().st_size // 1024} KB")


def build_vcard() -> None:
    lines = [
        "BEGIN:VCARD",
        "VERSION:3.0",
        "N:彭;方;;;",
        "FN:彭方",
        "NICKNAME:Peng Fang",
        "ORG:香港大学",
        "TITLE:计算机科学硕士 · AI 应用开发",
        "URL:https://peng-fang.github.io/namecard/",
        "X-QQ:2210846296",
        "X-SOCIALPROFILE;TYPE=github:https://github.com/peng-fang",
        "NOTE:学生 / 程序员 / 连续创业者 / 技术爱好者与极客。保持好奇，持续创造。",
        "REV:2026-12-05T00:00:00Z",
        "END:VCARD",
    ]
    payload = "\r\n".join(lines) + "\r\n"
    for destination in (PUBLIC / "peng-fang.vcf", ROOT / "peng-fang.vcf"):
        destination.write_text(payload, encoding="utf-8", newline="")
        print(f"{destination.relative_to(ROOT)}: contact card")


def main() -> None:
    optimize_illustrations()
    build_qr()
    rounded_icon(192, PUBLIC / "icon-192.png")
    rounded_icon(512, PUBLIC / "icon-512.png")
    rounded_icon(180, PUBLIC / "apple-touch-icon.png")
    build_og_cover()
    build_vcard()

    # The root copies keep the page working when index.html is opened
    # directly from disk (file://), while public/ is what Vite deploys.
    shutil.copyfile(PUBLIC / "namecard-qr.svg", ROOT / "namecard-qr.svg")
    shutil.copyfile(PUBLIC / "apple-touch-icon.png", ROOT / "apple-touch-icon.png")
    print("root copies: namecard-qr.svg, apple-touch-icon.png")


if __name__ == "__main__":
    main()
