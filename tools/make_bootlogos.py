#!/usr/bin/env python3
"""Build FerOS boot logos for the Lumia 535 PLAT partition.

Outputs:
    assets/bootlogo/logo1.png  (540x960 RGB PNG, first boot stage)
    assets/bootlogo/logo2.bmp  (540x960 8-bit paletted BMP, second stage)
    assets/bootlogo/logo1_preview.png / logo2_preview.png (for viewing)

The original PLAT files are exactly 540x960; logo1 is PNG and logo2 is an
8-bit paletted BMP. Keep these formats/resolutions to avoid black-screen boots.
"""

from pathlib import Path
import struct
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "feros-logo-win10-style-transparent.png"
OUT = ROOT / "assets" / "bootlogo"
W, H = 540, 960
BLACK = (0, 0, 0)


def fit_center(img: Image.Image, max_w: int) -> Image.Image:
    """Scale a transparent image to max_w wide and center it on a black 540x960 screen."""
    bbox = img.getbbox()
    img = img.crop(bbox)
    scale = max_w / img.width
    new_size = (max_w, round(img.height * scale))
    img = img.resize(new_size, Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), BLACK + (255,))
    x = (W - img.width) // 2
    y = (H - img.height) // 2
    canvas.alpha_composite(img, (x, y))
    return canvas.convert("RGB")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    src = Image.open(SRC).convert("RGBA")

    # First boot stage: FerOS logo + "FerOS WinPhone 8.1" wordmark.
    logo1 = fit_center(src, 440)
    logo1.save(OUT / "logo1.png", optimize=True)

    # Second boot stage: the yellow FerOS window emblem only.
    window = src.crop((139, 110, 546, 493))
    logo2_rgb = fit_center(window, 230)
    logo2_rgb.save(OUT / "logo2_preview.png", optimize=True)

    # 24-bit BMP used by the WP8.1 OEM boot-screen override registry tweak.
    logo2_rgb.save(OUT / "FerOSBoot.bmp", format="BMP")

    # Must be 8-bit paletted BMP (same as stock logo2.bmp), no dithering.
    logo2_p = logo2_rgb.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    bmp_path = OUT / "logo2.bmp"
    logo2_p.save(bmp_path, format="BMP")

    # Match the stock header exactly: biSizeImage=0, ppm=0, clrUsed=0, clrImportant=0.
    data = bytearray(bmp_path.read_bytes())
    for offset in (34, 38, 42, 46, 50):
        struct.pack_into("<I", data, offset, 0)
    bmp_path.write_bytes(data)

    # Save a preview of the actual BMP as well (for visual check).
    logo2_view = Image.open(bmp_path).convert("RGB")
    logo2_view.save(OUT / "logo2_preview.png", optimize=True)

    # Side-by-side preview sheet: stage 1 and stage 2.
    margin, top, gap = 24, 56, 24
    sheet = Image.new("RGB", (W * 2 + margin * 2 + gap, H + top + margin), (24, 24, 24))
    sheet.paste(logo1, (margin, top))
    sheet.paste(logo2_view, (margin + W + gap, top))
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 24)
    except OSError:
        font = ImageFont.load_default()
    draw.text((margin, 16), "1. Первый экран (logo1.png)", fill=(255, 214, 0), font=font)
    draw.text((margin + W + gap, 16), "2. Второй экран (logo2.bmp)", fill=(255, 214, 0), font=font)
    sheet.save(OUT / "preview.png", optimize=True)

    print("logo1.png:", (OUT / "logo1.png").stat().st_size, "bytes", Image.open(OUT / "logo1.png").size, Image.open(OUT / "logo1.png").mode)
    im2 = Image.open(OUT / "logo2.bmp")
    print("logo2.bmp:", (OUT / "logo2.bmp").stat().st_size, "bytes", im2.size, im2.mode, im2.format)


if __name__ == "__main__":
    main()
