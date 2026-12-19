#!/usr/bin/env python3
"""Kitty opening art — layered generator.

Usage:
  python3 gerar.py [--avatar PATH] [--focal-y 0-100] [--reset]
                   [--texto #HEX] [--acento #HEX] [--traducao #HEX]
                   [--meta #HEX] [--divisor #HEX]

No arguments: reads cores.conf (if present) and uses avatar.jpg.
Precedence: argument > cores.conf > defaults below.
--reset ignores cores.conf and restores every default color.
"""
import argparse
import math
import os
import re
import shutil
import sys

# Pillow is imported in main(), after argument parsing. This keeps
# `gerar.py --help` working on a machine without Pillow or fonts.
Image = ImageDraw = ImageFont = None
FAMILY = ""
FONT_PATHS = {}

HERE = os.path.dirname(os.path.abspath(__file__))
AVATAR = os.path.join(HERE, "avatar.jpg")
CORES = os.path.join(HERE, "cores.conf")

# Hand-editable defaults (crimson palette).
DEFAULT_CORES = {
    "texto": "#f0ece4",
    "acento": "#ff1e2e",
    "traducao": "#8ca6c4",
    "meta": "#7d8290",
    "divisor": "#26262e",
}

CREAM = (243, 220, 192)
PHRASE = ["VIDEMUS", "NUNC PER", "SPECULUM", "IN", "AENIGMATE"]
LEGEND = "VIDEMUS NUNC PER SPECULUM · IN AENIGMATE"
TRAD = "“e vemos agora como em espelho, em enigma”"
REF = "1 COR 13 : 12"
FOOT_L = "Nº 01 — fantasma na máquina"
FOOT_R = "madman shell"


def pick_fonts():
    """First complete family wins. Priority: Georgia > Noto Serif > Liberation Serif.

    Noto before Liberation keeps current visuals unchanged on machines that
    already use Noto. Liberation covers a clean Arch install with only
    ttf-liberation (files are LiberationSerif-*.ttf under fonts/liberation/).
    """
    candidates = [
        ("Georgia", {
            "Regular": ["/usr/share/fonts/truetype/msttcorefonts/Georgia.ttf",
                        "/usr/share/fonts/truetype/msttcorefonts/georgia.ttf"],
            "Bold": ["/usr/share/fonts/truetype/msttcorefonts/Georgia_Bold.ttf",
                     "/usr/share/fonts/truetype/msttcorefonts/georgiab.ttf"],
            "Italic": ["/usr/share/fonts/truetype/msttcorefonts/Georgia_Italic.ttf",
                       "/usr/share/fonts/truetype/msttcorefonts/georgiai.ttf"],
            "BoldItalic": ["/usr/share/fonts/truetype/msttcorefonts/Georgia_Bold_Italic.ttf",
                           "/usr/share/fonts/truetype/msttcorefonts/georgiaz.ttf"],
        }),
        ("Noto Serif", {
            "Regular": ["/usr/share/fonts/noto/NotoSerif-Regular.ttf"],
            "Bold": ["/usr/share/fonts/noto/NotoSerif-Bold.ttf"],
            "Italic": ["/usr/share/fonts/noto/NotoSerif-Italic.ttf"],
            "BoldItalic": ["/usr/share/fonts/noto/NotoSerif-BoldItalic.ttf"],
        }),
        ("Liberation Serif", {
            "Regular": ["/usr/share/fonts/liberation/LiberationSerif-Regular.ttf",
                        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"],
            "Bold": ["/usr/share/fonts/liberation/LiberationSerif-Bold.ttf",
                     "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"],
            "Italic": ["/usr/share/fonts/liberation/LiberationSerif-Italic.ttf",
                       "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"],
            "BoldItalic": ["/usr/share/fonts/liberation/LiberationSerif-BoldItalic.ttf",
                           "/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"],
        }),
    ]
    for family, paths in candidates:
        picked = {}
        for style, options in paths.items():
            for path in options:
                if os.path.exists(path):
                    picked[style] = path
                    break
        if len(picked) == len(paths):
            return family, picked
    raise SystemExit("error: no serif font found (install noto-fonts or ttf-liberation)")


_fonts = {}


def font(size, style="Regular"):
    key = (size, style)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(FONT_PATHS[style], size)
    return _fonts[key]


def tracked_width(f, text, tracking):
    return sum(f.getlength(ch) for ch in text) + tracking * len(text)


def draw_tracked(draw, x, y, text, f, fill, tracking=0.0):
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=f, fill=fill, anchor="la")
        cx += f.getlength(ch) + tracking
    return cx - tracking


def star_polygon(cx, cy, size):
    pts = [(12, 1), (14.2, 9.8), (23, 12), (14.2, 14.2),
           (12, 23), (9.8, 14.2), (1, 12), (9.8, 9.8)]
    s = size / 24.0
    return [(cx + (px - 12) * s, cy + (py - 12) * s) for px, py in pts]


def draw_star(draw, x, y, size, fill):
    draw.polygon(star_polygon(x + size / 2.0, y + size / 2.0, size), fill=fill)


def add_corners(canvas, x0, y0, w, h, fill):
    overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    inset, arm, t = 12, 28, 4
    col = tuple(fill) + (230,)
    left, right = x0 + inset, x0 + w - inset
    top, bottom = y0 + inset, y0 + h - inset
    for hx, dx in ((left, 1), (right, -1)):
        for vy, dy in ((top, 1), (bottom, -1)):
            xa, xb = sorted((hx, hx + dx * arm))
            ya, yb = sorted((vy, vy + dy * t))
            d.rectangle((xa, ya, xb - 1, yb - 1), fill=col)
            xa, xb = sorted((hx, hx + dx * t))
            ya, yb = sorted((vy, vy + dy * arm))
            d.rectangle((xa, ya, xb - 1, yb - 1), fill=col)
    canvas.paste(overlay, (0, 0), overlay)


def add_vertical_legend(canvas_photo):
    """Full vertical legend on a pill at the right edge of the 600x600 crop."""
    fsize, tracking_em = 18, 0.18
    f = font(fsize, "Regular")
    tracking = fsize * tracking_em
    text_w = tracked_width(f, LEGEND, tracking) - tracking
    ascent, descent = f.getmetrics()
    line_h = ascent + descent
    pad_along, pad_cross = 6, 16
    tw = int(math.ceil(text_w)) + 2 * pad_along
    th = line_h + 2 * pad_cross
    layer = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rectangle((0, 0, tw - 1, th - 1), fill=(5, 5, 6, 140))
    draw_tracked(d, pad_along, pad_cross, LEGEND, f, CREAM + (255,), tracking)
    layer = layer.rotate(90, expand=True)
    lw, lh = layer.size
    px = canvas_photo.width - 16 - lw
    py = (canvas_photo.height - lh) // 2
    canvas_photo.paste(layer, (px, py), layer)


def make_avatar_crops(img, focal_y, accent):
    W, H = img.size
    side = min(W, H)
    left = (W - side) // 2
    top = int(round((H - side) * focal_y / 100.0))
    top = max(0, min(H - side, top))
    col = img.crop((left, top, left + side, top + side)).resize((600, 600), Image.LANCZOS)
    add_vertical_legend(col)
    add_corners(col, 0, 0, 600, 600, accent)

    bh = min(H, max(1, int(round(W / 3.67))))
    by = int(round((H - bh) * focal_y / 100.0))
    by = max(0, min(H - bh, by))
    ban = img.crop((0, by, W, by + bh)).resize((880, 240), Image.LANCZOS)
    add_corners(ban, 0, 0, 880, 240, accent)
    return col, ban


def make_texto_grande(colors):
    c = Image.new("RGBA", (560, 562), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    texto, acento, trad, meta = colors["texto"], colors["acento"], colors["traducao"], colors["meta"]
    f_phrase = font(60, "Bold")
    f_trad = font(26, "Italic")
    f_ref = font(21, "Regular")

    draw_star(d, 0, 0, 44, acento)
    y_phrase = 52
    lh = 60 * 1.28
    for i, line in enumerate(PHRASE):
        draw_tracked(d, 0, round(y_phrase + i * lh), line, f_phrase, texto, 60 * 0.16)
    y = y_phrase + 5 * lh + 28
    d.rectangle((0, round(y), 87, round(y) + 3), fill=acento)
    y = round(y) + 4 + 20
    draw_tracked(d, 0, y, TRAD, f_trad, trad, 0)
    y += 34 + 8
    draw_tracked(d, 0, y, REF, f_ref, meta, 21 * 0.3)
    return c


def make_texto_media(colors):
    c = Image.new("RGBA", (344, 374), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    texto, acento = colors["texto"], colors["acento"]
    f_phrase = font(44, "Bold")
    draw_star(d, 0, 0, 34, acento)
    y_phrase = 40
    lh = 44 * 1.28
    for i, line in enumerate(PHRASE):
        draw_tracked(d, 0, round(y_phrase + i * lh), line, f_phrase, texto, 44 * 0.16)
    y = y_phrase + 5 * lh + 28
    d.rectangle((0, round(y), 87, round(y) + 3), fill=acento)
    return c


def make_texto_pequena(colors):
    c = Image.new("RGBA", (843, 54), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    texto, acento = colors["texto"], colors["acento"]
    text = " · ".join(PHRASE)
    f = font(23, "Bold")
    tracking = 23 * 0.22
    draw_tracked(d, 0, 0, text, f, texto, tracking)
    rule_y = round(23 * 1.28 + 20)
    d.rectangle(((843 - 88) // 2, rule_y, (843 - 88) // 2 + 87, rule_y + 3), fill=acento)
    return c


def make_texto_minuscula(colors):
    c = Image.new("RGBA", (208, 167), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    texto = colors["texto"]
    f = font(26, "Bold")
    tracking = 26 * 0.18
    lh = 26 * 1.28
    for i, line in enumerate(PHRASE):
        tw = tracked_width(f, line, tracking) - tracking
        draw_tracked(d, round((208 - tw) / 2), round(i * lh), line, f, texto, tracking)
    return c


def draw_footer_strip(w, h, inset, pad_top, colors, draw_left=True):
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    divisor, meta, texto, acento = colors["divisor"], colors["meta"], colors["texto"], colors["acento"]
    x_left, x_right = inset, w - inset
    d.rectangle((x_left, 0, x_right - 1, 1), fill=divisor)
    f = font(22, "Regular")
    text_top = pad_top
    if draw_left:
        draw_tracked(d, x_left, text_top, FOOT_L, f, meta, 0)
    tracking = 22 * 0.06
    tw = tracked_width(f, FOOT_R, tracking) - tracking
    total = 12 + 12 + tw
    start = x_right - total
    bb = f.getbbox("madman", anchor="la")
    cy = text_top + (bb[1] + bb[3]) / 2.0
    d.ellipse((start, cy - 6, start + 12, cy + 6), fill=acento)
    draw_tracked(d, start + 24, text_top, FOOT_R, f, texto, tracking)
    return c


HEX_RE = re.compile(r"^#?([0-9a-fA-F]{6})$")


def parse_hex(name, value):
    m = HEX_RE.match(value or "")
    if not m:
        raise ValueError(f"invalid hex for {name}: {value!r} (expected #RRGGBB)")
    return "#" + m.group(1).lower()


def hex_to_rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def read_conf(path):
    vals = {}
    if not os.path.exists(path):
        return vals
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            if k in DEFAULT_CORES:
                vals[k] = parse_hex(f"cores.conf:{k}", v.strip())
    return vals


def resolve_colors(args):
    # --reset ignores cores.conf, so every color returns to its default.
    conf = {} if getattr(args, "reset", False) else read_conf(CORES)
    out = {}
    for key in DEFAULT_CORES:
        val = getattr(args, key, None)
        if val is not None:
            out[key] = parse_hex(f"--{key}", val)
        elif key in conf:
            out[key] = conf[key]
        else:
            out[key] = parse_hex(f"default:{key}", DEFAULT_CORES[key])
    return out


def main():
    ap = argparse.ArgumentParser(description="Generate kitty opening-art layers.")
    ap.add_argument("--avatar", help="avatar image (if different from avatar.jpg, it becomes the new avatar.jpg)")
    ap.add_argument("--focal-y", type=float, default=10.0, help="vertical crop focus, 0-100 (default 10)")
    ap.add_argument("--texto", help="hex for the phrase and right footer")
    ap.add_argument("--acento", help="hex for star/rule/marks/dot")
    ap.add_argument("--traducao", help="hex for the translation")
    ap.add_argument("--meta", help="hex for ref and Nº 01")
    ap.add_argument("--divisor", help="hex for the divider")
    ap.add_argument("--reset", action="store_true",
                    help="ignore cores.conf and restore all default colors")
    args = ap.parse_args()

    if not (0 <= args.focal_y <= 100):
        print("error: --focal-y must be between 0 and 100", file=sys.stderr)
        return 2

    try:
        cores_hex = resolve_colors(args)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    global Image, ImageDraw, ImageFont, FAMILY, FONT_PATHS
    try:
        from PIL import Image as _Image, ImageDraw as _ImageDraw, ImageFont as _ImageFont
    except ImportError:
        print("error: Pillow is not installed (pacman -S python-pillow)", file=sys.stderr)
        return 2
    Image, ImageDraw, ImageFont = _Image, _ImageDraw, _ImageFont
    try:
        FAMILY, FONT_PATHS = pick_fonts()
    except SystemExit as e:
        print(str(e), file=sys.stderr)
        return 2

    avatar_path = os.path.abspath(args.avatar) if args.avatar else AVATAR
    if not os.path.isfile(avatar_path):
        print(f"error: avatar not found: {avatar_path}", file=sys.stderr)
        return 2
    try:
        with Image.open(avatar_path) as im:
            src = im.convert("RGB")
    except Exception as e:
        print(f"error: could not open avatar {avatar_path}: {e}", file=sys.stderr)
        return 2

    colors = {k: hex_to_rgb(v) for k, v in cores_hex.items()}

    # Generate everything in memory before writing any file.
    col, ban = make_avatar_crops(src, args.focal_y, colors["acento"])
    textos = {
        "texto-grande.png": make_texto_grande(colors),
        "texto-media.png": make_texto_media(colors),
        "texto-pequena.png": make_texto_pequena(colors),
        "texto-minuscula.png": make_texto_minuscula(colors),
    }
    rodapes = {
        "rodape.png": draw_footer_strip(1760, 81, 44, 22, colors),
        "rodape-media.png": draw_footer_strip(1280, 61, 44, 18, colors),
        "rodape-pequena.png": draw_footer_strip(880, 73, 44, 22, colors),
        "rodape-direita.png": draw_footer_strip(600, 73, 32, 22, colors, draw_left=False),
    }

    # Write only after everything is generated. Each file goes to a
    # temporary sibling first, then replaces the target in one rename,
    # so a crash mid-write cannot leave a half-written asset.
    # cores.conf is written first: arte.zsh regenerates when it is newer
    # than an asset, so it must not be the newest file after a good run.
    def save_atomic(img, name, fmt, **kw):
        target = os.path.join(HERE, name)
        tmp = target + ".tmp"
        img.save(tmp, fmt, **kw)
        os.replace(tmp, target)

    tmp_cores = CORES + ".tmp"
    with open(tmp_cores, "w", encoding="utf-8") as fh:
        for key in ("texto", "acento", "traducao", "meta", "divisor"):
            fh.write(f"{key}={cores_hex[key]}\n")
    os.replace(tmp_cores, CORES)

    same_avatar = os.path.exists(AVATAR) and os.path.samefile(avatar_path, AVATAR)
    if not same_avatar:
        tmp_avatar = AVATAR + ".tmp"
        shutil.copyfile(avatar_path, tmp_avatar)
        os.replace(tmp_avatar, AVATAR)
    save_atomic(col, "avatar-coluna.jpg", "JPEG", quality=92, optimize=True)
    save_atomic(ban, "avatar-banner.jpg", "JPEG", quality=92, optimize=True)
    for name, im in textos.items():
        save_atomic(im, name, "PNG", optimize=True)
    for name, im in rodapes.items():
        save_atomic(im, name, "PNG", optimize=True)

    print(f"gerar.py: ok; font={FAMILY}; colors=" + " ".join(f"{k}={cores_hex[k]}" for k in cores_hex))
    return 0


if __name__ == "__main__":
    sys.exit(main())
