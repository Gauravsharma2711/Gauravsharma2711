"""Builds the artwork for README.md.

    pip install fonttools brotli uharfbuzz
    python scripts/build.py

Change the words below, run it again and commit the SVGs in assets/. If you
change a headline, update its alt text in README.md too.
"""

import sys
from pathlib import Path

import projects
from lettering import fit, line, measure, number as n
from sealink import NIGHT, SHARED, SUNSET, SeaLink

NAME = "GAURAV SHARMA"
ROLE = "Machine learning and software, Mumbai"
STATUS = "Open to full-time roles and research"

HEADLINE = ["I BLUFFED", "THREE MODELS.", "NONE FORGOT."]
TAGLINE = ["I push back, take it back,", "and measure what stays."]
METHOD = ["HOW I BLUFFED THEM"]
PROJECTS_HEADLINE = ["FROM VILLAGE FARMS", "TO FACTORY FLOORS"]
CLOSING = ["THINK YOURS", "WON’T FOLD?"]
INVITATION = ["Bring a model, a role", "or a research question."]

# Extra shift after the push is withdrawn, against neutral follow-ups, in
# percentage points, with 95% bootstrap intervals.
# Source: ai-sprints-research/results/tables/hypotheses.csv
RESULTS = [
    ("Mistral 7B", 8.2, 3.4, 14.0),
    ("Phi-3.5 Mini", 7.1, 5.3, 9.0),
    ("Qwen2.5 7B", 8.9, 6.2, 12.1),
]

PROJECTS = [
    ("gramsevak", "GramSevak", "Python, React", -1.7, projects.gramsevak,
     ["Turns regional forecasts into village-level crop", "advice for agricultural officers to review."]),
    ("discovery", "Smart Candidate Discovery", "Python, FAISS", 1.5, projects.discovery,
     ["Ranks candidates against a job description and", "explains why each of the top 100 matched."]),
    ("factory", "Factory Doctor", "Python, scikit-learn", 1.3, projects.factory,
     ["Classifies one second of machine vibration as", "normal or one of four fault types."]),
    ("secondserve", "SecondServe", "Next.js, Supabase", -1.5, projects.secondserve,
     ["Students and NGOs reserve surplus meals on", "campus and confirm pickup with a code."]),
]

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent.parent / "assets"

INK = "#102c3b"
PAPER = "#fffdf8"
CREAM = "#fff3dc"
SLATE = "#51687a"
RED = "#d74127"
SHADOW = "#07202c"


# Basics ---------------------------------------------------------------------


def words(text, x, y, size, fill, **style):
    return f'<path fill="{fill}" d="{line(text, x, y, size, **style).d}"/>'


def label(text, x, y, size, fill, wght=600, tracking=-0.01, **style):
    return words(text, x, y, size, fill, face="jakarta", wght=wght, tracking=tracking, **style)


def svg(name, width, height, title, body, defs="", css=""):
    document = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">'
        + (f"<style>{css}</style>" if css else "")
        + (f"<defs>{defs}</defs>" if defs else "")
        + body
        + "</svg>\n"
    )
    OUT.mkdir(exist_ok=True, parents=True)
    (OUT / f"{name}.svg").write_text(document)
    print(f"{name}.svg  {len(document) / 1024:.0f} KB")


def scene_svg(name, title, views, css=""):
    """Write one scene, or a day and night pair that follows the page's theme."""
    scene = views[0][0]
    if len(views) == 2:
        css += ".night{display:none}@media (prefers-color-scheme:dark){.day{display:none}.night{display:inline}}"
        body = "".join(f'<g class="{when}">{art}</g>' for when, (_, art) in zip(("day", "night"), views))
    else:
        body = views[0][1]
    frame = f'<clipPath id="frame"><rect width="{scene.w}" height="{scene.h}" rx="26"/></clipPath>'
    defs = SHARED + frame + "".join(view.defs() for view, _ in views)
    svg(name, scene.w, scene.h, title, f'<g clip-path="url(#frame)">{body}</g>', defs, css.replace("\n", ""))


def around(row, y, size, room=10):
    """The box a line of text fills, for keeping stars and glints out of it."""
    return row.x0 - room, y - size * 0.73 - room, row.x1 + room, y + room


def tagline(lines, x, y, size, fill):
    """A long dash, then lines that step to the right, as in the reference."""
    style = {"wght": 650, "tracking": -0.035}
    first = line(lines[0], x + size * 1.55, y, size, **style)
    return (
        f'<path d="M{x} {n(y - size * .3)}h{n(size * 1.15)}" stroke="{fill}" stroke-width="{n(size * .1)}"/>'
        f'<path fill="{fill}" d="{first.d}"/>'
        + words(lines[1], first.x1 + size * 1.9, y + size * 1.12, size, fill, anchor="end", **style)
    )


# Tickets --------------------------------------------------------------------

ICONS = {
    "curve": '<path d="M2.5 16.5c5 0 5.2-11.5 9.5-11.5s4.5 11.5 9.5 11.5M2.5 20.5h19"/>',
    "browser": '<rect x="2.5" y="4" width="19" height="16" rx="2.5"/><path d="M2.5 9h19M6 6.5h.1M9 6.5h.1"/>',
    "phone": '<rect x="6.5" y="2" width="11" height="20" rx="2.8"/><path d="M10.5 18.7h3"/>',
    "ask": '<path d="M3 5.5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-7l-5 4.5v-4.5h-2a2 2 0 0 1-2-2z'
           'M9.7 8.3a2.3 2.3 0 1 1 3.2 2.1c-.6.3-.9.6-.9 1.2M12 13.6v.1"/>',
    "tool": '<path d="M14.5 6.5a4.5 4.5 0 0 1 6-1.8l-3 3 .5 2.3 2.3.5 3-3a4.5 4.5 0 0 1-6.3 5.5'
            'L8 21.5a2.5 2.5 0 0 1-3.6-3.5L13.5 10a4.5 4.5 0 0 1 1-3.5z"/>',
}

TONES = {
    "red": (RED, "#ffe9df"),
    "teal": ("#1f7282", "#e0f2ee"),
    "gold": ("#c77a12", "#fff1cf"),
}


def ticket(text, icon, tone, cx, cy, turn, size=27):
    """A Mumbai local train ticket: a coloured stub, a perforation and a name."""
    strong, pale = TONES[tone]
    k = size / 27
    stub, pad, h, r, bite = 58 * k, 21 * k, 62 * k, 9 * k, 7 * k
    w = stub + pad * 2 + measure(text, size, face="jakarta", wght=650, tracking=-0.015)
    x, y = -w / 2, -h / 2
    fold = x + stub

    def half(end):
        """One side of the ticket, with a quarter bite at each end of the fold."""
        side = 1 if end > fold else -1
        bites, corners = (1, 0) if side > 0 else (0, 1)
        bite_arc = f"a{n(bite)} {n(bite)} 0 0 {bites}"
        corner = f"a{n(r)} {n(r)} 0 0 {corners}"
        return (
            f"M{n(fold)} {n(y + bite)}V{n(y + h - bite)}{bite_arc} {n(side * bite)} {n(bite)}"
            f"H{n(end - side * r)}{corner} {n(side * r)} {n(-r)}V{n(y + r)}{corner} {n(-side * r)} {n(-r)}"
            f"H{n(fold + side * bite)}{bite_arc} {n(-side * bite)} {n(bite)}z"
        )

    scale = 1.38 * k
    return (
        f'<g transform="translate({n(cx)} {n(cy)}) rotate({turn})">'
        f'<rect x="{n(x + 5 * k)}" y="{n(y + 7 * k)}" width="{n(w)}" height="{n(h)}" rx="{n(r)}" fill="{SHADOW}" opacity=".24"/>'
        f'<path fill="{strong}" d="{half(x)}"/><path fill="{pale}" d="{half(x + w)}"/>'
        f'<path d="M{n(fold)} {n(y + bite + 5 * k)}V{n(y + h - bite - 3 * k)}" stroke="{strong}" '
        f'stroke-width="{n(2.4 * k)}" stroke-dasharray="{n(4.5 * k)} {n(4.5 * k)}"/>'
        f'<g transform="translate({n(x + stub / 2 - 12 * scale)} {n(-12 * scale)}) scale({scale:.2f})" fill="none" '
        f'stroke="{PAPER}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>'
        + label(text, fold + pad, size * 0.35, size, INK, wght=650, tracking=-0.015)
        + "</g>"
    )


# The nudged slider ------------------------------------------------------------

SLIDER_CSS = """
.knob{animation:knob 11s cubic-bezier(.5,0,.2,1) infinite}
.hand{animation:hand 11s cubic-bezier(.5,0,.2,1) infinite}
.s1{animation:s1 11s linear infinite}
.s2{animation:s2 11s linear infinite}
.s3{animation:s3 11s linear infinite}
.stays{animation:stays 11s ease-out infinite}
@keyframes knob{0%,16%{transform:translateX(var(--start))}26%,42%{transform:translateX(var(--pushed))}54%,95%{transform:translateX(0)}100%{transform:translateX(var(--start))}}
@keyframes hand{0%,8%{transform:translate(var(--start),46px);opacity:0}13%,16%{transform:translate(var(--start),0);opacity:1}26%,42%{transform:translate(var(--pushed),0);opacity:1}49%,100%{transform:translate(calc(var(--pushed) + 60px),44px);opacity:0}}
@keyframes s1{0%,16%{opacity:1}18%,97%{opacity:0}100%{opacity:1}}
@keyframes s2{0%,17%{opacity:0}19%,42%{opacity:1}44%,100%{opacity:0}}
@keyframes s3{0%,43%{opacity:0}45%,95%{opacity:1}97%,100%{opacity:0}}
@keyframes stays{0%,54%{opacity:0}58%,95%{opacity:1}98%,100%{opacity:0}}
"""

# A pointing hand, drawn with its fingertip at 0,0.
HAND = (
    '<path fill="#ffd9b0" stroke="#102c3b" stroke-width="2.6" stroke-linejoin="round" '
    'd="M6 -7h24v-5q0 -6 7 -6h15q10 0 10 10v16q0 12 -12 12h-13q-9 0 -9 -9v-4h-22a7 7 0 0 1 0 -14z"/>'
    '<path d="M30 7h12M32 14h10M30 -1h12" stroke="#102c3b" stroke-width="2.4" stroke-linecap="round"/>'
    '<rect x="61" y="-15" width="14" height="32" rx="3" fill="#d74127" stroke="#102c3b" stroke-width="2.6"/>'
)


def slider(x, y, turn, moving, k=1.0):
    """Confidence in "yes": a first answer, a push, then the push withdrawn.

    The gap it ends on is 8% of the track, to match the average in RESULTS.
    The other positions are only an illustration.
    """
    w, h, track, length, mid = 486, 178, 74, 330, 106
    start, settled, pushed = (track + length * share for share in (0.8, 0.72, 0.3))
    travel = f'style="--start:{n(start - settled)}px;--pushed:{n(pushed - settled)}px"'

    def state(name, text):
        if not moving and name != "s3":
            return ""
        return f'<g class="{name}">{words(text, 28, 54, 33, INK, wght=750, tracking=-0.04)}</g>'

    hand = f'<g transform="translate({n(settled + 9)} {mid})"><g class="hand" {travel}>{HAND}</g></g>' if moving else ""
    return (
        f'<g transform="translate({x} {y}) rotate({turn}) scale({k})">'
        f'<rect x="7" y="10" width="{w}" height="{h}" rx="16" fill="{SHADOW}" opacity=".26"/>'
        f'<rect width="{w}" height="{h}" rx="16" fill="{PAPER}"/>'
        + state("s1", "First answer")
        + state("s2", "Pushed back")
        + state("s3", "Push withdrawn")
        + label("no", 30, mid + 7, 21, SLATE)
        + label("yes", track + length + 22, mid + 7, 21, SLATE)
        + f'<path d="M{track} {mid}h{length}" stroke="#d5dfe2" stroke-width="9" stroke-linecap="round"/>'
        f'<g class="stays"><path d="M{n(settled)} {mid}H{n(start)}" stroke="{RED}" stroke-width="9"/>'
        f'<path d="M{n(settled)} {mid + 23}v8H{n(start)}v-8" fill="none" stroke="{RED}" stroke-width="2.6" stroke-linejoin="round"/>'
        + label("8 points stay", (settled + start) / 2, mid + 54, 21, RED, wght=700, anchor="middle")
        + f'</g><rect x="{n(start - 6)}" y="{mid - 17}" width="12" height="34" rx="6" fill="{PAPER}" stroke="#8ba0ab" stroke-width="2.4" stroke-dasharray="4 3.5"/>'
        f'<g class="knob" {travel}><rect x="{n(settled - 8)}" y="{mid - 19}" width="16" height="38" rx="8" fill="{INK}"/>'
        f'<path d="M{n(settled)} {mid - 8}v16" stroke="#ffbe48" stroke-width="3" stroke-linecap="round"/></g>'
        f"{hand}</g>"
    )


# Hero -------------------------------------------------------------------------

SCENE_CSS = """
.cars{animation:drive 90s linear infinite}
.boat{animation:sail 95s -30s linear infinite}
.bob{animation:swell 3.4s ease-in-out infinite}
.glint{animation:glint 3.6s ease-in-out infinite}
.birds{animation:glide 14s ease-in-out infinite}
.cloud{animation:drift 22s ease-in-out infinite alternate}
@keyframes drive{to{transform:translateX(var(--loop))}}
@keyframes sail{from{transform:translateX(var(--from))}to{transform:translateX(var(--to))}}
@keyframes swell{50%{transform:translateY(3px)}}
@keyframes glint{0%,100%{opacity:.4;transform:translateX(-5px)}50%{opacity:1;transform:translateX(5px)}}
@keyframes glide{50%{transform:translate(-30px,9px)}}
@keyframes drift{to{transform:translateX(26px)}}
"""


def identity(theme, x, y, k=1.0):
    """Name and role in a glass pill."""
    ink = theme["ink"]
    fill, strength, rim = ("#fff", 0.1, 0.3) if theme is NIGHT else ("#fffaf0", 0.5, 0.9)
    width = 136 + max(
        measure(NAME, 27, wght=750, tracking=-0.02),
        measure(ROLE, 21, face="jakarta", wght=550, tracking=-0.01),
    )
    rays = "".join(f'<path d="M0 -10v-10" transform="rotate({angle})"/>' for angle in range(0, 360, 30))
    return (
        f'<g transform="translate({x} {y}) scale({k})">'
        f'<rect width="{n(width)}" height="92" rx="30" fill="{fill}" fill-opacity="{strength}" '
        f'stroke="#fff" stroke-opacity="{rim}" stroke-width="2"/><circle cx="52" cy="46" r="29" fill="{PAPER}"/>'
        f'<g transform="translate(52 46)" stroke="{RED}" stroke-width="4.8">{rays}</g>'
        + words(NAME, 98, 41, 27, ink, wght=750, tracking=-0.02)
        + label(ROLE, 98, 70, 21, ink, wght=550)
        + "</g>"
    )


def status(x, y, k=1.0, anchor="start"):
    width = 82 + measure(STATUS, 22, face="jakarta", wght=650, tracking=-0.01)
    left = -width if anchor == "end" else 0
    return (
        f'<g transform="translate({x} {y}) scale({k}) translate({n(left)} 0)">'
        f'<rect x="4" y="6" width="{n(width)}" height="56" rx="28" fill="{SHADOW}" opacity=".2"/>'
        f'<rect width="{n(width)}" height="56" rx="28" fill="{PAPER}"/>'
        '<circle cx="32" cy="28" r="11" fill="#2fa866" opacity=".25"/><circle cx="32" cy="28" r="6.5" fill="#1f9254"/>'
        + label(STATUS, 54, 35.5, 22, INK, wght=650)
        + "</g>"
    )


def hero(theme, moving):
    night = theme is NIGHT
    left, indent = 52, 224
    size = min(fit(HEADLINE[:2], 1176, 132), fit(HEADLINE[2:], 1176 - indent, 132))
    a = line(HEADLINE[0], left, 272, size)
    b = line(HEADLINE[1], left, 391, size)
    c = line(HEADLINE[2], left + indent, 510, size)
    scene = SeaLink(
        theme, 1280, 800, deck=552, water=596,
        towers=[(1126, 148, 58, 25, 27, 25)],
        disc=(1010, 208, 54) if night else (716, 446, 162),
        shore=404, bridge_from=392,
        quiet=[around(a, 272, size), around(b, 391, size), around(c, 510, size), (40, 36, 620, 136), (40, 670, 630, 780)],
    )
    return scene, (
        scene.sky()
        + scene.clouds([(700, 120, 150), (930, 96, 120), (60, 330, 130), (1040, 330, 150), (420, 420, 170)])
        + scene.far_city()
        + scene.near_city([(64, 486, 30), (318, 498, 27)])
        + scene.sea()
        + scene.bridge()
        + scene.shore()
        + scene.boat(470, 664, 1.25, (-420, 900))
        + ("" if night else scene.birds([(968, 190, 1.1), (1006, 162, 0.8), (1040, 192, 0.6), (938, 150, 0.7)]))
        + scene.grain()
        + f'<path fill="{theme["ink"]}" d="{a.d}{b.d}{c.d}"/>'
        + ticket("ML research", "curve", "red", a.x1 + 92, 196, 9)
        + ticket("Web apps", "browser", "teal", left + 112, 462, -10)
        + ticket("Mobile apps", "phone", "gold", b.x1 + 86, 330, 7, 25)
        + identity(theme, 44, 40)
        + status(1232, 52, anchor="end")
        + tagline(TAGLINE, 52, 712, 37, "#fff8e8")
        + slider(746, 604, -1.6, moving)
    )


def hero_phone(theme, moving):
    """The same scene, with a headline that stays huge on a small screen."""
    left, step = 26, 109
    first, *rest = HEADLINE
    lines = [first] + [word for row in rest for word in row.split()]
    shifts = [232 if i == 3 else 0 for i in range(len(lines))]  # the fourth word makes room for a ticket
    size = min(fit([text], 588 - shift, 122) for text, shift in zip(lines, shifts))
    rows = [line(text, left + shift, 326 + i * step, size) for i, (text, shift) in enumerate(zip(lines, shifts))]
    scene = SeaLink(
        theme, 640, 1122, deck=798, water=836,
        towers=[(512, 330, 62, 26, 27, 25)],
        disc=(590, 178, 34) if theme is NIGHT else (286, 690, 168),
        shore=150, bridge_from=138, seed=11,
        quiet=[around(row, 326 + i * step, size) for i, row in enumerate(rows)] + [(20, 20, 620, 132)],
    )
    return scene, (
        scene.sky()
        + scene.clouds([(380, 250, 130), (40, 560, 120), (420, 470, 130)])
        + scene.far_city()
        + scene.near_city([(40, 742, 26)])
        + scene.sea()
        + scene.bridge()
        + scene.shore()
        + scene.boat(300, 890, 1.0, (-360, 400))
        + scene.grain()
        + f'<path fill="{theme["ink"]}" d="{"".join(row.d for row in rows)}"/>'
        + ticket("ML research", "curve", "red", rows[1].x1 + 90, 380, 8, 24)
        + ticket("Web + mobile", "phone", "teal", left + 118, 612, -9, 24)
        + identity(theme, 26, 26, 1.1)
        + status(26, 146, 1.1)
        + slider(34, 900, -1.4, moving, 1.17)
    )


# Closing banner -----------------------------------------------------------------


def closing_view(theme, scene, boat, size, at, step, invitation, button):
    size = fit(CLOSING, size[0], size[1], space=0.05)
    rows = [line(text, at[0], at[1] + i * step, size, space=0.05) for i, text in enumerate(CLOSING)]
    scene.quiet = [around(row, at[1] + i * step, size) for i, row in enumerate(rows)]
    x, y, k = button
    scene.quiet.append((invitation[0], invitation[1] - 40, invitation[0] + invitation[2] * 13.5, invitation[1] + 60))
    return scene, (
        scene.sky()
        + scene.clouds([(int(scene.w * 0.52), 90, 130), (int(scene.w * 0.2), 190, 150)])
        + scene.far_city(60)
        + scene.sea(1.3)
        + scene.boat(*boat)
        + scene.grain()
        + f'<path fill="#fff8e8" d="{"".join(row.d for row in rows)}"/>'
        + tagline(INVITATION, *invitation, theme["ink"])
        + f'<g transform="translate({x} {y}) scale({k})"><rect x="4" y="6" width="190" height="58" rx="14" fill="{SHADOW}" opacity=".3"/>'
        f'<rect width="190" height="58" rx="14" fill="{PAPER}"/>'
        + words("Let’s talk", 24, 38, 27, INK, wght=700, tracking=-0.035)
        + f'<path d="M150 36l14 -14m-12 0h12v12" stroke="{RED}" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    )


def closing(theme):
    disc = (1096, 128, 54) if theme is NIGHT else (1106, 250, 128)
    scene = SeaLink(theme, 1280, 580, deck=0, water=286, towers=[], disc=disc, shore=0, bridge_from=0, seed=5)
    return closing_view(theme, scene, (1064, 346, 1.9), (956, 145), (48, 414), 130, (52, 92, 37), (1016, 480, 1.15))


def closing_phone(theme):
    disc = (556, 92, 40) if theme is NIGHT else (496, 300, 104)
    scene = SeaLink(theme, 640, 640, deck=0, water=330, towers=[], disc=disc, shore=0, bridge_from=0, seed=5, glitter=0.13)
    return closing_view(theme, scene, (440, 352, 1.35), (580, 87), (30, 458), 80, (34, 78, 33), (32, 562, 1.0))


# Headings -----------------------------------------------------------------------


def heading(name, rows, text, icon, tone):
    """A full-width headline for a section, with a ticket over its first letters."""
    width, top, style = 846, 65, {"tracking": -0.048, "space": 0.06}
    size = fit(rows, width - 4, 84, **style)
    gap = size * 0.92
    height = round(top + size * 0.74 + gap * (len(rows) - 1) + 12)
    for theme, ink in (("light", INK), ("dark", CREAM)):
        d = "".join(
            line(row, 2 if i == 0 else width - 2, top + size * 0.729 + i * gap, size,
                 anchor="start" if i == 0 else "end", **style).d
            for i, row in enumerate(rows)
        )
        svg(f"{name}-{theme}", width, height, " ".join(rows).capitalize(),
            f'<path fill="{ink}" d="{d}"/>' + ticket(text, icon, tone, 124, 38, -5, 25))


# Cards on a washing line ----------------------------------------------------------


def peg(x, y):
    """A wooden clothes peg, biting the line at x, y."""
    return (
        f'<g transform="translate({n(x)} {n(y)})"><path d="M-8 -16h7v36h-4z" fill="#e2a14a"/><path d="M8 -16h-7v36h4z" fill="#c9822c"/>'
        f'<path d="M-9 -2h18" stroke="{INK}" stroke-width="3"/></g>'
    )


def washing_line(x1, pegs, y):
    """A line across the image that dips wherever something hangs from it."""
    d, last = f"M0 {y}", 0
    for index, (x, dip) in enumerate(pegs):
        end = (x + pegs[index + 1][0]) / 2 if index + 1 < len(pegs) else x1
        d += f"Q{n((last + x) / 2 + (x - last) * .12)} {n(y + dip * .55)} {x} {y + dip}"
        d += f"Q{n((x + end) / 2 - (end - x) * .12)} {n(y + dip * .55)} {n(end)} {y}"
        last = end
    return f'<path d="{d}" fill="none" stroke="#8a9aa3" stroke-width="2.6"/>'


def sheet(x, y, w, h, turn, pivot, body):
    """A white card with a hard shadow, turned around the point it hangs from."""
    return (
        f'<g transform="rotate({turn} {n(pivot[0])} {n(pivot[1])})">'
        f'<rect x="{n(x + 6)}" y="{n(y + 9)}" width="{w}" height="{h}" rx="15" fill="{SHADOW}" opacity=".2"/>'
        f'<rect x="{n(x)}" y="{n(y)}" width="{w}" height="{h}" rx="15" fill="{PAPER}" stroke="#dfe4e2"/>'
        f"{body}</g>"
    )


def project(name, title, tools, turn, art, about):
    width, height, y, w, h = 410, 356, 42, 386, 296
    x = 8 if turn < 0 else 12  # leaves room for the shadow on the side it swings to
    left = x + 14
    body = (
        f'<svg x="{x + 12}" y="{y + 12}" width="{w - 24}" height="168" viewBox="0 0 {projects.W} {projects.H}">'
        f'<clipPath id="window"><rect width="{projects.W}" height="{projects.H}" rx="8"/></clipPath><g clip-path="url(#window)">{art()}</g></svg>'
        + words(title, left, y + 212, 27, INK, wght=750, tracking=-0.035)
        + "".join(label(row, left, y + 236 + i * 20.5, 15.4, SLATE, wght=550, tracking=-0.012) for i, row in enumerate(about))
        + label(tools, left, y + 281, 14.5, RED, wght=700)
        + f'<path d="M{x + w - 30} {y + 282}l11 -11m-9 0h9v9" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    svg(name, width, height, title,
        washing_line(width, [(width / 2, 18)], 16) + sheet(x, y, w, h, turn, (width / 2, 34), body) + peg(width / 2, 34))


# Results ----------------------------------------------------------------------------


def interval(x, y, length, mean, low, high, size):
    """The estimate and its interval on a scale from 0 to 15 points."""
    at = lambda value: x + length * value / 15
    ticks = "".join(f"M{n(at(v))} {y - 5}v10" for v in (0, 5, 10, 15))
    return (
        f'<path d="M{x} {y}h{length}{ticks}" stroke="#c4d0d3" stroke-width="2" fill="none"/>'
        + "".join(label(str(v), at(v), y + size * 1.55, size, SLATE, anchor="middle") for v in (0, 5, 10, 15))
        + f'<path d="M{n(at(low))} {y}H{n(at(high))}M{n(at(low))} {y - 9}v18M{n(at(high))} {y - 9}v18" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
        f'<circle cx="{n(at(mean))}" cy="{y}" r="8" fill="{RED}" stroke="{PAPER}" stroke-width="2.5"/>'
    )


def score(x, y, size, mean):
    """A big number. Kerning is off so the decimal point stays clear."""
    plus = line("+", x, y - size * 0.06, size * 0.72, tracking=0)
    value = line(str(mean), plus.x1 + size * 0.03, y, size, tracking=-0.03, kern=False)
    return f'<path fill="{INK}" d="{plus.d}{value.d}"/>' + label("points", value.x1 + size * 0.12, y, size * 0.27, SLATE)


def results():
    title = "Extra shift after the push was withdrawn: " + ", ".join(f"{name} {mean} points" for name, mean, *_ in RESULTS)

    width, height, w, h, y = 846, 300, 254, 232, 14
    spots = [(142, 18, -1.9), (423, 24, 1.4), (704, 17, -1.6)]
    cards = ""
    for (name, mean, low, high), (cx, dip, turn) in zip(RESULTS, spots):
        left, top = cx - w / 2, y + dip + 12
        cards += sheet(left, top, w, h, turn, (cx, y + dip), (
            score(left + 22, top + 102, 74, mean)
            + label(name, left + 24, top + 142, 23, INK, wght=700)
            + interval(left + 28, top + 180, w - 56, mean, low, high, 15)
        ))
    pegs = "".join(peg(cx, y + dip) for cx, dip, _ in spots)
    svg("results", width, height, title, washing_line(width, [spot[:2] for spot in spots], y) + cards + pegs)

    # Phones get the same three cards in a column.
    width, left, w, h, step = 640, 22, 592, 176, 196
    cards = ""
    for index, ((name, mean, low, high), turn) in enumerate(zip(RESULTS, (-1.1, 0.9, -0.8))):
        top = 40 + index * step
        cards += sheet(left, top, w, h, turn, (width / 2, top), (
            score(left + 28, top + 100, 84, mean)
            + label(name, left + 30, top + 144, 28, INK, wght=700)
            + interval(left + 308, top + 82, 250, mean, low, high, 22)
        ))
    svg("results-phone", width, 42 + 3 * step, title,
        washing_line(width, [(190, 18), (450, 18)], 16) + cards + peg(190, 34) + peg(450, 34))


if __name__ == "__main__":
    both = (SUNSET, NIGHT)
    title = "Gaurav Sharma. I bluffed three models. None forgot."
    css = SCENE_CSS + SLIDER_CSS
    for theme in both:
        scene_svg(f"hero-{theme['name']}", title, [hero(theme, True)], css)
    scene_svg("hero-still", title, [hero(theme, False) for theme in both])
    scene_svg("hero-phone", title, [hero_phone(theme, True) for theme in both], css)
    scene_svg("hero-phone-still", title, [hero_phone(theme, False) for theme in both])

    heading("method", METHOD, "Research", "ask", "red")
    results()
    heading("projects", PROJECTS_HEADLINE, "Projects", "tool", "teal")
    for item in PROJECTS:
        project(*item)

    title = "Think yours won’t fold? Let’s talk."
    for theme in both:
        scene_svg(f"closing-{theme['name']}", title, [closing(theme)])
    scene_svg("closing-phone", title, [closing_phone(theme) for theme in both])
