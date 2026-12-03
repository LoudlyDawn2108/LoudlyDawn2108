"""Small looping animations shown inside each project's dark screen."""
from __future__ import annotations

import math
import random

from pixel import (AMBER, BAD, CREAM, GOOD, OK, PINK, SKY, TEAL, VIOLET, bitmap_rects, num, rects_to_d,
                   text_d)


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


def illo_provibe(a):
    """Three people's drafts sync into one database; the third hits a conflict, gets resolved, then lands."""
    D = 7
    lanes = [(22, AMBER), (112, TEAL), (202, PINK)]
    css = [
        f".da{{animation:da {D}s linear infinite}}@keyframes da{{0%{{transform:translateX(0);opacity:0}}"
        "4%{opacity:1}28%{transform:translateX(150px);opacity:1}31%,100%{transform:translateX(150px);opacity:0}}",
        f".db{{animation:db {D}s linear infinite}}@keyframes db{{0%,16%{{transform:translateX(0);opacity:0}}"
        "20%{opacity:1}44%{transform:translateX(150px);opacity:1}47%,100%{transform:translateX(150px);opacity:0}}",
        f".dc{{animation:dc {D}s linear infinite}}@keyframes dc{{0%,36%{{transform:translateX(0);opacity:0}}"
        "40%{transform:translateX(0);opacity:1}50%,68%{transform:translateX(72px)}"
        "82%{transform:translateX(150px);opacity:1}85%,100%{transform:translateX(150px);opacity:0}}",
        f".red{{animation:red {D}s steps(1) infinite}}@keyframes red{{0%{{opacity:0}}50%{{opacity:1}}56%{{opacity:.3}}"
        "60%{opacity:1}64%{opacity:.3}68%,100%{opacity:0}}",
        f".bang{{animation:bang {D}s steps(1) infinite}}@keyframes bang{{0%{{opacity:0}}50%{{opacity:1}}62%,100%{{opacity:0}}}}",
        f".ok{{animation:ok {D}s steps(1) infinite}}@keyframes ok{{0%{{opacity:0}}62%{{opacity:1}}78%,100%{{opacity:0}}}}",
        f".dbg{{animation:dbg {D}s ease-out infinite}}@keyframes dbg{{0%,27%{{opacity:0}}30%{{opacity:.5}}38%,43%{{opacity:0}}"
        "46%{opacity:.5}54%,81%{opacity:0}84%{opacity:.6}94%,100%{opacity:0}}",
    ]
    s = []
    head = [".###.", "#####", "#####", ".###."]
    body = [".###.", "#####", "#####"]
    doc = rects_to_d([(0, 0, 12, 16), (12, 4, 4, 12)])
    for i, (y, col) in enumerate(lanes):
        s.append(f'<path fill="{col}" d="{rects_to_d(bitmap_rects(head, 2, y - 18, 4) + bitmap_rects(body, 2, y + 2, 4))}"/>')
        s.append(f'<path d="M34 {y}H196" stroke="#3a2f5c" stroke-width="2" stroke-dasharray="4 5"/>')
        s.append(f'<g class="{("da", "db", "dc")[i]}"><g transform="translate(38 {y - 8})">'
                 f'<path fill="{CREAM}" d="{doc}"/><rect x="2" y="5" width="8" height="2" fill="#8f83b0"/>'
                 f'<rect x="2" y="9" width="10" height="2" fill="#8f83b0"/><rect width="12" height="3" fill="{col}"/>'
                 + (f'<path class="red" fill="{BAD}" d="{doc}"/>' if i == 2 else "") + "</g></g>")
    y = lanes[2][0]
    bang = bitmap_rects(["#", "#", "#", ".", "#"], 117, y - 37, 3)
    check = bitmap_rects(["....#", "...#.", "#.#..", ".#..."], 111, y - 35, 3)
    s.append(f'<g class="bang"><rect x="106" y="{y - 42}" width="26" height="26" fill="{BAD}"/>'
             f'<path fill="{CREAM}" d="{rects_to_d(bang)}"/></g>')
    s.append(f'<g class="ok"><rect x="106" y="{y - 42}" width="26" height="26" fill="{GOOD}"/>'
             f'<path fill="#0d2a1c" d="{rects_to_d(check)}"/></g>')
    # database
    s.append(f'<rect class="dbg" x="192" y="-6" width="78" height="236" fill="{a}" opacity="0"/>')
    s.append(f'<rect x="200" y="14" width="62" height="196" fill="#123a30"/>'
             f'<rect x="206" y="8" width="50" height="6" fill="{a}"/><rect x="200" y="14" width="62" height="10" fill="{a}"/>'
             f'<rect x="200" y="78" width="62" height="4" fill="{a}" opacity=".55"/>'
             f'<rect x="200" y="146" width="62" height="4" fill="{a}" opacity=".55"/>'
             f'<rect x="206" y="210" width="50" height="6" fill="#123a30"/>')
    s.append(f'<path fill="{a}" d="{text_d("DB", 209, 100, 4)}"/>')
    return "".join(css), "".join(s)


def illo_jobup(a):
    """A tiny admin dashboard: KPI tiles, a chart drawing itself, and a notification bell."""
    D = 6
    css = (f".kp{{transform-origin:0 100%;animation:kp {D}s ease-out infinite}}"
           "@keyframes kp{0%{transform:scaleY(.15)}25%,88%{transform:scaleY(1)}100%{transform:scaleY(.15)}}"
           f".ln{{stroke-dasharray:300;animation:ln {D}s ease-in-out infinite}}"
           "@keyframes ln{0%{stroke-dashoffset:300}45%,88%{stroke-dashoffset:0}100%{stroke-dashoffset:300}}"
           f".bell{{transform-origin:50% 0;animation:ring {D}s ease-in-out infinite}}"
           "@keyframes ring{0%,50%,70%,100%{transform:rotate(0)}54%{transform:rotate(16deg)}58%{transform:rotate(-14deg)}"
           "62%{transform:rotate(10deg)}66%{transform:rotate(-6deg)}}"
           f".nb{{transform-origin:50% 50%;animation:nb {D}s ease-out infinite}}"
           "@keyframes nb{0%,52%{transform:scale(0)}58%{transform:scale(1.3)}62%,92%{transform:scale(1)}100%{transform:scale(0)}}")
    s = [f'<rect x="1" y="1" width="268" height="238" fill="#0b0817" stroke="{a}" stroke-opacity=".5" stroke-width="2"/>',
         '<rect x="2" y="2" width="266" height="20" fill="#1e1838"/>',
         '<rect x="2" y="22" width="40" height="216" fill="#151029"/>']
    for k in range(5):
        s.append(f'<rect x="10" y="{36 + k * 18}" width="24" height="6" fill="{a if k == 0 else "#3a2f5c"}"/>')
    for i, col in enumerate([PINK, AMBER, TEAL]):
        s.append(f'<rect x="{8 + i * 10}" y="9" width="6" height="6" fill="{col}"/>')
    # KPI tiles
    for i, (col, h) in enumerate([(a, 30), (TEAL, 22), (AMBER, 26)]):
        x = 54 + i * 70
        s.append(f'<rect x="{x}" y="32" width="62" height="48" fill="#1b1435"/>'
                 f'<rect x="{x + 8}" y="40" width="30" height="4" fill="#8f83b0"/>'
                 f'<rect class="a kp" style="animation-delay:{i * .15:.2f}s" x="{x + 8}" y="{72 - h}" width="10" height="{h}" fill="{col}"/>'
                 f'<rect class="a kp" style="animation-delay:{i * .15 + .1:.2f}s" x="{x + 22}" y="{72 - h + 8}" width="10" height="{h - 8}" fill="{col}" opacity=".6"/>'
                 f'<rect class="a kp" style="animation-delay:{i * .15 + .2:.2f}s" x="{x + 36}" y="{72 - h + 4}" width="10" height="{h - 4}" fill="{col}" opacity=".35"/>')
    # line chart
    s.append('<rect x="54" y="92" width="202" height="134" fill="#1b1435"/>')
    for gy in (120, 150, 180, 210):
        s.append(f'<rect x="62" y="{gy}" width="186" height="1" fill="#2e2650"/>')
    pts = "62,206 88,190 114,196 140,168 166,174 192,140 218,148 244,112"
    s.append(f'<polyline class="ln" points="{pts}" fill="none" stroke="{a}" stroke-width="3" stroke-linejoin="round"/>')
    # bell + badge in the title bar
    bell = ["..#..", ".###.", ".###.", "#####", "..#.."]
    s.append(f'<g class="a bell"><path fill="{CREAM}" d="{rects_to_d(bitmap_rects(bell, 240, 5, 2))}"/></g>')
    s.append(f'<rect class="a nb" x="247" y="3" width="8" height="8" fill="{BAD}"/>')
    return css, "".join(s)
