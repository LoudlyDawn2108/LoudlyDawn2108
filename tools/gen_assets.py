#!/usr/bin/env python3
"""Draws the pixel-art SVGs used by the profile README.

    python3 tools/gen_assets.py        # writes into assets/

Everything is plain SVG with CSS and SMIL animation: no scripts, no web fonts,
no external requests. That is what GitHub allows inside an <img>, so the art
renders the same everywhere and never depends on a third-party service.
"""
from __future__ import annotations

import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Ubuntu,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

# Dawn palette
INK = "#0a0c24"
CREAM = "#fff4e2"
AMBER = "#ffb454"
PINK = "#ff6b9a"
VIOLET = "#a78bfa"
TEAL = "#5eead4"
SKY = "#7dd3fc"
CORAL = "#ff8a65"
GOOD, OK, BAD = "#4ade80", "#facc15", "#f87171"

# ------------------------------------------------------------------ pixel font
_FONT_SRC = {
    "A": ".###. #...# #...# ##### #...# #...# #...#",
    "B": "####. #...# #...# ####. #...# #...# ####.",
    "C": ".###. #...# #.... #.... #.... #...# .###.",
    "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####",
    "F": "##### #.... #.... ####. #.... #.... #....",
    "G": ".###. #...# #.... #.### #...# #...# .####",
    "H": "#...# #...# #...# ##### #...# #...# #...#",
    "I": ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.",
    "J": "..### ...#. ...#. ...#. ...#. #..#. .##..",
    "K": "#...# #..#. #.#.. ##... #.#.. #..#. #...#",
    "L": "#.... #.... #.... #.... #.... #.... #####",
    "M": "#...# ##.## #.#.# #.#.# #...# #...# #...#",
    "N": "#...# #...# ##..# #.#.# #..## #...# #...#",
    "O": ".###. #...# #...# #...# #...# #...# .###.",
    "P": "####. #...# #...# ####. #.... #.... #....",
    "Q": ".###. #...# #...# #...# #.#.# #..#. .##.#",
    "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "S": ".#### #.... #.... .###. ....# ....# ####.",
    "T": "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    "U": "#...# #...# #...# #...# #...# #...# .###.",
    "V": "#...# #...# #...# #...# #...# .#.#. ..#..",
    "W": "#...# #...# #...# #.#.# #.#.# #.#.# .#.#.",
    "X": "#...# #...# .#.#. ..#.. .#.#. #...# #...#",
    "Y": "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#..",
    "Z": "##### ....# ...#. ..#.. .#... #.... #####",
    "0": ".###. #...# #..## #.#.# ##..# #...# .###.",
    "1": "..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.",
    "2": ".###. #...# ....# ...#. ..#.. .#... #####",
    "3": "####. ....# ....# .###. ....# ....# ####.",
    "4": "...#. ..##. .#.#. #..#. ##### ...#. ...#.",
    "5": "##### #.... ####. ....# ....# #...# .###.",
    "6": ".###. #.... #.... ####. #...# #...# .###.",
    "7": "##### ....# ...#. ..#.. .#... .#... .#...",
    "8": ".###. #...# #...# .###. #...# #...# .###.",
    "9": ".###. #...# #...# .#### ....# ....# .###.",
    " ": "..... ..... ..... ..... ..... ..... .....",
    ".": "..... ..... ..... ..... ..... ..... ..#..",
    ",": "..... ..... ..... ..... ..... ..#.. .#...",
    "-": "..... ..... ..... .###. ..... ..... .....",
    ">": ".#... ..#.. ...#. ....# ...#. ..#.. .#...",
    "_": "..... ..... ..... ..... ..... ..... #####",
    "!": "..#.. ..#.. ..#.. ..#.. ..#.. ..... ..#..",
    "'": "..#.. ..#.. ..... ..... ..... ..... .....",
    "·": "..... ..... ..... ..#.. ..... ..... .....",
    "/": "....# ....# ...#. ..#.. .#... #.... #....",
    "+": "..... ..#.. ..#.. ##### ..#.. ..#.. .....",
    ":": "..... ..#.. ..... ..... ..... ..#.. .....",
    "?": ".###. #...# ....# ...#. ..#.. ..... ..#..",
}
GLYPHS = {k: v.split() for k, v in _FONT_SRC.items()}
ADV = 6  # glyph cell advance (5 wide + 1 gap)


def num(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def rects_to_d(rects) -> str:
    return "".join(f"M{num(x)} {num(y)}h{num(w)}v{num(h)}h{num(-w)}z" for x, y, w, h in rects)


def bitmap_rects(rows, x0, y0, p, on="#"):
    """Merge each row of a bitmap into horizontal runs -> rects."""
    out = []
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            if row[c] in on:
                s = c
                while c < len(row) and row[c] in on:
                    c += 1
                out.append((x0 + s * p, y0 + r * p, (c - s) * p, p))
            else:
                c += 1
    return out


def text_rects(text, x0, y0, p):
    out = []
    for i, ch in enumerate(text.upper()):
        out += bitmap_rects(GLYPHS.get(ch, GLYPHS["?"]), x0 + i * ADV * p, y0, p)
    return out


def text_d(text, x0, y0, p) -> str:
    return rects_to_d(text_rects(text, x0, y0, p))


def text_w(text, p) -> float:
    return (len(text) * ADV - 1) * p


def svg_open(w, h, label, extra=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}"{extra}><title>{esc(label)}</title>'
    )


def write(name: str, svg: str):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"  {name:<22} {len(svg.encode()) / 1024:6.1f} KB")


# ------------------------------------------------------------------ scenery
def interp(points, x):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            t = (x - x0) / (x1 - x0)
            t = (1 - math.cos(t * math.pi)) / 2
            return y0 + (y1 - y0) * t
    return points[-1][1]


def ridge(points, width, p, seed, jitter):
    rng = random.Random(seed)
    tops, n = [], 0.0
    for i in range(width // p):
        n = max(-jitter, min(jitter, n + rng.uniform(-jitter, jitter) * 0.6))
        y = interp(points, i * p + p / 2) + n
        tops.append(round(y / p) * p)
    return tops


def ridge_d(tops, p, bottom, rim=False):
    rects, i = [], 0
    while i < len(tops):
        j = i
        while j + 1 < len(tops) and tops[j + 1] == tops[i]:
            j += 1
        h = p if rim else bottom - tops[i]
        rects.append((i * p, tops[i], (j - i + 1) * p, h))
        i = j + 1
    return rects_to_d(rects)


def disc_cells(cx, cy, r0, r1, p, span):
    """Cells whose centre lies in r0 < d <= r1, grouped into row runs."""
    rows = {}
    for gy in range(int(cy - span), int(cy + span), p):
        for gx in range(int(cx - span), int(cx + span), p):
            d = math.hypot(gx + p / 2 - cx, gy + p / 2 - cy)
            if r0 < d <= r1:
                rows.setdefault(gy, []).append(gx)
    rects = []
    for gy, xs in rows.items():
        xs.sort()
        s = prev = xs[0]
        for x in xs[1:] + [None]:
            if x is not None and x == prev + p:
                prev = x
                continue
            rects.append((s, gy, prev - s + p, p))
            if x is not None:
                s = prev = x
    return rects_to_d(rects)


CLOUD_A = [
    "......###.........",
    "....#######..##...",
    "..############....",
    ".###############..",
    "##################",
]
CLOUD_B = [
    "....####....",
    "..########..",
    ".##########.",
    "############",
]
BIRD_UP = ["#.....#", ".#...#.", "..#.#..", "...#..."]
BIRD_DN = [".......", "...#...", ".##.##.", "#.....#"]


def cloud(rows, x, y, p):
    shades = ["#ffd9c2", "#ffc6b4", "#f4a3ae", "#e28aa3", "#b8628f"]
    n = len(rows)
    out = []
    for r, row in enumerate(rows):
        col = shades[min(len(shades) - 1, round(r * (len(shades) - 1) / max(1, n - 1)))]
        out.append(f'<path fill="{col}" d="{rects_to_d(bitmap_rects([row], x, y + r * p, p))}"/>')
    return "".join(out)


# ------------------------------------------------------------------ banner
def banner():
    W, H, P = 1200, 360, 5
    HORIZON = 260
    rng = random.Random(2108)
    s = [svg_open(W, H, "Pixel-art sunrise over mountains and a lake. Hi there, I'm LoudlyDawn.")]

    css = """
.st{animation:tw 3.2s ease-in-out infinite}
@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}
.sun{animation:rise 6s cubic-bezier(.2,.7,.2,1) both}
@keyframes rise{from{transform:translateY(90px)}to{transform:none}}
.halo{animation:glow 4s ease-in-out infinite}
@keyframes glow{0%,100%{opacity:.55}50%{opacity:1}}
.drift{animation:drift linear infinite}
@keyframes drift{from{transform:translateX(0)}to{transform:translateX(-1520px)}}
.bob{animation:bob 2.4s ease-in-out infinite}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
.fa{animation:fa .5s steps(1) infinite}.fb{animation:fb .5s steps(1) infinite}
@keyframes fa{0%{opacity:1}50%{opacity:0}}@keyframes fb{0%{opacity:0}50%{opacity:1}}
.night{animation:night 6s ease-out both}
@keyframes night{from{opacity:.62}to{opacity:0}}
.ltr{animation:drop .7s cubic-bezier(.3,1.7,.5,1) both}
@keyframes drop{from{transform:translateY(-28px);opacity:0}to{transform:none;opacity:1}}
.shine{animation:sweep 7s ease-in-out 2.5s infinite both}
@keyframes sweep{0%{transform:translateX(-160px)}55%,100%{transform:translateX(760px)}}
.ref{animation:shim 2.6s ease-in-out infinite}
@keyframes shim{0%,100%{opacity:.95;transform:translateX(0)}50%{opacity:.35;transform:translateX(7px)}}
.reflect{animation:fadein 3s ease-out 2.5s both}
@keyframes fadein{from{opacity:0}to{opacity:1}}
"""
    s.append(f"<style>{css}{REDUCED}</style>")

    # ---- defs: clip, sky dither patterns, ridges, name gradient
    bands = [(0, "#0a0c24"), (45, "#11102f"), (85, "#1a143d"), (115, "#26184c"), (140, "#3a1d58"),
             (160, "#57235f"), (180, "#7d2b64"), (200, "#a63663"), (215, "#cf4b5e"), (230, "#ec6c55"),
             (245, "#f8964e"), (255, "#ffc05a")]
    defs = ['<defs><clipPath id="frame"><rect width="1200" height="360" rx="22"/></clipPath>',
            f'<clipPath id="lake"><rect y="{HORIZON}" width="{W}" height="{H - HORIZON}"/></clipPath>']
    for k in range(1, len(bands)):
        col = bands[k][1]
        defs.append(f'<pattern id="d{k}" width="10" height="10" patternUnits="userSpaceOnUse">'
                    f'<rect width="5" height="5" fill="{col}"/><rect x="5" y="5" width="5" height="5" fill="{col}"/></pattern>')

    far = ridge([(0, 232), (90, 216), (170, 224), (270, 206), (370, 220), (470, 202), (560, 190), (640, 206),
                 (720, 192), (790, 166), (860, 204), (930, 240), (990, 214), (1060, 176), (1120, 168), (1200, 196)],
                W, P, 7, 7)
    mid = ridge([(0, 242), (100, 230), (220, 240), (330, 228), (450, 238), (600, 224), (700, 236), (820, 222),
                 (900, 242), (960, 248), (1040, 230), (1140, 216), (1200, 228)], W, P, 11, 5)
    near = ridge([(0, 254), (120, 248), (260, 254), (400, 246), (560, 252), (700, 247), (850, 254), (1000, 250),
                  (1100, 244), (1200, 252)], W, P, 13, 3)
    defs.append(f'<path id="rf" d="{ridge_d(far, P, HORIZON)}"/>')
    defs.append(f'<path id="rm" d="{ridge_d(mid, P, HORIZON)}"/>')
    defs.append(f'<path id="rn" d="{ridge_d(near, P, HORIZON)}"/>')

    NX, NY, NP = 72, 62, 9
    name = "LOUDLYDAWN"
    defs.append(f'<linearGradient id="ng" x1="0" y1="{NY}" x2="0" y2="{NY + 7 * NP}" gradientUnits="userSpaceOnUse">'
                '<stop offset="0" stop-color="#fff7e0"/><stop offset=".55" stop-color="#ffd59a"/>'
                '<stop offset="1" stop-color="#ff9c6a"/></linearGradient>')
    defs.append(f'<clipPath id="nc"><path d="{text_d(name, NX, NY, NP)}"/></clipPath>')

    # typing phrases
    TP, TX, TY = 3, 72, 152
    tx0 = TX + 2 * ADV * TP
    phrases = ["BUILDING DISTRIBUTED BACKENDS", "SHIPPING REAL-TIME APPS",
               "MAKING PDFS READ THEMSELVES ALOUD", "WRITING TOOLS I USE EVERY DAY"]
    tc, hold, te, gap = 0.07, 1.9, 0.03, 0.4
    events, t = [], 0.0
    per_phrase = []
    for ph in phrases:
        n, step = len(ph), ADV * TP
        ev = [(t + k * tc, k * step) for k in range(1, n + 1)]
        e0 = t + n * tc + hold
        ev += [(e0 + k * te, (n - k) * step) for k in range(1, n + 1)]
        per_phrase.append(ev)
        events += ev
        t = e0 + n * te + gap
    T = t

    def smil(ev, base):
        times = ["0"] + [f"{a / T:.4f}" for a, _ in ev]
        vals = [num(base)] + [num(base + v) for _, v in ev]
        return ";".join(times), ";".join(vals)

    for i, ev in enumerate(per_phrase):
        kt, vals = smil(ev, 0)
        defs.append(f'<clipPath id="t{i}"><rect x="{tx0}" y="{TY - 3}" height="{7 * TP + 6}" width="0">'
                    f'<animate attributeName="width" dur="{T:.2f}s" repeatCount="indefinite" calcMode="discrete" '
                    f'keyTimes="{kt}" values="{vals}"/></rect></clipPath>')
    defs.append("</defs>")
    s += defs
    s.append('<g clip-path="url(#frame)">')

    # ---- sky
    for k, (y, col) in enumerate(bands):
        y1 = bands[k + 1][0] if k + 1 < len(bands) else HORIZON
        s.append(f'<rect y="{y}" width="{W}" height="{y1 - y}" fill="{col}"/>')
    for k in range(1, len(bands)):
        s.append(f'<rect y="{bands[k][0] - 10}" width="{W}" height="10" fill="url(#d{k})"/>')

    # ---- stars (kept out of the text)
    keep_out = [(60, 22, 640, 140), (60, 140, 730, 182)]
    stars = []
    while len(stars) < 70:
        x, y = rng.randrange(0, W, P), rng.randrange(5, 140, P)
        if any(a <= x <= c and b <= y <= d for a, b, c, d in keep_out):
            continue
        if rng.random() > 1.1 - y / 150:  # thinner towards the horizon
            stars.append((x, y))
    for x, y in stars:
        big = rng.random() < 0.18
        delay = rng.uniform(0, 3.2)
        dur = rng.uniform(2.4, 4.4)
        d = rects_to_d([(x - P, y, 3 * P, P), (x, y - P, P, 3 * P)]) if big else rects_to_d([(x, y, P, P)])
        s.append(f'<path class="st" style="animation-delay:-{delay:.2f}s;animation-duration:{dur:.2f}s" '
                 f'fill="#fff3c4" d="{d}"/>')

    # ---- sun
    SX, SY, SR = 930, 252, 58
    s.append('<g class="sun"><g class="halo">')
    s.append(f'<path fill="#ffd48a" fill-opacity=".14" d="{disc_cells(SX, SY, SR + 16, SR + 34, P, SR + 40)}"/>')
    s.append(f'<path fill="#ffd48a" fill-opacity=".3" d="{disc_cells(SX, SY, SR, SR + 16, P, SR + 40)}"/>')
    s.append("</g>")
    s.append(f'<path fill="#ffbf5e" d="{disc_cells(SX, SY, SR * .8, SR, P, SR + 5)}"/>')
    s.append(f'<path fill="#ffe08a" d="{disc_cells(SX, SY, SR * .55, SR * .8, P, SR + 5)}"/>')
    s.append(f'<path fill="#fff6d8" d="{disc_cells(SX, SY, -1, SR * .55, P, SR + 5)}"/>')
    s.append("</g>")

    # ---- clouds and birds
    for rows, y, p, dur, delay in [(CLOUD_A, 96, 5, 95, 18), (CLOUD_B, 62, 4, 120, 70),
                                   (CLOUD_B, 128, 4, 80, 52), (CLOUD_A, 34, 3, 140, 100)]:
        s.append(f'<g class="drift" style="animation-duration:{dur}s;animation-delay:-{delay}s">'
                 f'{cloud(rows, 1230, y, p)}</g>')
    for y, dur, delay, bob in [(112, 38, 6, 0), (124, 38, 6.6, .4), (100, 44, 30, .9)]:
        x = 1230
        up = rects_to_d(bitmap_rects(BIRD_UP, x, y, 3))
        dn = rects_to_d(bitmap_rects(BIRD_DN, x, y, 3))
        s.append(f'<g class="drift" style="animation-duration:{dur}s;animation-delay:-{delay}s">'
                 f'<g class="bob" style="animation-delay:-{bob}s" fill="#2b1840">'
                 f'<path class="fa" d="{up}"/><path class="fb" d="{dn}"/></g></g>')

    # ---- mountains
    s.append('<use href="#rf" fill="#3b2560"/>')
    s.append(f'<path fill="#6a3d7d" d="{ridge_d(far, P, HORIZON, rim=True)}"/>')
    s.append('<use href="#rm" fill="#24183f"/>')
    s.append(f'<path fill="#45295e" d="{ridge_d(mid, P, HORIZON, rim=True)}"/>')
    s.append('<use href="#rn" fill="#150e2b"/>')

    # ---- lake
    for y, h, col in [(HORIZON, 30, "#1c1238"), (HORIZON + 30, 30, "#160e2e"), (HORIZON + 60, 40, "#100a22")]:
        s.append(f'<rect y="{y}" width="{W}" height="{h}" fill="{col}"/>')
    s.append('<g clip-path="url(#lake)" opacity=".22">'
             f'<use href="#rf" fill="#6a3d7d" transform="matrix(1 0 0 -1 0 {2 * HORIZON})"/>'
             f'<use href="#rm" fill="#45295e" transform="matrix(1 0 0 -1 0 {2 * HORIZON})"/></g>')
    s.append(f'<rect y="{HORIZON}" width="{W}" height="{P}" fill="#cf4b5e" opacity=".45"/>')
    s.append('<g class="reflect">')
    for i, w in enumerate([130, 104, 116, 84, 70, 52, 40, 26, 14]):
        col = "#ffcf6e" if i % 2 == 0 else "#ff9f5a"
        y = HORIZON + 5 + i * 10
        s.append(f'<rect class="ref" style="animation-delay:-{i * .3:.1f}s" x="{SX - w // 2}" y="{y}" '
                 f'width="{w}" height="{P}" fill="{col}"/>')
    s.append("</g>")
    for _ in range(26):
        x, y = rng.randrange(0, W, P), rng.randrange(HORIZON + 10, H - 5, P)
        if abs(x - SX) < 90:
            continue
        w = rng.choice([10, 15, 20, 25])
        s.append(f'<rect class="ref" style="animation-delay:-{rng.uniform(0, 2.6):.2f}s" x="{x}" y="{y}" '
                 f'width="{w}" height="{P}" fill="#7a4a8f" opacity=".6"/>')

    s.append(f'<rect class="night" width="{W}" height="{H}" fill="#060414" opacity="0"/>')

    # ---- greeting + name
    greeting = text_d("HI THERE, I'M", NX, 32, 3)
    s.append(f'<path fill="#ffcf9e" d="{greeting}"/>')
    for i, ch in enumerate(name):
        x = NX + i * ADV * NP
        s.append(f'<g class="ltr" style="animation-delay:{.15 + i * .08:.2f}s">'
                 f'<path fill="#241238" d="{text_d(ch, x + 6, NY + 6, NP)}"/>'
                 f'<path fill="url(#ng)" d="{text_d(ch, x, NY, NP)}"/></g>')
    s.append('<g clip-path="url(#nc)"><g class="shine">'
             f'<rect x="40" y="{NY - 8}" width="46" height="{7 * NP + 16}" fill="#fff" opacity=".5" '
             'transform="skewX(-20)"/></g></g>')

    # ---- typing tagline
    s.append(f'<path fill="#ff7aa2" d="{text_d(">", TX, TY, TP)}"/>')
    for i, ph in enumerate(phrases):
        s.append(f'<g clip-path="url(#t{i})"><path fill="#ffe7c8" d="{text_d(ph, tx0, TY, TP)}"/></g>')
    kt, xs = smil(sorted(events), tx0)
    s.append(f'<rect x="{tx0}" y="{TY}" width="{4 * TP}" height="{7 * TP}" fill="#ffbd59">'
             f'<animate attributeName="x" dur="{T:.2f}s" repeatCount="indefinite" calcMode="discrete" '
             f'keyTimes="{kt}" values="{xs}"/>'
             '<animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/>'
             "</rect>")

    s.append("</g></svg>")
    write("banner.svg", "".join(s))


# ------------------------------------------------------------------ cards
CARD_BASE_CSS = ".a{transform-box:fill-box}"


def card(slug, title, subtitle, lines, tags, accent, illo, badge=None, label=""):
    W, H = 600, 300
    illo_css, illo_svg = illo(accent)
    s = [svg_open(W, H, label)]
    s.append(f"<style>{CARD_BASE_CSS}{illo_css}"
             ".pulse{animation:pl 1.6s ease-in-out infinite}@keyframes pl{0%,100%{opacity:1}50%{opacity:.25}}"
             f"{REDUCED}</style>")
    s.append('<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#1b1435"/><stop offset="1" stop-color="#0e0a1e"/></linearGradient></defs>')
    s.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#bg)" '
             f'stroke="{accent}" stroke-opacity=".45" stroke-width="2"/>')
    # pixel corner brackets
    tl = bitmap_rects(["###", "#..", "#.."], 14, 14, 4)
    br = bitmap_rects(["..#", "..#", "###"], W - 26, H - 26, 4)
    s.append(f'<path fill="{accent}" opacity=".8" d="{rects_to_d(tl + br)}"/>')
    # title with accent drop shadow
    s.append(f'<path fill="{accent}" opacity=".55" d="{text_d(title, 35, 35, 4)}"/>')
    s.append(f'<path fill="{CREAM}" d="{text_d(title, 32, 32, 4)}"/>')
    if badge:
        btxt, bcol = badge
        bx = 32 + text_w(title, 4) + 18
        dot = btxt.startswith("●")
        btxt = btxt.lstrip("● ").upper()
        bw = len(btxt) * 7.8 + (36 if dot else 22)
        s.append(f'<rect x="{num(bx)}" y="34" width="{num(bw)}" height="24" rx="5" fill="{bcol}" fill-opacity=".14" '
                 f'stroke="{bcol}" stroke-opacity=".6"/>')
        tx = bx + 11
        if dot:
            s.append(f'<rect class="pulse" x="{num(bx + 11)}" y="42" width="8" height="8" fill="{bcol}"/>')
            tx += 14
        s.append(f'<text x="{num(tx)}" y="51" font-family="{MONO}" font-size="13" font-weight="700" '
                 f'letter-spacing=".5" fill="{bcol}">{esc(btxt)}</text>')
    s.append(f'<text x="32" y="92" font-family="{MONO}" font-size="15" fill="{accent}">// {esc(subtitle)}</text>')
    for i, line in enumerate(lines):
        s.append(f'<text x="32" y="{128 + i * 24}" font-family="{SANS}" font-size="17.5" fill="#dcd3f0">'
                 f"{esc(line)}</text>")
    x, y = 32, 214
    for tag in tags:
        w = len(tag) * 8.1 + 22
        if x + w > W - 32:
            x, y = 32, y + 34
        s.append(f'<rect x="{num(x)}" y="{y}" width="{num(w)}" height="26" rx="5" fill="{accent}" fill-opacity=".1" '
                 f'stroke="{accent}" stroke-opacity=".45"/>'
                 f'<text x="{num(x + w / 2)}" y="{y + 18}" text-anchor="middle" font-family="{MONO}" font-size="13.5" '
                 f'fill="{accent}">{esc(tag)}</text>')
        x += w + 8
    s.append(f'<text x="{W - 40}" y="{H - 30}" text-anchor="end" font-family="{MONO}" font-size="13" '
             f'fill="#8f83b0">view repo →</text>')
    s.append(f'<g transform="translate(446 26)">{illo_svg}</g>')
    s.append("</svg>")
    write(f"card-{slug}.svg", "".join(s))


def illo_bedge(a):
    rng = random.Random(1)
    css = [".eq{transform-origin:50% 100%;animation:eq 1s ease-in-out infinite alternate}"
           "@keyframes eq{from{transform:scaleY(.2)}to{transform:scaleY(1)}}"]
    s = [f'<rect x="0" y="2" width="130" height="84" fill="{a}"/>',
         '<rect x="4" y="6" width="58" height="76" fill="#f6ecd6"/>',
         '<rect x="68" y="6" width="58" height="76" fill="#ecdfc3"/>',
         '<rect x="62" y="2" width="6" height="84" fill="#6d4c2f"/>']
    # highlighted sentence that walks down both pages
    spots = [(8 if k < 6 else 72, 12 + (k % 6) * 11) for k in range(12)]
    frames = "".join(f"{k * 100 / 12:.2f}%{{transform:translate({x - 8}px,{y - 12}px)}}" for k, (x, y) in enumerate(spots))
    css.append(f".hl{{animation:hl 7.2s steps(1,end) infinite}}@keyframes hl{{{frames}}}")
    s.append(f'<rect class="hl" x="6" y="10" width="54" height="9" fill="{a}" opacity=".55"/>')
    for k in range(12):
        x, y = spots[k]
        w = rng.choice([38, 44, 50, 46, 30])
        s.append(f'<rect x="{x}" y="{y + 2}" width="{w}" height="4" fill="#b8a888"/>')
    for k in range(9):
        s.append(f'<rect class="a eq" style="animation-delay:-{rng.uniform(0, 1):.2f}s;'
                 f'animation-duration:{rng.uniform(.45, .9):.2f}s" x="{6 + k * 14}" y="96" width="8" height="32" '
                 f'fill="{a}"/>')
    return "".join(css), "".join(s)


def illo_pixelverse(a):
    rng = random.Random(4)
    colors = [a, AMBER, VIOLET, TEAL, SKY, CREAM, "#ff5d5d"]
    css = (".px{transform-origin:50% 50%;animation:pop 5s ease-out infinite}"
           "@keyframes pop{0%{opacity:0;transform:scale(.3)}8%{opacity:1;transform:scale(1.25)}"
           "14%{transform:scale(1)}72%{opacity:1}84%,100%{opacity:0;transform:scale(1)}}")
    s = []
    for r in range(8):
        for c in range(8):
            x, y = 2 + c * 16, 2 + r * 16
            s.append(f'<rect x="{x}" y="{y}" width="14" height="14" fill="#2a2147"/>')
            if rng.random() < .6:
                s.append(f'<rect class="a px" style="animation-delay:-{rng.uniform(0, 6):.2f}s;'
                         f'animation-duration:{rng.uniform(4, 7):.2f}s" x="{x}" y="{y}" width="14" height="14" '
                         f'fill="{rng.choice(colors)}"/>')
    return css, "".join(s)


def illo_streamflix(a):
    css = ".hub{transform-origin:50% 50%;animation:hub 2s ease-in-out infinite}@keyframes hub{50%{transform:scale(1.08)}}"
    sats = [(6, 6, PINK), (102, 6, AMBER), (6, 102, TEAL), (102, 102, SKY)]
    s = []
    for x, y, _ in sats:
        s.append(f'<path d="M65 65L{x + 11} {y + 11}" stroke="#5b4a8f" stroke-width="2" stroke-dasharray="4 4"/>')
    for i, (x, y, col) in enumerate(sats):
        path = f"M65 65L{x + 11} {y + 11}" if i % 2 else f"M{x + 11} {y + 11}L65 65"
        s.append(f'<rect x="-3" y="-3" width="6" height="6" fill="{col}">'
                 f'<animateMotion path="{path}" dur="1.6s" begin="{i * .4:.1f}s" repeatCount="indefinite"/></rect>')
        s.append(f'<rect x="{x}" y="{y}" width="22" height="22" fill="{col}"/>'
                 f'<rect x="{x + 4}" y="{y + 4}" width="14" height="14" fill="#1b1435" opacity=".35"/>')
    play = ["#....", "##...", "###..", "####.", "###..", "##...", "#...."]
    s.append(f'<g class="a hub"><rect x="43" y="43" width="44" height="44" fill="{a}"/>'
             f'<path fill="{CREAM}" d="{rects_to_d(bitmap_rects(play, 58, 55, 3))}"/></g>')
    return css, "".join(s)


def illo_fantasticcode(a):
    widths = [64, 92, 44, 70, 54, 30]
    is_cmd = [True, False, False, True, False, False]
    css = [".ln{transform-origin:0 50%}"]
    s = [f'<rect x="1" y="4" width="128" height="120" fill="#0b0817" stroke="{a}" stroke-opacity=".5" stroke-width="2"/>',
         '<rect x="2" y="5" width="126" height="16" fill="#1e1838"/>']
    for i, col in enumerate([PINK, AMBER, TEAL]):
        s.append(f'<rect x="{8 + i * 10}" y="10" width="6" height="6" fill="{col}"/>')
    D = 6.0
    for k, (w, cmd) in enumerate(zip(widths, is_cmd)):
        y = 30 + k * 14
        t0, t1 = 6 + k * 12, 6 + k * 12 + (10 if cmd else 3)
        timing = "steps(6)" if cmd else "ease-out"
        css.append(f".l{k}{{animation:l{k} {D}s {timing} infinite}}"
                   f"@keyframes l{k}{{0%,{t0}%{{transform:scaleX(0)}}{t1}%,90%{{transform:scaleX(1)}}"
                   f"94%,100%{{transform:scaleX(0)}}}}")
        x = 18 if cmd else 8
        if cmd:
            s.append(f'<path fill="{a}" d="{rects_to_d(bitmap_rects([".#.", "..#", ".#."], 7, y, 2))}"/>')
        fill = "#e9fffb" if cmd else a
        op = "1" if cmd else ".55"
        s.append(f'<rect class="a ln l{k}" x="{x}" y="{y}" width="{w}" height="6" fill="{fill}" opacity="{op}"/>')
    s.append(f'<rect class="pulse" x="{8 + 30 + 4}" y="{30 + 5 * 14 - 1}" width="6" height="8" fill="{a}"/>')
    return "".join(css), "".join(s)


def illo_ailish(a):
    rng = random.Random(9)
    heights = [14, 26, 40, 58, 44, 72, 92, 66, 50, 74, 38, 24, 12]
    scores = [GOOD, GOOD, GOOD, OK, GOOD, GOOD, BAD, OK, GOOD, GOOD, GOOD, OK, GOOD]
    css = (".wv{transform-origin:50% 50%;animation:wv .9s ease-in-out infinite alternate}"
           "@keyframes wv{from{transform:scaleY(.3)}to{transform:scaleY(1)}}"
           ".ch{animation:ch 4.2s steps(1) infinite}@keyframes ch{0%{opacity:.2}12%,85%{opacity:1}}")
    s = []
    for k, (h, col) in enumerate(zip(heights, scores)):
        s.append(f'<rect class="a wv" style="animation-delay:-{rng.uniform(0, .9):.2f}s" x="{2 + k * 10}" '
                 f'y="{52 - h / 2}" width="6" height="{h}" fill="{col}"/>')
    for k, col in enumerate([GOOD, GOOD, OK, GOOD, BAD, GOOD, GOOD]):
        s.append(f'<rect class="ch" style="animation-delay:{k * .25:.2f}s" x="{3 + k * 18}" y="112" width="14" '
                 f'height="14" fill="{col}"/>')
    return css, "".join(s)


def _quad_len(p0, c, p1, n=200):
    pts = [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0],
            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1]) for t in (i / n for i in range(n + 1))]
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


def illo_tcrx(a):
    base = 104
    xs = [6, 22, 55, 120]  # retry gaps 1 : 2 : 4
    arcs, lens, d = [], [], f"M{xs[0]} {base}"
    for x0, x1 in zip(xs, xs[1:]):
        c = ((x0 + x1) / 2, base - (x1 - x0) * 0.85)
        lens.append(_quad_len((x0, base), c, (x1, base)))
        d += f"Q{num(c[0])} {num(c[1])} {x1} {base}"
    total, travel = sum(lens), 0.72  # packet uses 72% of the loop, then rests on the check
    hits, acc = [], 0.0
    for L in lens:
        acc += L
        hits.append(acc / total * travel)
    D = 4.5
    css = (".hand{transform-origin:16.5px 16.5px;animation:hand 3s steps(12) infinite}"
           "@keyframes hand{to{transform:rotate(360deg)}}")
    s = []
    # schedule clock
    ring = ["...###...", ".##...##.", ".#.....#.", "#.......#", "#.......#", "#.......#", ".#.....#.",
            ".##...##.", "...###..."]
    s.append(f'<g transform="translate(90 0)"><path fill="{a}" d="{rects_to_d(bitmap_rects(ring, 3, 3, 3))}"/>'
             f'<rect class="hand" x="15" y="7" width="3" height="10" fill="{CREAM}"/>'
             f'<rect x="15" y="15" width="3" height="3" fill="{CREAM}"/></g>')
    # queued courses
    for k, w in enumerate([66, 52, 60]):
        s.append(f'<rect x="2" y="{4 + k * 13}" width="{w}" height="8" fill="{a}" opacity="{.85 - k * .25:.2f}"/>')
    s.append(f'<rect x="0" y="{base + 6}" width="130" height="2" fill="#3a2f5c"/>')
    s.append(f'<path d="{d}" fill="none" stroke="{a}" stroke-width="2.5" stroke-dasharray="3 4" opacity=".85"/>')
    xmark = ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"]
    for x, t in zip(xs[1:3], hits[:2]):
        s.append(f'<path fill="{BAD}" opacity=".35" d="{rects_to_d(bitmap_rects(xmark, x - 7, base - 7, 3))}">'
                 f'<animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" '
                 f'keyTimes="0;{t - .01:.3f};{t:.3f};{t + .08:.3f};1" values=".35;.35;1;.35;.35"/></path>')
    s.append(f'<path fill="{BAD}" opacity=".6" d="{rects_to_d(bitmap_rects(xmark, xs[0] - 7, base - 7, 3))}"/>')
    check = ["......#", ".....#.", "#...#..", ".#.#...", "..#...."]
    t = hits[2]
    s.append(f'<rect x="{xs[3] - 18}" y="{base - 15}" width="28" height="24" fill="{GOOD}" opacity="0">'
             f'<animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" '
             f'keyTimes="0;{t - .01:.3f};{t + .03:.3f};1" values="0;0;.3;0"/></rect>')
    s.append(f'<path fill="{GOOD}" d="{rects_to_d(bitmap_rects(check, xs[3] - 15, base - 9, 3))}"/>')
    s.append(f'<rect x="-4" y="-4" width="8" height="8" fill="{CREAM}">'
             f'<animateMotion path="{d}" dur="{D}s" repeatCount="indefinite" calcMode="linear" '
             f'keyPoints="0;1;1" keyTimes="0;{travel};1"/></rect>')
    return css, "".join(s)


# ------------------------------------------------------------------ headers + footer
SUN_CORE = ["...###...", "..#####..", "..#####..", "..#####..", "...###..."]
SUN_RAYS_STRAIGHT = [(0, 4), (4, 0), (4, 8), (8, 4)]
SUN_RAYS_DIAGONAL = [(1, 1), (1, 7), (7, 1), (7, 7)]


def sun_icon(x, y, p):
    """9x9 pixel sun whose straight and diagonal rays blink in turn."""
    ray = lambda cells: rects_to_d([(x + c * p, y + r * p, p, p) for r, c in cells])
    return (f'<path fill="#ffbd59" d="{rects_to_d(bitmap_rects(SUN_CORE, x, y + 2 * p, p))}"/>'
            f'<path class="ra" fill="#f8964e" d="{ray(SUN_RAYS_STRAIGHT)}"/>'
            f'<path class="rb" fill="#f8964e" d="{ray(SUN_RAYS_DIAGONAL)}"/>')


def header(slug, text):
    W, H, P = 1200, 64, 5
    tx, ty = 56, 14
    tw_ = text_w(text, P)
    s = [svg_open(W, H, text.title())]
    s.append("<style>.ra{animation:ra 1.2s steps(1) infinite}.rb{animation:rb 1.2s steps(1) infinite}"
             "@keyframes ra{0%{opacity:1}50%{opacity:.2}}@keyframes rb{0%{opacity:.2}50%{opacity:1}}"
             f"{REDUCED}</style>")
    s.append(f'<defs><linearGradient id="hg" x1="{tx}" y1="0" x2="{tx + tw_}" y2="0" gradientUnits="userSpaceOnUse">'
             '<stop offset="0" stop-color="#f0773a"/><stop offset="1" stop-color="#e0457b"/></linearGradient></defs>')
    s.append(sun_icon(2, 14, 4))
    s.append(f'<path fill="url(#hg)" d="{text_d(text, tx, ty, P)}"/>')
    x0 = tx + tw_ + 28
    n = int((W - 8 - x0) // 16)
    for i in range(n):
        op = 0.75 * (1 - i / max(1, n)) + 0.08
        s.append(f'<rect x="{num(x0 + i * 16)}" y="29" width="6" height="6" fill="#e0457b" opacity="{op:.2f}"/>')
    s.append("</svg>")
    write(f"h-{slug}.svg", "".join(s))


def footer():
    W, H, P = 1200, 150, 5
    rng = random.Random(77)
    s = [svg_open(W, H, "Thanks for stopping by. See you at dawn.")]
    s.append("<style>.st{animation:tw 3s ease-in-out infinite}@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}"
             ".glow{animation:g 4s ease-in-out infinite}@keyframes g{50%{opacity:.55}}"
             f"{REDUCED}</style>")
    s.append('<defs><clipPath id="f"><rect width="1200" height="150" rx="22"/></clipPath>'
             '<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0c24"/>'
             '<stop offset=".55" stop-color="#3a1d58"/><stop offset="1" stop-color="#cf4b5e"/></linearGradient></defs>')
    s.append('<g clip-path="url(#f)">')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#sk)"/>')
    for _ in range(40):
        x, y = rng.randrange(0, W, P), rng.randrange(5, 80, P)
        if 260 < x < 940 and 20 < y < 100:
            continue
        s.append(f'<rect class="st" style="animation-delay:-{rng.uniform(0, 3):.2f}s" x="{x}" y="{y}" '
                 f'width="{P}" height="{P}" fill="#fff3c4"/>')
    s.append(f'<g class="glow"><path fill="#ffd48a" fill-opacity=".3" d="{disc_cells(1060, 132, 30, 44, P, 50)}"/></g>')
    s.append(f'<path fill="#ffe08a" d="{disc_cells(1060, 132, -1, 30, P, 35)}"/>')
    hills = ridge([(0, 132), (150, 120), (330, 134), (520, 118), (700, 130), (880, 116), (1000, 138), (1120, 124),
                   (1200, 132)], W, P, 5, 4)
    s.append(f'<path fill="#150e2b" d="{ridge_d(hills, P, H)}"/>')
    t1, t2 = "THANKS FOR STOPPING BY", "SEE YOU AT DAWN"
    s.append(f'<path fill="#241238" d="{text_d(t1, (W - text_w(t1, 4)) / 2 + 4, 34 + 4, 4)}"/>')
    s.append(f'<path fill="{CREAM}" d="{text_d(t1, (W - text_w(t1, 4)) / 2, 34, 4)}"/>')
    s.append(f'<path fill="#ffbd59" d="{text_d(t2, (W - text_w(t2, 3)) / 2, 80, 3)}"/>')
    s.append("</g></svg>")
    write("footer.svg", "".join(s))


def main():
    print("writing assets/")
    banner()
    card("bedge", "BEDGE", "pdf reader that reads aloud",
         ["Local-first PDF reader. MuPDF renders in a", "Web Worker; text is split into sentences,",
          "read with neural TTS and highlighted live."],
         ["SolidJS", "TypeScript", "MuPDF", "Web Workers", "IndexedDB"], AMBER, illo_bedge,
         badge=("● live demo", GOOD), label="bedge: local-first PDF reader with sentence-by-sentence neural TTS")
    card("pixelverse", "PIXELVERSE", "r/place-style collaborative canvas",
         ["Shared real-time canvas split into services:", "Kafka carries pixel events, Hazelcast holds",
          "state and cooldowns, Socket.IO fans out."],
         ["Node.js", "Kafka", "Hazelcast", "Socket.IO", "PostgreSQL"], PINK, illo_pixelverse,
         label="pixelverse: real-time collaborative pixel canvas on Kafka and Hazelcast")
    card("streamflix", "STREAMFLIX", "polyglot microservices streaming",
         ["Auth in NestJS, transcoding in .NET, video", "management in Spring, a Node API gateway",
          "and a Next.js frontend. Work in progress."],
         ["NestJS", ".NET", "Spring", "Next.js", "Docker", "K8s"], VIOLET, illo_streamflix,
         badge=("wip", AMBER), label="StreamFlix: polyglot microservices video streaming platform")
    card("fantasticcode", "FANTASTICCODE", "cli harness for coding agents",
         ["Scriptable agent runner with pluggable model", "providers, a workspace-restricted toolset,",
          "and sessions you can resume or fork."],
         ["TypeScript", "Node.js", "LLM agents", "CLI"], TEAL, illo_fantasticcode,
         label="fantasticcode: scriptable CLI harness for coding agents")
    card("ailish", "AILISH", "ai pronunciation coach for android",
         ["Scores English pronunciation for Vietnamese", "learners: offline CMUdict phoneme alignment",
          "or Azure assessment. I led the team."],
         ["Flutter", "Dart", "Azure Speech", "Android"], SKY, illo_ailish,
         badge=("team lead", SKY), label="Ailish: AI pronunciation coach for Android")
    card("tcrx", "TCRX", "course registration that never gives up",
         ["Queues courses before registration opens,", "fires on schedule and retries with",
          "exponential backoff. Spring Modulith API."],
         ["React", "Spring Boot 3", "Java 21", "PostgreSQL"], CORAL, illo_tcrx,
         label="tcrx: course registration client with scheduling and exponential backoff")
    header("about", "ABOUT ME")
    header("projects", "FEATURED PROJECTS")
    header("toolbox", "TOOLBOX")
    header("activity", "ACTIVITY")
    footer()


if __name__ == "__main__":
    main()
