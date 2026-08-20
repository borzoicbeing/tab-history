#!/usr/bin/env python3
"""Generate Chrome Web Store listing images."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "assets"
ICON = ROOT / "icons" / "icon128.png"

BLUE = (74, 144, 217)
BLUE_DARK = (42, 104, 176)
NAVY = (28, 49, 78)
INK = (34, 48, 64)
MUTED = (92, 110, 130)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
BG = (241, 246, 251)
KEY_BG = (248, 250, 252)
KEY_BORDER = (214, 224, 234)
PILL = (232, 242, 252)

FONT_DIR = Path("/usr/share/fonts/truetype")
INTER_REG = FONT_DIR / "macos/Inter-Regular.ttf"
INTER_MED = FONT_DIR / "macos/Inter-Medium.ttf"
INTER_SEMI = FONT_DIR / "macos/Inter-SemiBold.ttf"
INTER_BOLD = FONT_DIR / "macos/Inter-Bold.ttf"
JB_REG = FONT_DIR / "jetbrains-mono/JetBrainsMono-Regular.ttf"
JB_BOLD = FONT_DIR / "jetbrains-mono/JetBrainsMono-Bold.ttf"
JA = FONT_DIR / "wqy/wqy-microhei.ttc"


def font(path, size):
    return ImageFont.truetype(str(path), size)


def is_cjk(ch):
    code = ord(ch)
    return (
        0x3040 <= code <= 0x30FF
        or 0x3400 <= code <= 0x9FFF
        or 0xF900 <= code <= 0xFAFF
        or 0xFF00 <= code <= 0xFFEF
    )


def text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def draw_mixed(draw, xy, text, latin, cjk, fill):
    x, y = xy
    for ch in text:
        fnt = cjk if is_cjk(ch) else latin
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt)
    return x


def rounded_rect(draw, xy, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def paste_icon(canvas, size, xy):
    icon = Image.open(ICON).convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    canvas.alpha_composite(icon, xy)


def draw_key(draw, xy, label, width=168, height=88, fnt=None):
    x, y = xy
    rounded_rect(draw, (x, y, x + width, y + height), 16, KEY_BG, KEY_BORDER, 2)
    fnt = fnt or font(JB_BOLD, 34)
    tw, th = text_size(draw, label, fnt)
    draw.text((x + (width - tw) / 2, y + (height - th) / 2 - 2), label, font=fnt, fill=NAVY)


def card_shadow(base, box, radius=28):
    x0, y0, x1, y1 = box
    shadow = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle((x0, y0 + 10, x1, y1 + 14), radius=radius, fill=(20, 40, 70, 28))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    base.alpha_composite(shadow)
    ImageDraw.Draw(base).rounded_rectangle(box, radius=radius, fill=CARD)


def screenshot_1():
    im = Image.new("RGBA", (1280, 800), BG + (255,))
    d = ImageDraw.Draw(im)
    card_shadow(im, (80, 70, 1200, 730), 32)
    d = ImageDraw.Draw(im)

    paste_icon(im, 96, (160, 130))
    title = font(INTER_BOLD, 64)
    d.text((284, 142), "Tab History", font=title, fill=NAVY)

    sub_latin = font(INTER_MED, 28)
    sub_cjk = ImageFont.truetype(str(JA), 28)
    draw_mixed(d, (160, 262), "タブの切り替え履歴を、ショートカットで前後に移動", sub_latin, sub_cjk, INK)

    draw_key(d, (160, 360), "⌥ J", 220, 110, font(JB_BOLD, 40))
    draw_key(d, (410, 360), "⌥ K", 220, 110, font(JB_BOLD, 40))

    label = ImageFont.truetype(str(JA), 26)
    d.text((228, 490), "戻る", font=label, fill=MUTED)
    d.text((478, 490), "進む", font=label, fill=MUTED)

    note_latin = font(INTER_MED, 22)
    note_cjk = ImageFont.truetype(str(JA), 22)
    draw_mixed(d, (160, 580), "Windows / Linux は  Alt+J  /  Alt+K", note_latin, note_cjk, MUTED)
    draw_mixed(d, (160, 624), "ブラウザの「戻る / 進む」と同じ感覚で、タブをたどります。", note_latin, note_cjk, MUTED)
    return im.convert("RGB")


def tab_chip(draw, xy, w, title, active=False):
    x, y = xy
    fill = BLUE if active else (236, 242, 248)
    text = WHITE if active else INK
    rounded_rect(draw, (x, y, x + w, y + 64), 14, fill)
    latin = font(INTER_SEMI, 22)
    cjk = ImageFont.truetype(str(JA), 22)
    tw = 0
    for ch in title:
        tw += draw.textlength(ch, font=cjk if is_cjk(ch) else latin)
    start = x + (w - tw) / 2
    draw_mixed(draw, (start, y + 18), title, latin, cjk, text)


def screenshot_2():
    im = Image.new("RGBA", (1280, 800), BG + (255,))
    card_shadow(im, (80, 70, 1200, 730), 32)
    d = ImageDraw.Draw(im)

    heading_latin = font(INTER_SEMI, 36)
    heading_cjk = ImageFont.truetype(str(JA), 36)
    draw_mixed(d, (160, 132), "タブを切り替えた順番を覚えておきます", heading_latin, heading_cjk, NAVY)

    # Browser-like strip
    rounded_rect(d, (160, 230, 1120, 430), 22, (248, 251, 254), KEY_BORDER, 2)
    tab_chip(d, (190, 268), 200, "Docs", False)
    tab_chip(d, (410, 268), 200, "GitHub", False)
    tab_chip(d, (630, 268), 220, "メール", True)
    tab_chip(d, (870, 268), 200, "カレンダー", False)

    body_latin = font(INTER_MED, 22)
    body_cjk = ImageFont.truetype(str(JA), 22)
    draw_mixed(d, (190, 360), "いま見ているタブ", body_latin, body_cjk, MUTED)

    # History trail
    draw_mixed(d, (160, 480), "履歴", font(INTER_SEMI, 22), ImageFont.truetype(str(JA), 22), BLUE_DARK)
    items = [("Docs", False), ("GitHub", False), ("メール", True)]
    x = 160
    for i, (name, active) in enumerate(items):
        tab_chip(d, (x, 526), 180, name, active)
        x += 200
        if i < len(items) - 1:
            d.text((x - 28, 538), "→", font=font(INTER_BOLD, 28), fill=BLUE)

    draw_mixed(d, (160, 630), "⌥J でひとつ前へ。手動で別タブへ移ると、先の履歴は消えます。", body_latin, body_cjk, INK)
    return im.convert("RGB")


def screenshot_3():
    im = Image.new("RGBA", (1280, 800), BG + (255,))
    card_shadow(im, (80, 70, 1200, 730), 32)
    d = ImageDraw.Draw(im)

    heading_latin = font(INTER_SEMI, 36)
    heading_cjk = ImageFont.truetype(str(JA), 36)
    draw_mixed(d, (160, 132), "端末の中だけで動きます", heading_latin, heading_cjk, NAVY)

    points = [
        ("タイトルと URL は一覧表示のためだけに読む", "Local only"),
        ("保存するのはタブ ID だけ", "chrome.storage.session"),
        ("サーバー送信なし / 解析なし", "No network access"),
        ("ブラウザを終了すると履歴は消えます", "Session only"),
    ]
    y = 230
    body_latin = font(INTER_MED, 26)
    body_cjk = ImageFont.truetype(str(JA), 26)
    small = font(JB_REG, 16)
    for text, tag in points:
        rounded_rect(d, (160, y, 1120, y + 88), 18, (248, 251, 254), KEY_BORDER, 2)
        d.ellipse((186, y + 34, 210, y + 58), fill=BLUE)
        draw_mixed(d, (236, y + 14), text, body_latin, body_cjk, INK)
        pill_w = text_size(d, tag, small)[0] + 28
        rounded_rect(d, (236, y + 50, 236 + pill_w, y + 74), 10, PILL)
        d.text((250, y + 52), tag, font=small, fill=BLUE_DARK)
        y += 104
    return im.convert("RGB")


def promo_small():
    im = Image.new("RGBA", (440, 280), BLUE + (255,))
    d = ImageDraw.Draw(im)
    # Soft overlay circle
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.ellipse((-80, -90, 220, 210), fill=(255, 255, 255, 28))
    od.ellipse((260, 120, 520, 380), fill=(20, 70, 130, 35))
    im.alpha_composite(overlay)
    d = ImageDraw.Draw(im)

    icon = Image.open(ICON).convert("RGBA").resize((72, 72), Image.Resampling.LANCZOS)
    # icon already has blue bg; draw a white plate
    d.rounded_rectangle((28, 28, 112, 112), 22, fill=WHITE)
    im.alpha_composite(icon.resize((68, 68), Image.Resampling.LANCZOS), (36, 36))
    d = ImageDraw.Draw(im)

    d.text((128, 40), "Tab History", font=font(INTER_BOLD, 32), fill=WHITE)
    draw_mixed(
        d,
        (128, 84),
        "タブ履歴を前後に移動",
        font(INTER_MED, 18),
        ImageFont.truetype(str(JA), 18),
        (230, 241, 252),
    )

    d.rounded_rectangle((28, 168, 206, 236), 14, fill=WHITE)
    d.rounded_rectangle((226, 168, 404, 236), 14, fill=WHITE)
    d.text((62, 184), "⌥ J", font=font(JB_BOLD, 28), fill=NAVY)
    d.text((260, 184), "⌥ K", font=font(JB_BOLD, 28), fill=NAVY)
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

    d.text((248, 128), "Tab History", font=font(INTER_BOLD, 72), fill=WHITE)
    draw_mixed(
        d,
        (248, 220),
        "タブの切り替え履歴を、⌥J / ⌥K で行き来",
        font(INTER_MED, 32),
        ImageFont.truetype(str(JA), 32),
        (232, 242, 252),
    )

    d.rounded_rectangle((80, 360, 300, 468), 20, fill=WHITE)
    d.rounded_rectangle((328, 360, 548, 468), 20, fill=WHITE)
    d.text((128, 390), "⌥ J", font=font(JB_BOLD, 36), fill=NAVY)
    d.text((376, 390), "⌥ K", font=font(JB_BOLD, 36), fill=NAVY)
    caption = ImageFont.truetype(str(JA), 22)
    d.text((80, 488), "戻る", font=caption, fill=(232, 242, 252))
    d.text((328, 488), "進む", font=caption, fill=(232, 242, 252))
    return im.convert("RGB")


def screenshot_4():
    im = Image.new("RGBA", (1280, 800), BG + (255,))
    card_shadow(im, (80, 70, 1200, 730), 32)
    d = ImageDraw.Draw(im)

    heading_latin = font(INTER_SEMI, 36)
    heading_cjk = ImageFont.truetype(str(JA), 36)
    draw_mixed(d, (160, 120), "履歴一覧から選ぶこともできます", heading_latin, heading_cjk, NAVY)

    rounded_rect(d, (280, 200, 1000, 600), 22, WHITE, KEY_BORDER, 2)
    rows = [
        ("Docs", "docs.google.com", False),
        ("GitHub", "github.com", True),
        ("メール", "mail.google.com", False),
        ("カレンダー", "calendar.google.com", False),
    ]
    y = 230
    body_latin = font(INTER_SEMI, 22)
    body_cjk = ImageFont.truetype(str(JA), 22)
    host_f = font(INTER_REG, 16)
    for title, host, selected in rows:
        if selected:
            rounded_rect(d, (304, y - 10, 976, y + 62), 14, (228, 240, 251), (189, 212, 236), 1)
        draw_mixed(d, (328, y), title, body_latin, body_cjk, NAVY)
        d.text((328, y + 28), host, font=host_f, fill=MUTED)
        y += 78

    hint = ImageFont.truetype(str(JA), 20)
    draw_mixed(d, (160, 640), "⌥⇧J で開く。J / K で上下、Enter で移動。", font(INTER_MED, 20), hint, MUTED)
    return im.convert("RGB")


def convert_icons():
    for name in ("icon16", "icon48", "icon128"):
        path = ROOT / "icons" / f"{name}.png"
        Image.open(path).convert("RGBA").save(path, "PNG")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    convert_icons()
    screenshot_1().save(OUT / "screenshot-1.png", "PNG")
    screenshot_2().save(OUT / "screenshot-2.png", "PNG")
    screenshot_3().save(OUT / "screenshot-3.png", "PNG")
    screenshot_4().save(OUT / "screenshot-4.png", "PNG")
    promo_small().save(OUT / "promo-small.png", "PNG")
    promo_marquee().save(OUT / "promo-marquee.png", "PNG")
    print(f"Wrote assets to {OUT}")


if __name__ == "__main__":
    main()
