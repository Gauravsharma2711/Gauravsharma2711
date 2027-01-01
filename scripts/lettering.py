"""Turns text into SVG outlines.

GitHub won't load fonts inside a README image, so every word in the artwork is
drawn as a path. The fonts are open source (SIL OFL) and are downloaded once,
at a pinned version, into scripts/.fonts.
"""

import io
import tarfile
import urllib.request
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

CACHE = Path(__file__).parent / ".fonts"
VERSION = "6.0.2"
FILES = {
    "mona": ("mona-sans", "mona-sans-latin-wdth-normal.woff2"),
    "jakarta": ("plus-jakarta-sans", "plus-jakarta-sans-latin-wght-normal.woff2"),
}


class Line(NamedTuple):
    d: str  # path data
    x0: float  # left edge
    x1: float  # right edge


def _font_path(name):
    package, filename = FILES[name]
    target = CACHE / f"{name}-{VERSION}.ttf"
    if not target.exists():
        url = (
            f"https://registry.npmjs.org/@fontsource-variable/{package}"
            f"/-/{package}-{VERSION}.tgz"
        )
        with urllib.request.urlopen(url) as response:
            archive = tarfile.open(fileobj=io.BytesIO(response.read()))
        font = TTFont(archive.extractfile(f"package/files/{filename}"))
        font.flavor = None  # HarfBuzz reads TTF, not WOFF2
        CACHE.mkdir(exist_ok=True)
        font.save(target)
    return target


@lru_cache
def _font(name, wght, wdth):
    face = hb.Face(hb.Blob.from_file_path(str(_font_path(name))))
    font = hb.Font(face)
    font.set_variations({"wght": wght, "wdth": wdth})
    return font, face.upem


def number(value):
    text = f"{value:.1f}"
    return text[:-2] if text.endswith(".0") else text


def line(text, x, y, size, face="mona", wght=800, wdth=100, tracking=-0.05, space=0, anchor="start", kern=True):
    """Outline one line of text with its baseline at y.

    Tracking and space (extra room between words) are in ems.
    """
    font, upem = _font(face, wght, wdth)
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(font, buffer, {"kern": kern, "liga": False, "clig": False})

    scale = size / upem
    advances = [
        position.x_advance * scale + (tracking + (space if text[info.cluster] == " " else 0)) * size
        for info, position in zip(buffer.glyph_infos, buffer.glyph_positions)
    ]
    width = sum(advances) - tracking * size
    left = x - {"start": 0, "middle": width / 2, "end": width}[anchor]

    pen = SVGPathPen(None, ntos=number)
    cursor = left
    for info, position, advance in zip(buffer.glyph_infos, buffer.glyph_positions, advances):
        origin = (cursor + position.x_offset * scale, y - position.y_offset * scale)
        font.draw_glyph_with_pen(info.codepoint, TransformPen(pen, (scale, 0, 0, -scale, *origin)))
        cursor += advance
    return Line(pen.getCommands(), left, left + width)


def measure(text, size, **style):
    run = line(text, 0, 0, size, **style)
    return run.x1 - run.x0


def fit(rows, width, largest, **style):
    """The biggest size, up to a limit, at which every row fits the width."""
    return min([largest] + [width / measure(row, 1, **style) for row in rows])
