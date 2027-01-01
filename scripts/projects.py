"""The four project illustrations. Each one fills a 362 x 168 window."""

import math

from lettering import line, number as n

INK, PAPER, RED = "#102c3b", "#fffdf8", "#d74127"
W, H = 362, 168


def _type(text, x, y, size, fill, **style):
    return f'<path fill="{fill}" d="{line(text, x, y, size, **style).d}"/>'


def gramsevak():
    """A regional forecast on the left, advice for one village plot on the right."""

    def rows(top_a, top_b, low_a, low_b, count):
        d = ""
        for i in range(1, count):
            t = i / count
            d += (
                f"M{n(top_a[0] + (top_b[0] - top_a[0]) * t)} {n(top_a[1] + (top_b[1] - top_a[1]) * t)}"
                f"L{n(low_a[0] + (low_b[0] - low_a[0]) * t)} {n(low_a[1] + (low_b[1] - low_a[1]) * t)}"
            )
        return d

    a, b, c, d, e = (-60, 92), (84, 86), (186, 82), (288, 84), (430, 92)
    la, lb, lc, ld, le = (-190, 168), (24, 168), (196, 168), (366, 168), (560, 168)

    def plot(t0, t1, l1, l0, fill):
        return f'<path fill="{fill}" d="M{t0[0]} {t0[1]}L{t1[0]} {t1[1]}L{l1[0]} {l1[1]}L{l0[0]} {l0[1]}z"/>'

    huts = "".join(
        f'<g transform="translate({x} {y}) scale({s})"><path fill="#fff2d6" d="M-10 0v-11h20V0z"/>'
        f'<path fill="{RED}" d="M-14 -10L0 -21 14 -10z"/><path fill="{INK}" d="M-3 0v-7h6V0z"/></g>'
        for x, y, s in ((256, 83, 0.85), (283, 81, 1.05), (312, 84, 0.8))
    )
    return (
        f'<rect width="{W}" height="{H}" fill="#c6e7df"/><circle cx="322" cy="38" r="22" fill="#ffc464"/>'
        '<path fill="#86c0a3" d="M0 82Q70 58 150 78T362 72V120H0z"/>'
        + huts
        + plot(a, b, lb, la, "#2b8561") + plot(b, c, lc, lb, "#f2c14e")
        + plot(c, d, ld, lc, "#6aa857") + plot(d, e, le, ld, "#236179")
        + f'<path d="{rows(a, b, la, lb, 9)}" stroke="#1d6a4c" stroke-width="3"/>'
        f'<path d="{rows(b, c, lb, lc, 7)}" stroke="#d99a2b" stroke-width="3"/>'
        f'<path d="{rows(c, d, lc, ld, 7)}" stroke="#458a41" stroke-width="3.5" stroke-dasharray="5 5"/>'
        '<path d="M308 97h18M322 110h24M335 125h24M349 141h20" stroke="#5aa3b0" stroke-width="2.5"/>'
        # Rain over the region
        '<path d="M22 66l-7 18M40 66l-7 18M58 66l-7 18M76 66l-7 18M94 66l-7 18" stroke="#3f8a9a" stroke-width="2.6" stroke-linecap="round"/>'
        f'<path fill="{PAPER}" d="M14 58a15 15 0 0 1 9-28a24 24 0 0 1 45-7a18 18 0 0 1 29 13a12 12 0 0 1-1 22z"/>'
        # One plot picked out, with its own note
        '<path fill="none" stroke="#fffdf8" stroke-width="3" stroke-dasharray="8 5" d="M85 87L186 83 195.5 166H26z"/>'
        '<ellipse cx="124" cy="140" rx="13" ry="4" fill="#07202c" opacity=".28"/>'
        f'<path fill="{RED}" d="M124 140c-5-11-18-20-18-34a18 18 0 1 1 36 0c0 14-13 23-18 34z"/><circle cx="124" cy="106" r="7" fill="{PAPER}"/>'
        '<rect x="156" y="16" width="134" height="45" rx="9" fill="#07202c" opacity=".2"/>'
        f'<path fill="{PAPER}" d="M161 10h116a9 9 0 0 1 9 9v27a9 9 0 0 1-9 9H176l-31 38 7-45V19a9 9 0 0 1 9-9z"/>'
        '<path fill="#2b8561" d="M166 44c-4-14 6-24 24-24c1 17-8 27-20 24l-5 5z"/><path d="M168 46q7-12 15-18" stroke="#fffdf8" stroke-width="1.8" fill="none"/>'
        f'<path d="M202 26h66M202 39h46" stroke="{INK}" stroke-width="5.5" stroke-linecap="round" opacity=".85"/>'
    )


def discovery():
    """A ranked list, with a lens over the reason for the top match."""

    def person(x, y, r, shirt):
        return (
            f'<clipPath id="p{x}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#p{x})">'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd9a0"/><circle cx="{x}" cy="{n(y - r * .2)}" r="{n(r * .4)}" fill="{INK}"/>'
            f'<ellipse cx="{x}" cy="{n(y + r)}" rx="{n(r * .8)}" ry="{n(r * .72)}" fill="{shirt}"/></g>'
        )

    def row(rank, x, y, w, h, match, shirt, lift):
        mid = y + h / 2
        return (
            f'<rect x="{x + 4}" y="{y + lift}" width="{w}" height="{h}" rx="9" fill="#07202c" opacity=".22"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{PAPER}"/>'
            + _type(str(rank), x + 24, mid + h * 0.2, h * 0.56, INK, wght=850, anchor="middle")
            + person(x + 58, mid, round(h * 0.33), shirt)
            + f'<path d="M{x + 84} {n(mid - h * .12)}h{n(w * .2)}" stroke="{INK}" stroke-width="{n(h * .13)}" stroke-linecap="round"/>'
            f'<path d="M{x + 84} {n(mid + h * .16)}h{n(w * .13)}" stroke="#b9c7cd" stroke-width="{n(h * .12)}" stroke-linecap="round"/>'
            f'<path d="M{n(x + w * .66)} {n(mid)}h{n(w * .26)}" stroke="#dbe5e6" stroke-width="{n(h * .2)}" stroke-linecap="round"/>'
            f'<path d="M{n(x + w * .66)} {n(mid)}h{n(w * .26 * match)}" stroke="#1f8a7a" stroke-width="{n(h * .2)}" stroke-linecap="round"/>'
        )

    dots = "".join(f"M{x} {y}h.1" for x in range(14, W, 22) for y in range(14, H, 22))
    return (
        f'<rect width="{W}" height="{H}" fill="#f27a57"/><path d="{dots}" stroke="#ff9f7c" stroke-width="4" stroke-linecap="round"/>'
        + row(3, 62, 121, 214, 32, 0.42, "#8a6fb0", 4)
        + row(2, 46, 78, 236, 36, 0.66, "#c77a12", 5)
        + row(1, 24, 18, 268, 52, 0.96, "#1f7282", 7)
        # The lens magnifies why the first candidate matched.
        + f'<path d="M306 104l27 30" stroke="#07202c" stroke-width="17" stroke-linecap="round" opacity=".2" transform="translate(4 6)"/>'
        f'<path d="M303 101l28 31" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M318 117l13 15" stroke="#ffbe48" stroke-width="16" stroke-linecap="round"/>'
        f'<circle cx="274" cy="68" r="43" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
        '<path d="M250 54h46M250 70h32M250 86h40" stroke="#ffdf8f" stroke-width="12" stroke-linecap="round"/>'
        f'<path d="M250 54h38M250 70h24M250 86h32" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
        '<circle cx="306" cy="36" r="14" fill="#1f8a7a" stroke="#fffdf8" stroke-width="3.5"/><path d="M299.5 36.5l4.5 4.5 8.5-9" stroke="#fffdf8" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def factory():
    """A stethoscope on a bearing. Its tube turns into the vibration signal."""
    cx, cy = 76, 96
    grid = "".join(f"M{x} 0V{H}" for x in range(20, W, 24)) + "".join(f"M0 {y}H{W}" for y in range(24, H, 24))
    balls = "".join(
        f'<circle cx="{n(cx + 33 * math.cos(a))}" cy="{n(cy + 33 * math.sin(a))}" r="8.5" fill="#ffc464" stroke="{INK}" stroke-width="2"/>'
        for a in (math.tau * i / 9 for i in range(9))
    )
    # Each impact rings and dies away, which is how a damaged bearing sounds.
    points = []
    for step in range(0, 204 * 2):
        x = step / 2
        ring = sum(
            46 * strength * math.exp(-(x - hit) / 8.5) * math.sin((x - hit) * 1.25)
            for hit, strength in ((26, 0.5), (74, 1.0), (122, 0.82), (170, 1.05)) if x >= hit
        )
        points.append(f"{n(160 + x)} {n(cy - ring)}")
    lamps = "".join(
        f'<circle cx="{x}" cy="26" r="7" fill="{"#ff6a3d" if i == 2 else "#234f62"}"/>' for i, x in enumerate(range(250, 346, 23))
    )
    return (
        f'<rect width="{W}" height="{H}" fill="{INK}"/><path d="{grid}" stroke="#1b4355" stroke-width="1.5"/>'
        f'<circle cx="{cx}" cy="{cy}" r="52" fill="#9fb6bd"/><circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="#dfe9ea" stroke-width="6"/>'
        f'<circle cx="{cx}" cy="{cy}" r="43" fill="#4b6c7a"/>{balls}'
        f'<circle cx="{cx}" cy="{cy}" r="23" fill="#dfe9ea"/><circle cx="{cx}" cy="{cy}" r="17" fill="{INK}"/>'
        f'<path d="M{cx} {cy - 14}C{cx} 14 138 10 138 56C138 84 142 {cy} 164 {cy}" fill="none" stroke="#07202c" stroke-width="13" opacity=".4" transform="translate(3 5)"/>'
        f'<path d="M{cx} {cy - 14}C{cx} 14 138 10 138 56C138 84 142 {cy} 164 {cy}" fill="none" stroke="{RED}" stroke-width="7.5" stroke-linecap="round"/>'
        f'<path d="M{"L".join(points)}" fill="none" stroke="{RED}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>'
        f'<circle cx="{cx}" cy="{cy}" r="21" fill="#07202c" opacity=".3" transform="translate(3 5)"/>'
        f'<circle cx="{cx}" cy="{cy}" r="21" fill="{RED}"/><circle cx="{cx}" cy="{cy}" r="13" fill="{PAPER}"/><circle cx="{cx}" cy="{cy}" r="6" fill="#ffc9b4"/>'
        f'<circle cx="296" cy="26" r="13" fill="#ff6a3d" opacity=".25"/>{lamps}'
    )


def secondserve():
    """A steel tiffin and the code that releases it."""
    def tier(y, h, shade=True):
        return (
            f'<rect x="62" y="{y}" width="104" height="{h}" rx="7" fill="#e9f0f1"/>'
            f'<path fill="#bccbd1" d="M136 {y}h23a7 7 0 0 1 7 7v{h - 14}a7 7 0 0 1-7 7h-23z"/>'
            f'<path d="M74 {y + 7}v{h - 14}" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M62 {y + h}h104" stroke="#8299a3" stroke-width="3"/>'
        )

    boxes = "".join(
        f'<rect x="{n(-58 + i * 30)}" y="-6" width="26" height="34" rx="6" fill="#ffe9df" stroke="{RED}" stroke-width="2"/>'
        + _type(digit, -45 + i * 30, 19.5, 23, INK, wght=850, anchor="middle")
        for i, digit in enumerate("4827")
    )
    return (
        f'<rect width="{W}" height="{H}" fill="#ffbe5c"/><circle cx="114" cy="84" r="74" fill="#ffd48a"/>'
        f'<path fill="#e38a34" d="M0 136H{W}V{H}H0z"/><path d="M0 138H{W}" stroke="#f6a954" stroke-width="4"/>'
        '<path d="M92 27q-7-5.5 0-10.5t0-10.5M114 27q-7-5.5 0-10.5t0-10.5M136 27q-7-5.5 0-10.5t0-10.5" stroke="#fffdf8" stroke-width="4" fill="none" stroke-linecap="round" opacity=".9"/>'
        '<ellipse cx="122" cy="149" rx="68" ry="7" fill="#07202c" opacity=".2"/>'
        + tier(114, 32) + tier(82, 32) + tier(56, 26)
        + '<path fill="#d3dfe2" d="M66 56a16 16 0 0 1 16-15h64a16 16 0 0 1 16 15z"/><path fill="#8299a3" d="M104 41a10 8 0 0 1 20 0z"/>'
        '<path d="M56 122V50q0-17 17-17h82q17 0 17 17v72" fill="none" stroke="#51687a" stroke-width="5.5" stroke-linecap="round"/>'
        f'<rect x="50" y="88" width="12" height="20" rx="3" fill="{RED}"/><rect x="166" y="88" width="12" height="20" rx="3" fill="{RED}"/>'
        '<g transform="translate(262 84) rotate(4)">'
        '<rect x="-69" y="-43" width="148" height="92" rx="11" fill="#07202c" opacity=".2"/>'
        f'<rect x="-74" y="-50" width="148" height="92" rx="11" fill="{PAPER}"/>'
        + _type("Pickup code", 0, -19, 18, INK, face="jakarta", wght=700, tracking=-0.01, anchor="middle")
        + boxes
        + '<circle cx="72" cy="-46" r="16" fill="#1f8a7a" stroke="#fffdf8" stroke-width="3.5"/><path d="M64.5 -45.5l5 5 10-10.5" stroke="#fffdf8" stroke-width="3.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    )
