#!/usr/bin/env python3
"""Render store screenshots in Chrome, then write promo tiles."""

import http.server
import socketserver
import subprocess
import threading
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "assets"
SHOTS = Path(__file__).resolve().parent / "shots"
ICON = ROOT / "icons" / "icon128.png"
CHROME = "/usr/bin/google-chrome"

BLUE = (74, 144, 217)
NAVY = (28, 49, 78)
WHITE = (255, 255, 255)
FONT_DIR = Path("/usr/share/fonts/truetype")
INTER_BOLD = FONT_DIR / "macos/Inter-Bold.ttf"
INTER_MED = FONT_DIR / "macos/Inter-Medium.ttf"
JB_BOLD = FONT_DIR / "jetbrains-mono/JetBrainsMono-Bold.ttf"
JA_REG = Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
JA_BOLD = Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def log_message(self, format, *args):
        pass


def serve():
    httpd = socketserver.TCPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd


def screenshot(url, dest, size=(1280, 800)):
    dest = Path(dest)
    tmp = dest.with_suffix(".raw.png")
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        f"--window-size={size[0]},{size[1]}",
        "--virtual-time-budget=5000",
        f"--screenshot={tmp}",
        url,
    ]
    subprocess.run(cmd, check=True, cwd=ROOT)
    image = Image.open(tmp).convert("RGB")
    if image.size != size:
        image = image.resize(size, Image.Resampling.LANCZOS)
    image.save(dest, "PNG")
    tmp.unlink(missing_ok=True)


def font(path, size):
    return ImageFont.truetype(str(path), size)


def ja_font(size, bold=False):
    path = JA_BOLD if bold else JA_REG
    return ImageFont.truetype(str(path), size, index=0)


def is_cjk(ch):
    code = ord(ch)
    return (
        0x3000 <= code <= 0x30FF
        or 0x3400 <= code <= 0x9FFF
        or 0xF900 <= code <= 0xFAFF
        or 0xFF00 <= code <= 0xFFEF
    )


def draw_mixed(draw, xy, text, latin, cjk, fill):
    x, y = xy
    for ch in text:
        fnt = cjk if is_cjk(ch) else latin
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt)


def promo_small():
    im = Image.new("RGBA", (440, 280), BLUE + (255,))
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.ellipse((-80, -90, 220, 210), fill=(255, 255, 255, 28))
    od.ellipse((260, 120, 520, 380), fill=(20, 70, 130, 35))
    im.alpha_composite(overlay)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((28, 28, 112, 112), 22, fill=WHITE)
    icon = Image.open(ICON).convert("RGBA").resize((68, 68), Image.Resampling.LANCZOS)
    im.alpha_composite(icon, (36, 36))
    d = ImageDraw.Draw(im)
    d.text((128, 36), "Tab History", font=font(INTER_BOLD, 30), fill=WHITE)
    draw_mixed(d, (128, 80), "迷子にならない", font(INTER_MED, 16), ja_font(16), (230, 241, 252))
    d.rounded_rectangle((28, 168, 206, 236), 14, fill=WHITE)
    d.rounded_rectangle((226, 168, 404, 236), 14, fill=WHITE)
    d.text((62, 184), "⌘ J", font=font(JB_BOLD, 28), fill=NAVY)
    d.text((260, 184), "⌘ K", font=font(JB_BOLD, 28), fill=NAVY)
    return im.convert("RGB")


def promo_marquee():
    im = Image.new("RGBA", (1400, 560), BLUE + (255,))
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.ellipse((-160, -180, 420, 400), fill=(255, 255, 255, 28))
    od.ellipse((980, 80, 1680, 780), fill=(20, 70, 130, 40))
    im.alpha_composite(overlay)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((80, 120, 216, 256), 32, fill=WHITE)
    icon = Image.open(ICON).convert("RGBA").resize((112, 112), Image.Resampling.LANCZOS)
    im.alpha_composite(icon, (92, 132))
    d = ImageDraw.Draw(im)
    d.text((248, 120), "Tab History", font=font(INTER_BOLD, 64), fill=WHITE)
    draw_mixed(
        d,
        (248, 208),
        "一個前に見ていたタブ、どこ行った？",
        font(INTER_MED, 30),
        ja_font(30),
        (232, 242, 252),
    )
    d.rounded_rectangle((80, 360, 300, 468), 20, fill=WHITE)
    d.rounded_rectangle((328, 360, 548, 468), 20, fill=WHITE)
    d.text((128, 390), "⌘ J", font=font(JB_BOLD, 36), fill=NAVY)
    d.text((376, 390), "⌘ K", font=font(JB_BOLD, 36), fill=NAVY)
    caption = ja_font(22)
    d.text((80, 488), "戻る", font=caption, fill=(232, 242, 252))
    d.text((328, 488), "進む", font=caption, fill=(232, 242, 252))
    return im.convert("RGB")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    httpd = serve()
    port = httpd.server_address[1]
    try:
        screenshot(f"http://127.0.0.1:{port}/store/shots/shot-1.html", OUT / "screenshot-1.png")
        screenshot(f"http://127.0.0.1:{port}/store/shots/shot-2.html", OUT / "screenshot-2.png")
    finally:
        httpd.shutdown()
        httpd.server_close()

    promo_small().save(OUT / "promo-small.png", "PNG")
    promo_marquee().save(OUT / "promo-marquee.png", "PNG")
    for leftover in ("screenshot-3.png", "screenshot-4.png"):
        (OUT / leftover).unlink(missing_ok=True)
    print(f"Wrote assets to {OUT}")


if __name__ == "__main__":
    main()
