"""The Bandra–Worli Sea Link, at sunset or at night."""

import random
from pathlib import Path

from lettering import number as n

GRAIN = (Path(__file__).parent / "grain.txt").read_text().strip()

SUNSET = {
    "name": "sunset",
    "sky": [(0, "#fff2d4"), (0.36, "#ffe1af"), (0.72, "#ffac78"), (1, "#f57a58")],
    "sea": [(0, "#4a92a0"), (0.38, "#236179"), (1, "#113349")],
    "disc": ("#fffbe4", "#ffdd85"),
    "halo": ("#ffcb86", 0.38),
    "cloud": ("#fff4d9", 0.6),
    "far": ["#ea9170", "#ee9c78", "#e18768"],
    "near": ["#305064", "#28485d", "#3c5060"],
    "shore": ["#102c3b", "#183849"],
    "window": ("#ffcc89", 0.5),
    "stripe": "#d3896d",
    "bridge": "#b2432c",
    "bridge_light": "#cf5d3f",
    "cable": ("#b2432c", 0.8),
    "deck": "#8f3424",
    "lamp": "#fff4d9",
    "ripple": "#a4d3cb",
    "glint": ["#ffe9a8", "#ffd27c", "#ffb46a"],
    "ink": "#102c3b",
    "bird": "#102c3b",
}

NIGHT = {
    "name": "night",
    "sky": [(0, "#0b1430"), (0.42, "#1a2657"), (0.76, "#4b3b78"), (1, "#a8587a")],
    "sea": [(0, "#274a72"), (0.3, "#15304f"), (1, "#081527")],
    "disc": ("#fff6dd", "#ffe2a3"),
    "halo": ("#ffdf9e", 0.12),
    "cloud": ("#8f83c0", 0.28),
    "far": ["#3a3568", "#433b70", "#322f5f"],
    "near": ["#1a2850", "#162246", "#202e58"],
    "shore": ["#0a1429", "#0e1a35"],
    "window": ("#ffcf87", 0.85),
    "stripe": "#ffcf87",
    "bridge": "#8c4a52",
    "bridge_light": "#b2614f",
    "cable": ("#e08f63", 0.55),
    "deck": "#7a3d4a",
    "lamp": "#fff1c9",
    "ripple": "#6f8fc0",
    "glint": ["#ffe3a6", "#ffc981", "#f0a06b"],
    "ink": "#fff3dc",
    "bird": "#0a1429",
}


# Shared by every scene: paper grain, red BEST buses, black-and-yellow taxis.
SHARED = (
    '<pattern id="grain" width="112" height="112" patternUnits="userSpaceOnUse">'
    f'<image href="data:image/png;base64,{GRAIN}" width="112" height="112"/></pattern>'
    '<g id="bus"><rect y="-17" width="34" height="16" rx="2.5" fill="#d74127"/>'
    '<path d="M3 -12.5h28M3 -6.5h28" stroke="#102c3b" stroke-width="2.6"/>'
    '<circle cx="33" cy="-4" r="1.8" fill="#fff4d9"/></g>'
    '<g id="taxi"><path d="M0 -1v-5l4 -1.5 4 -5h11l4.5 5 4.5 1.5v5z" fill="#102c3b"/>'
    '<path d="M8 -11.8h11l1.6 2h-14.2z" fill="#ffbe48"/><circle cx="27" cy="-4" r="1.7" fill="#fff4d9"/></g>'
)


def gradient(name, stops, **attrs):
    extra = "".join(f' {key}="{value}"' for key, value in attrs.items())
    body = "".join(f'<stop offset="{at}" stop-color="{color}"/>' for at, color in stops)
    return f'<linearGradient id="{name}"{extra}>{body}</linearGradient>'


def shape(points, fill):
    return f'<path fill="{fill}" d="M{"L".join(f"{n(x)} {n(y)}" for x, y in points)}Z"/>'


def box(x, y, w, h):
    return f"M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z"


def mirror(points, axis):
    return [(2 * axis - x, y) for x, y in points]


class SeaLink:
    """Draws the scene in layers, so a headline can sit between them."""

    def __init__(self, theme, width, height, deck, water, towers, disc, shore, bridge_from, seed=7, glitter=1.0, quiet=()):
        self.t = theme
        self.id = theme["name"]  # keeps ids apart when day and night share a file
        self.w, self.h = width, height
        self.deck, self.water = deck, water
        self.towers = towers
        self.disc = disc
        self.shore_to = shore
        self.bridge_from = bridge_from
        self.glitter = glitter  # how far down the water the light reaches
        self.quiet = quiet  # boxes around text, kept free of stars and glints
        self.rng = random.Random(seed)

    def defs(self):
        return (
            gradient(f"{self.id}-sky", self.t["sky"], x2=0.72, y2=1)
            + gradient(f"{self.id}-sea", self.t["sea"], x2=0, y2=1)
            + gradient(f"{self.id}-disc", zip((0, 1), self.t["disc"]), x2=0, y2=1)
        )

    def _is_quiet(self, x, y):
        return any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in self.quiet)

    def grain(self, opacity=0.6):
        return f'<rect width="{self.w}" height="{self.h}" fill="url(#grain)" opacity="{opacity}"/>'

    # Sky -----------------------------------------------------------------

    def sky(self):
        x, y, r = self.disc
        halo, strength = self.t["halo"]
        parts = [f'<rect width="{self.w}" height="{self.water + 4}" fill="url(#{self.id}-sky)"/>']
        if self.t["name"] == "night":
            parts.append(self._stars())
        parts.append(f'<circle cx="{x}" cy="{y}" r="{n(r * 1.22)}" fill="{halo}" opacity="{strength}"/>')
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{self.id}-disc)"/>')
        if self.t["name"] == "night":
            craters = [(-0.3, -0.22, 0.2), (0.28, 0.12, 0.26), (-0.18, 0.42, 0.13), (0.2, -0.48, 0.1)]
            parts += [
                f'<circle cx="{n(x + a * r)}" cy="{n(y + b * r)}" r="{n(c * r)}" fill="#e9c988" opacity=".5"/>'
                for a, b, c in craters
            ]
        return "".join(parts)

    def _stars(self):
        """Small filled diamonds. Round-capped dots take far longer to paint."""
        rng = random.Random(21)
        d = ""
        for _ in range(int(self.w * self.water / 9000)):
            x, y, r = rng.uniform(0, self.w), rng.uniform(0, self.water * 0.72), rng.uniform(1.2, 2.1)
            if self._is_quiet(x, y):
                continue
            d += f"M{n(x - r)} {n(y)}l{n(r)} {n(-r)} {n(r)} {n(r)} {n(-r)} {n(r)}z"
        return f'<path d="{d}" fill="#fff3dc" opacity=".6"/>'

    def clouds(self, spots):
        color, strength = self.t["cloud"]
        d = ""
        for x, y, size in spots:
            d += (
                f"M{x} {y}l{n(size * .55)} -4 {n(size * .17)} -6 {n(size * .24)} 1 {n(size * .1)} 6 "
                f"{n(size * .35)} 3z M{n(x + size * .2)} {y + 7}l{n(size * 1.1)} -2 {n(-size * .1)} 3z"
            )
        return f'<path class="cloud" fill="{color}" opacity="{strength}" d="{d}"/>'

    def birds(self, flock):
        wing = "M-15 -6Q-6 -7 0 -1Q6 -10 16 -8Q6 -6 0 4Q-6 -4 -15 -6"
        return (
            f'<g class="birds" fill="{self.t["bird"]}">'
            + "".join(f'<path d="{wing}" transform="translate({x} {y}) scale({s})"/>' for x, y, s in flock)
            + "</g>"
        )

    # City ----------------------------------------------------------------

    def _block(self, x0, x1, low, high, widths, colors, lit):
        """A row of buildings, grouped by colour to keep the file small."""
        walls = {color: "" for color in colors}
        windows = ""
        x = x0
        while x < x1:
            w = self.rng.randint(*widths)
            tall = self.rng.random() ** 2.2
            h = low + (high - low) * tall
            top = self.water - h
            color = self.rng.choice(colors)
            walls[color] += box(x, top, w + 1, h + 4)
            if self.rng.random() < 0.55:
                cap = w * self.rng.uniform(0.4, 0.6)
                walls[color] += box(x + w * 0.2, top - 6, cap, 7)
            if h > 46 and self.rng.random() < lit:
                step = self.rng.choice((8, 9, 10))
                for y in range(int(top) + 8, int(self.water) - 8, step):
                    for column in range(int(x) + 4, int(x + w) - 4, 7):
                        if self.rng.random() < 0.62:
                            windows += f"M{column} {y}h3"
            x += w + self.rng.choice((0, 0, 0, 1, 4))
        color, strength = self.t["window"]
        return "".join(f'<path fill="{c}" d="{d}"/>' for c, d in walls.items() if d) + (
            f'<path d="{windows}" stroke="{color}" stroke-width="3" opacity="{strength}"/>' if windows else ""
        )

    def _highrise(self, x, top, w, color, stripe_width=2.2):
        """One of the striped Worli towers."""
        bottom = self.water + 2
        d = (
            box(x, top, w, bottom - top)
            + box(x + w * 0.12, top - 9, w * 0.76, 10)
            + box(x + w * 0.28, top - 17, w * 0.44, 9)
            + box(x + w * 0.5 - 1, top - 40, 2, 24)
        )
        stripes = "".join(f"M{n(x + w * .2)} {y}h{n(w * .66)}" for y in range(int(top) + 7, int(bottom) - 12, 8))
        return (
            f'<path fill="{color}" d="{d}"/>'
            f'<path d="{stripes}" stroke="{self.t["stripe"]}" stroke-width="{stripe_width}"/>'
        )

    def far_city(self, height=74):
        return self._block(-6, self.w, 18, height, (12, 26), self.t["far"], 0.3)

    def near_city(self, highrises=()):
        parts = [self._block(-8, self.shore_to, 26, 92, (16, 34), self.t["near"], 0.75)]
        parts += [self._highrise(*tower, self.t["near"][1]) for tower in highrises]
        return "".join(parts)

    def shore(self):
        edge = self.shore_to
        row = self._block(-8, edge - 30, 10, 42, (18, 38), self.t["shore"], 0)
        land = (
            f"M0 {self.water - 12}L{edge - 40} {self.water - 8}L{edge + 26} {self.water - 2}"
            f"L{edge + 50} {self.water + 4}H0Z"
        )
        return row + f'<path fill="{self.t["shore"][0]}" d="{land}"/>'

    # Bridge --------------------------------------------------------------

    def _tower(self, cx, top, spread, leg, cables, step):
        t, deck = self.t, self.deck
        height = deck - top
        color, strength = t["cable"]
        d = ""
        for i in range(cables):
            mast = top + height * 0.05 + i * height * 0.0165
            reach = spread + leg + step * (cables - i)
            d += f"M{cx - 3} {n(mast)}L{n(cx - reach)} {deck}M{cx + 3} {n(mast)}L{n(cx + reach)} {deck}"
        parts = [f'<path d="{d}" stroke="{color}" stroke-width="{n(max(1.3, leg * .085))}" opacity="{strength}"/>']

        foot = self.water + 2
        upper = [(cx - 1, top), (cx - leg * 0.5, top), (cx - spread - leg * 0.55, deck + 4), (cx - spread + leg * 0.45, deck + 4)]
        lower = [(cx - spread - leg * 0.55, deck), (cx - leg * 0.62, foot), (cx + 1, foot), (cx - spread + leg * 0.45, deck)]
        head = [
            (cx - leg * 0.42, top + height * 0.12), (cx + leg * 0.42, top + height * 0.12),
            (cx + leg * 0.82, top + height * 0.215), (cx - leg * 0.82, top + height * 0.215),
        ]
        parts.append(shape(upper, t["bridge_light"]))
        parts.append(shape(lower, t["bridge_light"]))
        parts.append(shape(mirror(upper, cx), t["bridge"]))
        parts.append(shape(mirror(lower, cx), t["bridge"]))
        parts.append(shape(head, t["bridge"]))
        parts.append(f'<path fill="{t["deck"]}" d="{box(cx - leg * 1.5, foot - 8, leg * 3, 9)}{box(cx - leg * 1.9, foot - 2, leg * 3.8, 6)}"/>')
        parts.append(f'<circle cx="{cx}" cy="{top - 4}" r="{n(max(3, leg * .22))}" fill="#ff4929"/>')
        return "".join(parts)

    def _traffic(self, span, gap, seed):
        rng = random.Random(seed)
        out, x = "", 0
        while x < span:
            kind = "bus" if rng.random() < 0.3 else "taxi"
            out += f'<use href="#{kind}" x="{x}" y="0"/>'
            x += rng.randint(*gap)
        return out, x

    def bridge(self):
        t, deck, start = self.t, self.deck, self.bridge_from
        parts = []

        piers = ""
        centres = [cx for cx, *_ in self.towers]
        for x in range(start + 34, self.w + 40, 92):
            if all(abs(x - cx) > 46 for cx in centres):
                piers += (
                    f"M{x - 10} {deck + 8}h20l-5 11v{self.water - deck - 20}h-10v{-(self.water - deck - 20)}z"
                    f"{box(x - 13, self.water - 4, 26, 6)}"
                )
        parts.append(f'<path fill="{t["deck"]}" d="{piers}"/>')
        parts += [self._tower(*tower) for tower in self.towers]

        lamps = "".join(f"M{x} {deck}v-22l5 -3h5" for x in range(start + 20, self.w, 64))
        bulbs = "".join(f"M{x + 9} {deck - 25}h7" for x in range(start + 20, self.w, 64))
        parts.append(f'<path d="{lamps}" fill="none" stroke="{t["deck"]}" stroke-width="2"/>')
        parts.append(f'<path d="{bulbs}" stroke="{t["lamp"]}" stroke-width="2.600"/>')

        # Two copies of the same queue, so the loop has no seam.
        cars, loop = self._traffic(self.w - start + 120, (62, 150), 4)
        queue = f'<g id="{self.id}-queue">{cars}</g><use href="#{self.id}-queue" x="{-loop}"/>'
        parts.append(
            f'<clipPath id="{self.id}-road"><rect x="{start}" y="{deck - 24}" width="{self.w - start}" height="26"/></clipPath>'
            f'<g clip-path="url(#{self.id}-road)"><g transform="translate({start} {deck})">'
            f'<g class="cars" style="--loop:{loop}px">{queue}</g></g></g>'
        )
        parts.append(f'<rect x="{start}" y="{deck}" width="{self.w - start}" height="11" fill="{t["deck"]}"/>')
        parts.append(f'<path d="M{start} {deck + 2}H{self.w}" stroke="{t["bridge_light"]}" stroke-width="2"/>')
        return "".join(parts)

    # Water ---------------------------------------------------------------

    def sea(self, density=1.0):
        rng, t = self.rng, self.t
        depth = self.h - self.water
        parts = [f'<rect y="{self.water}" width="{self.w}" height="{depth}" fill="url(#{self.id}-sea)"/>']

        for strength, width in ((0.2, 1.6), (0.32, 2.2), (0.16, 3)):
            d = ""
            for _ in range(int(self.w * depth / 7200 * density)):
                y = self.water + 8 + (depth - 14) * rng.random()
                d += f"M{rng.randint(0, self.w)} {n(y)}h{rng.randint(8, 52)}"
            parts.append(f'<path d="{d}" stroke="{t["ripple"]}" stroke-width="{width}" opacity="{strength}"/>')

        # Reflected light, in three groups that shimmer out of step.
        for index, color in enumerate(t["glint"]):
            parts.append(
                f'<path class="glint" style="animation-delay:-{index * 1.2}s" d="{self._glitter(index, density)}" '
                f'stroke="{color}" stroke-width="{2.2 + index * .5}" opacity=".85"/>'
            )

        reflections = ""
        for cx, *_ in self.towers:
            for i, width in enumerate((64, 50, 36, 40, 22)):
                reflections += f"M{n(cx - width / 2 + (i % 2) * 5)} {self.water + 9 + i * 7}h{width}"
        parts.append(f'<path d="{reflections}" stroke="{t["deck"]}" stroke-width="3" opacity=".75"/>')
        return "".join(parts)

    def _glitter(self, index, density):
        """Sun or moon falls in one column. On the lit bridge, each lamp drops its own."""
        rng, depth, d = self.rng, self.h - self.water, ""
        if self.towers and self.t["name"] == "night":
            for x in list(range(self.bridge_from + 29, self.w, 64))[index::3]:
                for step in range(5):
                    length = rng.randint(6, 26 - step * 3)
                    d += f"M{n(x - length / 2 + rng.uniform(-3, 3))} {self.water + 8 + step * 11}h{length}"
            return d
        x, _, r = self.disc
        r = max(r, 96)
        for _ in range(int(58 * density * self.glitter)):
            down = rng.random()
            length = rng.randint(14, 46)
            spread = r * (0.95 - 0.5 * down)
            left, y = x + rng.gauss(0, 0.45) * spread - length / 2, self.water + 5 + down * (depth - 12) * self.glitter
            if not self._is_quiet(left, y):
                d += f"M{n(left)} {n(y)}h{length}"
        return d

    def boat(self, x, y, scale=1.0, travel=(-400, 900)):
        t = self.t
        hull = t["shore"][0]
        return (
            f'<g class="boat" style="--from:{travel[0]}px;--to:{travel[1]}px"><g class="bob">'
            f'<g transform="translate({x} {y}) scale({scale})">'
            f'<path fill="{t["ripple"]}" opacity=".8" d="M-26 -3H71L52 0H-18ZM-47 2H20L-31 4Z"/>'
            f'<path fill="{hull}" d="M0 -12L25 -8H68L79 -14 69 -1H9ZM16 -8v-15h24l8 15Z"/>'
            '<path fill="#ed6e47" d="M14 -23h29v3h-29z"/><path fill="#fff4d9" d="M20 -18h6v6h-6zM30 -18h7v6h-7z"/>'
            f'<path d="M46 -10v-39M46 -42L9 -9M46 -39L68 -9" stroke="{hull}" stroke-width="1.5" fill="none"/>'
            '<path fill="#f35231" d="M46 -49l-20 4 20 3Z"/><path d="M10 -4h51" stroke="#fc8c59" stroke-width="2"/>'
            "</g></g></g>"
        )
