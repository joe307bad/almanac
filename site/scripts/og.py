# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow>=11", "fonttools[woff]>=4.55"]
# ///
"""Generate Open Graph images for every page into static/og/.

Run from site/ with `mise run og` (or `uv run scripts/og.py`). Reads titles,
descriptions and dates from the content front matter, numbers dev log entries
by date (oldest is #1, as on the home page) and draws each card in the dark
theme at 2400x1260 (2x the usual 1200x630).

Output: og/index.png (home, also used by About), og/<slug>.png for each dev log post.
"""

import io
import re
import tomllib
from datetime import date
from functools import cache
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

SITE = Path(__file__).resolve().parent.parent
OUT = SITE / "static" / "og"

W, H = 2400, 1260
PAD = 160

# Dark-mode palette from styles/main.css.
PAGE = "#2D2327"
INK = "#F3EFF1"
SOFT = "#D9D1D5"
MUTED = "#B0A5AB"
PRIMARY = "#F26DF9"


@cache
def font_bytes(name: str) -> bytes:
    """Decompress a site .woff2 font into TrueType bytes that Pillow can load."""
    font = TTFont(SITE / "static" / "fonts" / name)
    font.flavor = None
    buf = io.BytesIO()
    font.save(buf)
    return buf.getvalue()


def font(name: str, size: int, weight: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(io.BytesIO(font_bytes(name)), size)
    f.set_variation_by_axes([weight])
    return f


def serif(size: int, weight: int = 400) -> ImageFont.FreeTypeFont:
    return font("eb-garamond-wght.woff2", size, weight)


def sans(size: int, weight: int = 400) -> ImageFont.FreeTypeFont:
    return font("source-sans-3-wght.woff2", size, weight)


def front_matter(path: Path) -> dict:
    m = re.match(r"\+\+\+\n(.*?)\n\+\+\+", path.read_text(), re.S)
    return tomllib.loads(m.group(1)) if m else {}


def ordinal(day: int) -> str:
    if 11 <= day % 100 <= 13:
        return f"{day}th"
    return f"{day}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(day % 10, 'th') }"


def wrap(draw: ImageDraw.ImageDraw, text: str, f: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if line and draw.textlength(trial, font=f) > width:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line] if line else lines


def tracked(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, f, fill, tracking: float) -> None:
    """Draw text with extra letter spacing (Pillow has no tracking option)."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + tracking


def zigzag(draw: ImageDraw.ImageDraw, x: int, y: int, width: int, height: int, fill) -> None:
    """The site's zigzag divider, scaled up."""
    step = height * 0.8
    pts, i = [], 0
    while x + i * step <= x + width:
        pts.append((x + i * step, y if i % 2 else y + height))
        i += 1
    draw.line(pts, fill=fill, width=6, joint="curve")


def card(out: Path, title: str, subtitle: str, meta: str | None, site_title: str) -> None:
    img = Image.new("RGB", (W, H), PAGE)
    d = ImageDraw.Draw(img)
    text_w = W - 2 * PAD

    footer_y = H - PAD - 50
    top, bottom = PAD + 30, footer_y - 90  # room for the text block, between the site name and the footer
    meta_font = sans(46, 600)
    sub_font = serif(72)
    sub_lines = wrap(d, subtitle, sub_font, text_w)[:2] if subtitle else []
    sub_lh = int(sub_font.size * 1.3)

    # Title: the largest size whose whole block (meta, title, subtitle) fits.
    for size in (190, 170, 150, 135, 120, 105, 90):
        title_font = serif(size, 700)
        title_lines = wrap(d, title, title_font, text_w)
        title_lh = int(size * 1.08)
        meta_h = 70 + int(size * 0.1) if meta else 0
        block = meta_h + len(title_lines) * title_lh + (40 + len(sub_lines) * sub_lh if sub_lines else 0)
        if block <= bottom - top:
            break

    # Centre the block vertically in the space above the footer.
    y = top + max(0, (bottom - top - block) // 2)

    if meta:
        tracked(d, (PAD, y), meta.upper(), meta_font, PRIMARY, tracking=6)
        y += meta_h
    for line in title_lines:
        d.text((PAD - 4, y), line, font=title_font, fill=INK)
        y += title_lh
    if sub_lines:
        y += 40
        for line in sub_lines:
            d.text((PAD, y), line, font=sub_font, fill=SOFT)
            y += sub_lh

    # Site name top left (skipped when the title already is the site name); zigzag bottom left.
    name_font = serif(64, 700)
    if title != site_title:
        d.text((PAD, PAD - 60), site_title, font=name_font, fill=MUTED)
    zigzag(d, PAD, footer_y + 8, 180, 30, PRIMARY)

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, optimize=True)
    print(f"  {out.relative_to(SITE) if out.is_relative_to(SITE) else out}")


def main() -> None:
    config = tomllib.loads((SITE / "config.toml").read_text())
    site_title, site_desc = config["title"], config.get("description", "")

    card(OUT / "index.png", site_title, site_desc, None, site_title)


    posts = []
    for path in sorted((SITE / "content" / "devlog").glob("*.md")):
        if path.name.startswith("_"):
            continue
        fm = front_matter(path)
        if fm.get("draft"):
            continue
        posts.append((fm["date"], path.stem, fm))
    posts.sort(key=lambda p: p[0])

    for number, (when, slug, fm) in enumerate(posts, start=1):
        when = when if isinstance(when, date) else date.fromisoformat(str(when))
        meta = f"Dev Log #{number}  •  {when.strftime('%b')} {ordinal(when.day)}"
        card(OUT / f"{fm.get('slug', slug)}.png", fm["title"], fm.get("description", ""), meta, site_title)


if __name__ == "__main__":
    main()
