"""Build the SVG assets of the profile README.

Each file in tools/templates/ is a hand-written SVG with placeholders for the
pixel characters. This script turns the sprite sheets in tools/sprites/ into
vector rectangles and writes the finished files to assets/.

    python tools/build.py

Placeholders
    {{sprite:blob}}     every frame of a character, as <g class="f f0">, <g class="f f1">, ...
                        (the template's CSS cycles through them)
    {{frame:blob:0}}    one frame only, as plain paths
    fit="7.8"           on a <text> or <tspan> with plain text: becomes
                        textLength = characters x 7.8, so monospace lines take
                        the same width whichever font the viewer's system has

The sprites are "Various Creatures" by GrafxKid (CC0), the same sheets
Local Clipboard Translator ships. Vector rectangles instead of embedded PNGs
keep the pixels sharp at any size and need no image decoding in the browser.

Requires Pillow.
"""

from __future__ import annotations

import html
import json
import re
import sys
import xml.dom.minidom
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SPRITES = ROOT / "tools" / "sprites"
TEMPLATES = ROOT / "tools" / "templates"
ASSETS = ROOT / "assets"

PLACEHOLDER = re.compile(r"\{\{(sprite|frame):([a-z_]+)(?::(\d+))?\}\}")
FIT = re.compile(r'(<(text|tspan)\b[^>]*?)\sfit="([\d.]+)"([^>]*>)([^<]*)(?=</\2>)')


def fit_text(match: re.Match) -> str:
    """fit="advance" -> textLength for a line of monospace text."""
    head, _, advance, tail, text = match.groups()
    length = len(html.unescape(text)) * float(advance)
    return f'{head} textLength="{length:.1f}" lengthAdjust="spacing"{tail}{text}'


def load_characters() -> dict[str, dict]:
    entries = json.loads((SPRITES / "characters.json").read_text(encoding="utf-8"))
    return {entry["id"]: entry for entry in entries}


def frame_paths(sheet: Image.Image, left: int, width: int, height: int) -> str:
    """One frame as one <path> per colour, built from merged rectangles."""
    pixels = sheet.load()
    by_colour: dict[str, set[tuple[int, int]]] = {}
    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[left + x, y]
            if a == 0:
                continue
            by_colour.setdefault(f"#{r:02x}{g:02x}{b:02x}", set()).add((x, y))

    out = []
    for colour in sorted(by_colour):
        todo = by_colour[colour]
        parts = []
        while todo:
            y, x = min((y, x) for x, y in todo)
            w = 1
            while (x + w, y) in todo:
                w += 1
            h = 1
            while all((x + i, y + h) in todo for i in range(w)):
                h += 1
            for dy in range(h):
                for dx in range(w):
                    todo.discard((x + dx, y + dy))
            parts.append(f"M{x} {y}h{w}v{h}h-{w}z")
        out.append(f'<path fill="{colour}" d="{"".join(parts)}"/>')
    return "".join(out)


class Sprites:
    def __init__(self) -> None:
        self.characters = load_characters()
        self._frames: dict[str, list[str]] = {}

    def frames(self, name: str) -> list[str]:
        if name not in self._frames:
            meta = self.characters[name]
            sheet = Image.open(SPRITES / f"{name}.png").convert("RGBA")
            w, h = meta["frame_width"], meta["frame_height"]
            self._frames[name] = [
                frame_paths(sheet, i * w, w, h) for i in range(meta["frames"])
            ]
        return self._frames[name]

    def expand(self, match: re.Match) -> str:
        kind, name, index = match.group(1), match.group(2), match.group(3)
        frames = self.frames(name)
        if kind == "frame":
            return frames[int(index or 0)]
        return "".join(
            f'<g class="f f{i}">{paths}</g>' for i, paths in enumerate(frames)
        )


def build() -> int:
    sprites = Sprites()
    ASSETS.mkdir(exist_ok=True)
    failed = 0
    for template in sorted(TEMPLATES.glob("*.svg")):
        svg = PLACEHOLDER.sub(sprites.expand, template.read_text(encoding="utf-8"))
        svg = FIT.sub(fit_text, svg)
        try:
            xml.dom.minidom.parseString(svg.encode("utf-8"))
        except Exception as error:  # a broken template should fail loudly
            print(f"  ! {template.name}: not well-formed XML: {error}")
            failed += 1
            continue
        target = ASSETS / template.name
        target.write_text(svg, encoding="utf-8", newline="\n")
        print(f"  {template.name:28} {len(svg.encode('utf-8')) / 1024:6.1f} kB")

    # an asset whose template is gone would otherwise stay in the repository for ever
    wanted = {template.name for template in TEMPLATES.glob("*.svg")}
    for stale in sorted(ASSETS.glob("*.svg")):
        if stale.name not in wanted:
            stale.unlink()
            print(f"  {stale.name:28} removed (no template)")
    return failed


if __name__ == "__main__":
    sys.exit(1 if build() else 0)
