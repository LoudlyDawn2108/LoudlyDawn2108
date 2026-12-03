"""Pixel-art primitives shared by gen_assets.py: font, sprites, sky, bridge, panels."""
from __future__ import annotations

import math
import random

REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

INK = "#2b2140"
PAPER = "#fff8e7"
CREAM = "#fff4e2"
MUTED = "#7a6f96"
AMBER, PINK, VIOLET, TEAL = "#ffb454", "#ff6b9a", "#a78bfa", "#5eead4"
SKY, CORAL, MINT, BLUE = "#7dd3fc", "#ff8a65", "#34d399", "#60a5fa"
GOOD, OK, BAD = "#4ade80", "#facc15", "#f87171"
# Darker twins of the accents, readable as text on paper
DEEP = {AMBER: "#b45309", PINK: "#be185d", VIOLET: "#6d28d9", TEAL: "#0f766e", SKY: "#0369a1",
        CORAL: "#c2410c", MINT: "#047857", BLUE: "#1d4ed8", GOOD: "#15803d"}

# ------------------------------------------------------------------ font (5x7, accents sit above)
_FONT = {
    "A": ".###. #...# #...# ##### #...# #...# #...#", "B": "####. #...# #...# ####. #...# #...# ####.",
    "C": ".###. #...# #.... #.... #.... #...# .###.", "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####", "F": "##### #.... #.... ####. #.... #.... #....",
    "G": ".###. #...# #.... #.### #...# #...# .####", "H": "#...# #...# #...# ##### #...# #...# #...#",
    "I": ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.", "J": "..### ...#. ...#. ...#. ...#. #..#. .##..",
    "K": "#...# #..#. #.#.. ##... #.#.. #..#. #...#", "L": "#.... #.... #.... #.... #.... #.... #####",
    "M": "#...# ##.## #.#.# #.#.# #...# #...# #...#", "N": "#...# #...# ##..# #.#.# #..## #...# #...#",
    "O": ".###. #...# #...# #...# #...# #...# .###.", "P": "####. #...# #...# ####. #.... #.... #....",
    "Q": ".###. #...# #...# #...# #.#.# #..#. .##.#", "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "S": ".#### #.... #.... .###. ....# ....# ####.", "T": "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    "U": "#...# #...# #...# #...# #...# #...# .###.", "V": "#...# #...# #...# #...# #...# .#.#. ..#..",
    "W": "#...# #...# #...# #.#.# #.#.# #.#.# .#.#.", "X": "#...# #...# .#.#. ..#.. .#.#. #...# #...#",
    "Y": "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#..", "Z": "##### ....# ...#. ..#.. .#... #.... #####",
    "0": ".###. #...# #..## #.#.# ##..# #...# .###.", "1": "..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.",
    "2": ".###. #...# ....# ...#. ..#.. .#... #####", "3": "####. ....# ....# .###. ....# ....# ####.",
    "4": "...#. ..##. .#.#. #..#. ##### ...#. ...#.", "5": "##### #.... ####. ....# ....# #...# .###.",
    "6": ".###. #.... #.... ####. #...# #...# .###.", "7": "##### ....# ...#. ..#.. .#... .#... .#...",
    "8": ".###. #...# #...# .###. #...# #...# .###.", "9": ".###. #...# #...# .#### ....# ....# .###.",
    " ": "..... ..... ..... ..... ..... ..... .....", ".": "..... ..... ..... ..... ..... ..... ..#..",
    ",": "..... ..... ..... ..... ..... ..#.. .#...", "-": "..... ..... ..... .###. ..... ..... .....",
    ">": ".#... ..#.. ...#. ....# ...#. ..#.. .#...", "<": "...#. ..#.. .#... #.... .#... ..#.. ...#.",
    "_": "..... ..... ..... ..... ..... ..... #####", "!": "..#.. ..#.. ..#.. ..#.. ..#.. ..... ..#..",
    "'": "..#.. ..#.. ..... ..... ..... ..... .....", '"': ".#.#. .#.#. ..... ..... ..... ..... .....",
    "·": "..... ..... ..... ..#.. ..... ..... .....", "/": "....# ....# ...#. ..#.. .#... #.... #....",
    "+": "..... ..#.. ..#.. ##### ..#.. ..#.. .....", ":": "..... ..#.. ..... ..... ..... ..#.. .....",
    "?": ".###. #...# ....# ...#. ..#.. ..... ..#..", "(": "...#. ..#.. ..#.. ..#.. ..#.. ..#.. ...#.",
    ")": ".#... ..#.. ..#.. ..#.. ..#.. ..#.. .#...", "#": ".#.#. ##### .#.#. .#.#. .#.#. ##### .#.#.",
    "@": ".###. #...# #.### #.#.# #.### #.... .####", "&": ".##.. #..#. #.#.. .#... #.#.# #..#. .##.#",
    "%": "##..# ##.#. ...#. ..#.. .#... .#.## #..##", "=": "..... ..... ##### ..... ##### ..... .....",
    "×": "..... #...# .#.#. ..#.. .#.#. #...# .....", "▸": "..... .#... .##.. .###. .##.. .#... .....",
    "●": "..... .###. ##### ##### ##### .###. .....", "✓": "..... ....# ...## #.##. ###.. .#... .....",
    "/": "....# ....# ...#. ..#.. .#... #.... #....", "|": "..#.. ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    # Vietnamese: the accent rows sit above the cap height
    "Ê": "..#.. .#.#. ##### #.... ####. #.... #.... #.... #####",
    "Ò": ".#... ..#.. .###. #...# #...# #...# #...# #...# .###.",
    "Ó": "...#. ..#.. .###. #...# #...# #...# #...# #...# .###.",
    "Ố": "..#.# .#.#. .###. #...# #...# #...# #...# #...# .###.",
    "Õ": ".##.# #..#. .###. #...# #...# #...# #...# #...# .###.",
    "Á": "...#. ..#.. .###. #...# #...# ##### #...# #...# #...#",
    "Ô": "..#.. .#.#. .###. #...# #...# #...# #...# #...# .###.",
}
GLYPHS = {k: v.split() for k, v in _FONT.items()}
ADV = 6


def num(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def rects_to_d(rects) -> str:
    return "".join(f"M{num(x)} {num(y)}h{num(w)}v{num(h)}h{num(-w)}z" for x, y, w, h in rects)


def bitmap_rects(rows, x0, y0, p, on="#"):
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
        rows = GLYPHS.get(ch) or GLYPHS["?"]
        out += bitmap_rects(rows, x0 + i * ADV * p, y0 - (len(rows) - 7) * p, p)
    return out


def text_d(text, x0, y0, p) -> str:
    return rects_to_d(text_rects(text, x0, y0, p))


def text_w(text, p) -> float:
    return (len(text) * ADV - 1) * p


def ptext(text, x, y, p, fill, shadow=None, off=None, cls="", anchor="start"):
    """Pixel text, optionally with a hard drop shadow. anchor: start | middle | end."""
    if anchor == "middle":
        x -= text_w(text, p) / 2
    elif anchor == "end":
        x -= text_w(text, p)
    off = off if off is not None else max(2, p // 2 + 1)
    c = f' class="{cls}"' if cls else ""
    out = ""
    if shadow:
        out += f'<path{c} fill="{shadow}" d="{text_d(text, x + off, y + off, p)}"/>'
    return out + f'<path{c} fill="{fill}" d="{text_d(text, x, y, p)}"/>'


def svg_open(w, h, label, extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{esc(label)}"{extra}><title>{esc(label)}</title>')


# ------------------------------------------------------------------ cells and sprites
def cells_to_rects(cells, p, ox=0, oy=0):
    rows = {}
    for gx, gy in cells:
        rows.setdefault(gy, []).append(gx)
    out = []
    for gy, xs in rows.items():
        xs.sort()
        s = prev = xs[0]
        for x in xs[1:] + [None]:
            if x is not None and x == prev + 1:
                prev = x
                continue
            out.append((ox + s * p, oy + gy * p, (prev - s + 1) * p, p))
            if x is not None:
                s = prev = x
    return out


def sprite(rows, pal, x, y, p, outline=None):
    """Draw a palette-indexed bitmap. outline: colour of a 1-cell sticker border."""
    by = {}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in pal:
                by.setdefault(ch, set()).add((c, r))
    out = []
    if outline:
        solid = set().union(*by.values())
        ring = {(c + dx, r + dy) for c, r in solid for dx in (-1, 0, 1) for dy in (-1, 0, 1)} - solid
        out.append(f'<path fill="{outline}" d="{rects_to_d(cells_to_rects(ring, p, x, y))}"/>')
    for ch, cells in by.items():
        out.append(f'<path fill="{pal[ch]}" d="{rects_to_d(cells_to_rects(cells, p, x, y))}"/>')
    return "".join(out)


ROOSTER_PAL = {"c": "#e5383b", "C": "#a4161a", "y": "#ffc43d", "e": "#160f24", "h": "#f9a03f",
               "H": "#e0612b", "B": "#b5361f", "D": "#7a2416", "t": "#16261f", "g": "#2f8f5b",
               "l": "#f2a23a", "w": "#fff4e2", "k": "#ffd23f", "K": "#d99a00", "z": "#160f24"}
ROOSTER = [
    ".........c.c....",
    "........cccc....",
    ".tt.....hhhh....",
    "t..t...hhhehyy..",
    "t.gg.t.hhhhhy...",
    ".tggt.tHHhCC....",
    ".tgggttHHHC.....",
    "..tgggHHHH......",
    "..ttggBHHHB.....",
    "...ttBBBBBBBB...",
    "...tBBDDDDBBBB..",
    "....BDDDDDBBBB..",
    ".....BDDDBBBBB..",
    "......BBBBBBB...",
    ".......l..l.....",
    "......ll.ll.....",
]
ROOSTER_CROW = [
    "..........c.c...",
    ".........cccc.y.",
    ".tt......hhhhy..",
    "t..t....hhhehh..",
    "t.gg.t..hhhhhyy.",
    ".tggt.tHHHhCC...",
    ".tgggttHHHC.....",
    "..tgggHHHH......",
    "..ttggBHHHB.....",
    "...ttBBBBBBBB...",
    "...tBBDDDDBBBB..",
    "....BDDDDDBBBB..",
    ".....BDDDBBBBB..",
    "......BBBBBBB...",
    ".......l..l.....",
    "......ll.ll.....",
]
ROOSTER_SLEEP = [
    "................",
    "................",
    ".tt.............",
    "t..t.....c.c....",
    "t.gg.t..cccc....",
    ".tggt.t.hhhh....",
    ".tgggt.hhhhhy...",
    "..tgggHhzzhh....",
    "..ttggBHHCCH....",
    "...ttBBBBBBBB...",
    "...tBBDDDDBBBB..",
    "....BDDDDDBBBB..",
    ".....BDDDBBBBB..",
    "......BBBBBBB...",
    "................",
    "................",
]
HARD_HAT = [
    "........kkkk....",
    ".......kkkkkk...",
    "......KKKKKKKK..",
]


def rooster(x, y, p, pose="stand", hat=False, outline=None):
    rows = {"stand": ROOSTER, "crow": ROOSTER_CROW, "sleep": ROOSTER_SLEEP}[pose]
    if hat:  # paint the helmet over the comb, keep everything else (tail tips included)
        rows = [r.replace("c", ".") for r in rows]
        top = next(i for i, r in enumerate(rows) if "h" in r)
        start = max(0, top - 2)
        for i, hrow in enumerate(HARD_HAT):
            r = start + i - 1
            if 0 <= r < len(rows):
                rows[r] = "".join(hc if hc != "." else rc for hc, rc in zip(hrow, rows[r]))
    return sprite(rows, ROOSTER_PAL, x, y, p, outline)


# ------------------------------------------------------------------ sky
def sky(uid, bands, x, w, y_end, p):
    """Flat colour bands with a 2-cell checkerboard dither at each boundary."""
    out = ["<defs>"]
    for k in range(1, len(bands)):
        col = bands[k][1]
        out.append(f'<pattern id="{uid}{k}" width="{2 * p}" height="{2 * p}" patternUnits="userSpaceOnUse">'
                   f'<rect width="{p}" height="{p}" fill="{col}"/><rect x="{p}" y="{p}" width="{p}" height="{p}" '
                   f'fill="{col}"/></pattern>')
    out.append("</defs>")
    for k, (y, col) in enumerate(bands):
        ye = bands[k + 1][0] if k + 1 < len(bands) else y_end
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{ye - y}" fill="{col}"/>')
    for k in range(1, len(bands)):
        out.append(f'<rect x="{x}" y="{bands[k][0] - 2 * p}" width="{w}" height="{2 * p}" fill="url(#{uid}{k})"/>')
    return "".join(out)


def disc(cx, cy, r0, r1, p):
    cells = set()
    span = int(r1) + p
    for gy in range(int(cy - span) // p, int(cy + span) // p + 1):
        for gx in range(int(cx - span) // p, int(cx + span) // p + 1):
            d = math.hypot(gx * p + p / 2 - cx, gy * p + p / 2 - cy)
            if r0 < d <= r1:
                cells.add((gx, gy))
    return rects_to_d(cells_to_rects(cells, p))


def stars(rng, n, box, p, keep_out=(), color="#fff3c4", big=0.15):
    x0, y0, x1, y1 = box
    out = []
    while len(out) < n:
        x, y = rng.randrange(x0, x1, p), rng.randrange(y0, y1, p)
        if any(a <= x <= c and b <= y <= d for a, b, c, d in keep_out):
            continue
        rects = [(x - p, y, 3 * p, p), (x, y - p, p, 3 * p)] if rng.random() < big else [(x, y, p, p)]
        out.append(f'<path class="tw" style="animation-delay:-{rng.uniform(0, 3.5):.2f}s;'
                   f'animation-duration:{rng.uniform(2.4, 4.6):.2f}s" fill="{color}" d="{rects_to_d(rects)}"/>')
    return "".join(out)


TWINKLE_CSS = ".tw{animation:tw 3.2s ease-in-out infinite}@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}"

CLOUD = ["......###.........", "....#######..##...", "..############....", ".###############..",
         "##################"]
CLOUD_S = ["....####....", "..########..", ".##########.", "############"]


def cloud(rows, x, y, p, shades):
    out = []
    n = len(rows)
    for r, row in enumerate(rows):
        col = shades[min(len(shades) - 1, round(r * (len(shades) - 1) / max(1, n - 1)))]
        out.append(f'<path fill="{col}" d="{rects_to_d(bitmap_rects([row], x, y + r * p, p))}"/>')
    return "".join(out)


# ------------------------------------------------------------------ Hanoi rooftops
def tube_houses(rng, x0, x1, base, p, hmin, hmax, body, tank=None, window=None, lit=0.0):
    """Narrow 'nha ong' tube houses with rooftop water tanks and antennas."""
    out_body, out_tank, out_win = [], [], []
    x = x0
    while x < x1:
        w = rng.randint(4, 8) * p
        h = rng.randint(hmin, hmax) * p
        top = base - h
        out_body.append((x, top, w, h))
        if rng.random() < .35:
            out_body.append((x + p, top - p, w - 2 * p, p))  # parapet
        if tank and rng.random() < .45:
            tx = x + rng.randint(1, max(1, w // p - 3)) * p
            out_tank.append((tx, top - 3 * p, 2 * p, 2 * p))
            out_tank.append((tx, top - p, p, p))
        elif rng.random() < .3:
            out_body.append((x + w // 2, top - 4 * p, p, 4 * p))  # antenna
        if window:
            for wy in range(top + 2 * p, base - 2 * p, 3 * p):
                for wx in range(x + p, x + w - p, 2 * p):
                    if rng.random() < lit:
                        out_win.append((wx, wy, p, p))
        x += w
    s = f'<path fill="{body}" d="{rects_to_d(out_body)}"/>'
    if tank:
        s += f'<path fill="{tank}" d="{rects_to_d(out_tank)}"/>'
    if window and out_win:
        s += f'<path fill="{window}" d="{rects_to_d(out_win)}"/>'
    return s


# ------------------------------------------------------------------ Long Bien bridge
def bridge(uid, x0, x1, deck_y, span, hump, end_h, p, pal, water_y, pier_depth=40):
    """Humped steel truss spans filled with a diamond lattice, on stone piers.

    Returns layers so a caller can slide a train between the lattice and the frame."""
    lat = 8
    xs = [(i, i) for i in range(lat)] + [(i, lat - 1 - i) for i in range(lat)]
    defs = (f'<pattern id="{uid}lat" width="{lat * p}" height="{lat * p}" patternUnits="userSpaceOnUse">'
            f'<path fill="{pal["truss"]}" d="{rects_to_d(cells_to_rects(set(xs), p))}"/></pattern>')
    gdeck = deck_y // p
    body, chord, posts, piers, pier_hi = [], [], [], [], []
    for s0 in range(x0, x1, span):
        a, n = s0 // p, span // p
        tops = [gdeck - round((end_h + (hump - end_h) * math.sin(math.pi * i / n)) / p) for i in range(n + 1)]
        for i in range(n):
            body.append(((a + i) * p, tops[i] * p, p, (gdeck - tops[i]) * p))
        for i in range(n + 1):
            lo = min(tops[i], tops[i - 1] if i else tops[i])
            hi = max(tops[i], tops[i - 1] if i else tops[i])
            chord.append(((a + i) * p, lo * p, p, (hi - lo + 2) * p))
        for i in list(range(0, n, lat)) + [n]:
            posts.append(((a + i) * p, tops[i] * p, p, (gdeck - tops[i]) * p))
        h = water_y - deck_y - 3 * p + pier_depth
        piers.append((s0 - 2 * p, deck_y + 3 * p, 5 * p, h))
        pier_hi.append((s0 - 2 * p, deck_y + 3 * p, p, h))
    return {
        "defs": defs,
        "piers": (f'<path fill="{pal["pier"]}" d="{rects_to_d(piers)}"/>'
                  f'<path fill="{pal["pier_hi"]}" d="{rects_to_d(pier_hi)}"/>'),
        "lattice": f'<path fill="url(#{uid}lat)" d="{rects_to_d(body)}"/>',
        "frame": (f'<path fill="{pal["truss"]}" d="{rects_to_d(posts)}"/>'
                  f'<path fill="{pal["chord"]}" d="{rects_to_d(chord)}"/>'
                  f'<rect x="{x0}" y="{deck_y}" width="{x1 - x0}" height="{3 * p}" fill="{pal["deck"]}"/>'
                  f'<rect x="{x0}" y="{deck_y + 3 * p}" width="{x1 - x0}" height="{p}" fill="{pal["chord"]}"/>'),
    }


def train(x, deck_y, p, cars=5, body="#2c4f91", stripe="#e9eef7", window="#ffd27a", roof="#1d2b4f"):
    """A Vietnam Railways-ish passenger train sitting on the deck, facing right."""
    rects = {"#c0392b": [], body: [], stripe: [], window: [], roof: [], "#14101f": []}  # loco first, so its window shows
    cw, ch = 20, 7  # car size in cells
    for k in range(cars):
        cx = x + k * (cw + 1) * p
        top = deck_y - ch * p
        rects[roof].append((cx + p, top, (cw - 2) * p, p))
        rects[body].append((cx, top + p, cw * p, (ch - 2) * p))
        rects[stripe].append((cx, top + 4 * p, cw * p, p))
        for wx in range(2, cw - 2, 3):
            rects[window].append((cx + wx * p, top + 2 * p, 2 * p, p))
        rects["#14101f"].append((cx + 2 * p, deck_y - p, 3 * p, p))
        rects["#14101f"].append((cx + (cw - 5) * p, deck_y - p, 3 * p, p))
    lx = x + cars * (cw + 1) * p
    top = deck_y - ch * p
    loco = ["..#########.....", ".###########....", "##############..", "###############.",
            "################", "################"]
    rects["#c0392b"] = bitmap_rects(loco, lx, top + p, p)
    rects[window].append((lx + 12 * p, top + 2 * p, 2 * p, p))
    rects[stripe].append((lx, top + 4 * p, 16 * p, p))
    rects["#14101f"] += [(lx + 2 * p, deck_y - p, 3 * p, p), (lx + 10 * p, deck_y - p, 3 * p, p)]
    return "".join(f'<path fill="{c}" d="{rects_to_d(r)}"/>' for c, r in rects.items() if r)


# ------------------------------------------------------------------ paper panels
def paper_panel(w, h, p=4, fill=PAPER, ink=INK):
    """Cream panel with a hard pixel shadow, a 1-cell ink border and notched corners."""
    sh = 2 * p
    out = [f'<path fill="{ink}" opacity=".85" d="{rects_to_d([(sh + p, sh, w - sh - 2 * p, p), (sh, sh + p, w - sh, h - sh - 2 * p), (sh + p, h - p, w - sh - 2 * p, p)])}"/>']
    iw, ih = w - sh, h - sh
    out.append(f'<path fill="{fill}" d="{rects_to_d([(p, p, iw - 2 * p, ih - 2 * p)])}"/>')
    border = [(2 * p, 0, iw - 4 * p, p), (2 * p, ih - p, iw - 4 * p, p), (0, 2 * p, p, ih - 4 * p),
              (iw - p, 2 * p, p, ih - 4 * p), (p, p, p, p), (iw - 2 * p, p, p, p), (p, ih - 2 * p, p, p),
              (iw - 2 * p, ih - 2 * p, p, p)]
    out.append(f'<path fill="{ink}" d="{rects_to_d(border)}"/>')
    inner = [(3 * p, 3 * p, iw - 6 * p, 1), (3 * p, ih - 3 * p - 1, iw - 6 * p, 1)]
    out.append(f'<path fill="{ink}" opacity=".2" d="{rects_to_d(inner)}"/>')
    return "".join(out), iw, ih


def screen(x, y, w, h, p=4, fill="#17112e", ink=INK):
    """Dark 'window' for an animation, with notched corners and a dot grid."""
    dots = "".join(f'<rect x="{num(gx)}" y="{num(gy)}" width="2" height="2"/>'
                   for gx in range(x + 12, x + w - 6, 16) for gy in range(y + 12, y + h - 6, 16))
    return (f'<path fill="{ink}" d="{rects_to_d([(x + p, y, w - 2 * p, h), (x, y + p, w, h - 2 * p)])}"/>'
            f'<rect x="{x + p}" y="{y + p}" width="{w - 2 * p}" height="{h - 2 * p}" fill="{fill}"/>'
            f'<g fill="#ffffff" opacity=".05">{dots}</g>')


def pbadge(x, y, text, color, dot=False, p=2, fill=None):
    """Pixel badge: outlined box with pixel text. Returns (svg, width)."""
    tw_ = text_w(text, p)
    pad = 4 * p
    w = tw_ + 2 * pad + (6 * p if dot else 0)
    h = 7 * p + 2 * pad
    out = [f'<rect x="{num(x)}" y="{y}" width="{num(w)}" height="{h}" fill="{fill or color}" fill-opacity="{1 if fill else .16}"/>',
           f'<path fill="{color}" d="{rects_to_d([(x, y, w, p), (x, y + h - p, w, p), (x, y, p, h), (x + w - p, y, p, h)])}"/>']
    tx = x + pad
    if dot:
        out.append(f'<rect class="pulse" x="{num(tx)}" y="{y + pad + p}" width="{4 * p}" height="{5 * p}" fill="{color}"/>')
        tx += 6 * p
    out.append(f'<path fill="{color}" d="{text_d(text, tx, y + pad, p)}"/>')
    return "".join(out), w


PULSE_CSS = ".pulse{animation:pl 1.6s steps(2) infinite}@keyframes pl{0%{opacity:1}50%{opacity:.2}}"


def wrap(text, width_chars):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) > width_chars:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    if cur:
        lines.append(cur)
    return lines
