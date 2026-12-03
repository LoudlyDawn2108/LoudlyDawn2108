#!/usr/bin/env python3
"""A day in Hanoi, from dawn to night: the pixel art behind the profile README.

    python3 tools/gen_assets.py        # rewrites every SVG in assets/

Every image is plain SVG built from pixel rects and animated with CSS and SMIL.
No fonts, no scripts, no network requests, so it renders the same inside
GitHub's <img> sandbox. Shapes live in pixel.py, the project animations in illos.py.
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from illos import (illo_ailish, illo_bedge, illo_fantasticcode, illo_jobup, illo_pixelverse,  # noqa: E402
                   illo_provibe, illo_streamflix, illo_tcrx)
from pixel import *  # noqa: E402,F403

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
BASE_CSS = ".a{transform-box:fill-box}" + PULSE_CSS + TWINKLE_CSS
BLINK_CSS = ".blink{animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}"


def write(name, parts):
    svg = "".join(parts)
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"  {name:<24} {len(svg.encode()) / 1024:6.1f} KB")


def seed(text):
    return sum(ord(c) * (i + 1) for i, c in enumerate(text))


def typing(phrases, x, y, p, color, cursor, prompt_color):
    """Phrases typed and erased in a loop (SMIL, discrete steps)."""
    x0 = x + 2 * ADV * p
    tc, hold, te, gap = 0.07, 1.9, 0.03, 0.4
    per, allev, t = [], [], 0.0
    for ph in phrases:
        n, step = len(ph), ADV * p
        ev = [(t + k * tc, k * step) for k in range(1, n + 1)]
        e0 = t + n * tc + hold
        ev += [(e0 + k * te, (n - k) * step) for k in range(1, n + 1)]
        per.append(ev)
        allev += ev
        t = e0 + n * te + gap
    T = t

    def smil(ev, base):
        return (";".join(["0"] + [f"{a / T:.4f}" for a, _ in ev]),
                ";".join([num(base)] + [num(base + v) for _, v in ev]))

    out = [f'<path fill="{prompt_color}" d="{text_d(">", x, y, p)}"/>', "<defs>"]
    for i, ev in enumerate(per):
        kt, vals = smil(ev, 0)
        out.append(f'<clipPath id="ty{i}"><rect x="{x0}" y="{y - 3 * p}" height="{10 * p}" width="0">'
                   f'<animate attributeName="width" dur="{T:.2f}s" repeatCount="indefinite" calcMode="discrete" '
                   f'keyTimes="{kt}" values="{vals}"/></rect></clipPath>')
    out.append("</defs>")
    for i, ph in enumerate(phrases):
        out.append(f'<g clip-path="url(#ty{i})"><path fill="{color}" d="{text_d(ph, x0, y, p)}"/></g>')
    kt, xs = smil(sorted(allev), x0)
    out.append(f'<rect x="{x0}" y="{y}" width="{4 * p}" height="{7 * p}" fill="{cursor}">'
               f'<animate attributeName="x" dur="{T:.2f}s" repeatCount="indefinite" calcMode="discrete" '
               f'keyTimes="{kt}" values="{xs}"/>'
               '<animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/>'
               "</rect>")
    return "".join(out)


def clock(x, y, time, p=4, label=None):
    """Little LED clock plate. The colon blinks."""
    w = text_w(time, p) + 6 * p
    h = 13 * p + (9 if label else 0)
    hh, mm = time.split(":")
    out = [f'<path fill="{INK}" d="{rects_to_d([(x + p, y, w - 2 * p, h), (x, y + p, w, h - 2 * p)])}"/>',
           f'<rect x="{x + p}" y="{y + p}" width="{w - 2 * p}" height="{h - 2 * p}" fill="#140f26"/>',
           f'<path fill="#ffcf6e" d="{text_d(hh + " " + mm, x + 3 * p, y + 3 * p, p)}"/>',
           f'<path class="blink" fill="#ffcf6e" d="{text_d(":", x + 3 * p + 2 * ADV * p, y + 3 * p, p)}"/>']
    if label:
        out.append(f'<path fill="#a99bd1" d="{text_d(label, x + w / 2 - text_w(label, 2) / 2, y + 10 * p + 4, 2)}"/>')
    return "".join(out), w, h


BIRD_UP = ["#.....#", ".#...#.", "..#.#..", "...#..."]
BIRD_DN = [".......", "...#...", ".##.##.", "#.....#"]
BANANA = ["...g......g...", "..ggg....ggg..", ".gg.gg..gg.gg.", "gg...gggg...gg", "g.....gg.....g",
          "......tt......", "......tt......", "......tt......", "......tt......"]
BOAT = ["......n.......", ".....nnn......", "....nnnnn.....", ".....bbb......", ".....bbb...p..",
        "hhhhhhhhhhhhp.", ".hhhhhhhhhhh..", "..hhhhhhhhh..."]


# ------------------------------------------------------------------ 05:30 hero
def hero():
    W, H, P = 1200, 450, 3
    HZ, DECK = 300, 285
    rng = random.Random(530)
    s = [svg_open(W, H, "05:30 in Hanoi: sunrise behind Long Bien Bridge, a train crossing the Red River and a "
                        "rooster crowing on a riverbank post. Good morning, I'm LoudlyDawn.")]
    s.append("<style>" + BASE_CSS + BLINK_CSS + """
.sun{animation:rise 7s cubic-bezier(.2,.7,.2,1) both}@keyframes rise{from{transform:translateY(110px)}to{transform:none}}
.halo{animation:glow 4s ease-in-out infinite}@keyframes glow{0%,100%{opacity:.55}50%{opacity:1}}
.drift{animation:drift linear infinite}@keyframes drift{from{transform:translateX(0)}to{transform:translateX(-1560px)}}
.train{animation:train 18s linear infinite}@keyframes train{from{transform:translateX(-420px)}to{transform:translateX(1260px)}}
.bob{animation:bob 3.2s ease-in-out infinite}@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(3px)}}
.sail{animation:sail 50s linear infinite alternate}@keyframes sail{from{transform:translateX(0)}to{transform:translateX(-220px)}}
.ref{animation:shim 2.6s ease-in-out infinite}@keyframes shim{0%,100%{opacity:.95;transform:translateX(0)}50%{opacity:.35;transform:translateX(6px)}}
.night{animation:night 6s ease-out both}@keyframes night{from{opacity:.6}to{opacity:0}}
.ltr{animation:drop .7s cubic-bezier(.3,1.7,.5,1) both}@keyframes drop{from{transform:translateY(-28px);opacity:0}to{transform:none;opacity:1}}
.cA{animation:ca 5s steps(1) infinite}@keyframes ca{0%{opacity:1}60%{opacity:0}92%{opacity:1}}
.cB{animation:cb 5s steps(1) infinite}@keyframes cb{0%{opacity:0}60%{opacity:1}92%{opacity:0}}
.fa{animation:fa .5s steps(1) infinite}.fb{animation:fb .5s steps(1) infinite}
@keyframes fa{0%{opacity:1}50%{opacity:0}}@keyframes fb{0%{opacity:0}50%{opacity:1}}
""" + REDUCED + "</style>")
    s.append(f'<defs><clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>'
             f'<clipPath id="water"><rect y="{HZ}" width="{W}" height="{H - HZ}"/></clipPath>'
             '<linearGradient id="ng" x1="0" y1="62" x2="0" y2="125" gradientUnits="userSpaceOnUse">'
             '<stop offset="0" stop-color="#fff7e0"/><stop offset=".55" stop-color="#ffd59a"/>'
             '<stop offset="1" stop-color="#ff9c6a"/></linearGradient></defs>')
    s.append('<g clip-path="url(#frame)">')
    s.append(sky("hs", [(0, "#1b1640"), (36, "#2a1a52"), (72, "#45205f"), (105, "#6a2a66"), (135, "#93355f"),
                        (162, "#bd4a5c"), (189, "#dc6553"), (213, "#ee864f"), (237, "#f8a755"), (258, "#ffc565"),
                        (279, "#ffdb86")], 0, W, HZ, P))
    s.append(stars(rng, 34, (0, 3, W, 96), P, keep_out=[(50, 20, 700, 200), (980, 10, 1200, 110)]))
    SX, SY, SR = 810, 300, 66
    s.append('<g class="sun"><g class="halo">'
             f'<path fill="#ffe3a0" fill-opacity=".16" d="{disc(SX, SY, SR + 18, SR + 40, P)}"/>'
             f'<path fill="#ffe3a0" fill-opacity=".32" d="{disc(SX, SY, SR, SR + 18, P)}"/></g>'
             f'<path fill="#ffc35e" d="{disc(SX, SY, SR * .8, SR, P)}"/>'
             f'<path fill="#ffe08a" d="{disc(SX, SY, SR * .55, SR * .8, P)}"/>'
             f'<path fill="#fff6d8" d="{disc(SX, SY, -1, SR * .55, P)}"/></g>')
    for rows, y, p, dur, delay in [(CLOUD, 108, 5, 100, 22), (CLOUD_S, 66, 4, 130, 75), (CLOUD_S, 150, 4, 85, 50)]:
        s.append(f'<g class="drift" style="animation-duration:{dur}s;animation-delay:-{delay}s">'
                 f'{cloud(rows, 1240, y, p, ["#ffd9c2", "#ffc6b4", "#f4a3ae", "#e28aa3", "#b8628f"])}</g>')
    for y, dur, delay in [(120, 40, 8), (132, 40, 8.7), (104, 46, 30)]:
        up, dn = rects_to_d(bitmap_rects(BIRD_UP, 1240, y, 3)), rects_to_d(bitmap_rects(BIRD_DN, 1240, y, 3))
        s.append(f'<g class="drift" style="animation-duration:{dur}s;animation-delay:-{delay}s" fill="#2b1840">'
                 f'<path class="fa" d="{up}"/><path class="fb" d="{dn}"/></g>')
    s.append(tube_houses(random.Random(7), 0, W, HZ, P, 4, 13, "#7a3d66", tank="#94507a"))
    for bx in (540, 600, 655, 1090, 1140):
        s.append(sprite(BANANA, {"g": "#5e2f5a", "t": "#5e2f5a"}, bx, HZ - 27, P))
    s.append(sky("hw", [(HZ, "#d9776a"), (318, "#b85a63"), (342, "#8e4559"), (372, "#66334f")], 0, W, H, P))
    br = bridge("lb", -60, 1260, DECK, 201, 84, 27, P,
                {"truss": "#3a2232", "chord": "#2a1726", "deck": "#2a1726", "pier": "#5a3b52", "pier_hi": "#7a5470"},
                HZ, pier_depth=36)
    s.append(f'<defs>{br["defs"]}<g id="lbs">{br["piers"]}{br["lattice"]}{br["frame"]}</g></defs>')
    s.append(f'<g clip-path="url(#water)" opacity=".2"><use href="#lbs" transform="matrix(1 0 0 -1 0 {2 * HZ})"/></g>')
    for i, w in enumerate([138, 114, 120, 90, 72, 54, 39, 24, 12]):
        s.append(f'<rect class="ref" style="animation-delay:-{i * .3:.1f}s" x="{SX - w // 2}" y="{HZ + 3 + i * 9}" '
                 f'width="{w}" height="{P}" fill="{"#ffcf6e" if i % 2 == 0 else "#ff9f5a"}"/>')
    for _ in range(24):
        x, y = rng.randrange(0, W, P), rng.randrange(HZ + 12, 400, P)
        if abs(x - SX) > 100:
            s.append(f'<rect class="ref" style="animation-delay:-{rng.uniform(0, 2.6):.2f}s" x="{x}" y="{y}" '
                     f'width="{rng.choice([9, 15, 21])}" height="{P}" fill="#f0a08a" opacity=".45"/>')
    s.append(br["piers"] + br["lattice"])
    s.append(f'<g class="train">{train(0, DECK, P)}</g>')
    s.append(br["frame"])
    s.append(f'<g class="sail"><g class="bob">'
             f'{sprite(BOAT, {"n": "#f2dfa8", "b": "#3a2a4a", "h": "#3b2416", "p": "#5a3a22"}, 1010, 354, P)}</g></g>')
    s.append(f'<rect y="405" width="{W}" height="{H - 405}" fill="#24163a"/>')
    tufts = [(x, 402, P, P) for x in range(0, W, P * 4) if rng.random() < .5]
    tufts += [(x, 399, P, 2 * P) for x in range(0, W, P * 7) if rng.random() < .35]
    s.append(f'<path fill="#3a2550" d="{rects_to_d(tufts)}"/>')
    s.append(f'<rect x="84" y="356" width="15" height="{H - 356}" fill="#5a3a2c"/>'
             f'<rect x="84" y="356" width="3" height="{H - 356}" fill="#7a5240"/>')
    s.append(f'<g class="cA">{rooster(48, 276, 5, "stand")}</g>')
    s.append(f'<g class="cB" opacity="0">{rooster(48, 276, 5, "crow")}</g>')
    bub = "Ò Ó O O!"
    bw, bx, by = text_w(bub, 3) + 30, 146, 206
    tail = [(bx + 3, by, bw - 6, 51), (bx, by + 3, bw, 45), (bx - 9, by + 42, 12, 6), (bx - 15, by + 48, 9, 6)]
    s.append(f'<g class="cB" opacity="0"><path fill="{INK}" d="{rects_to_d(tail)}"/>'
             f'<rect x="{bx + 3}" y="{by + 3}" width="{bw - 6}" height="45" fill="{CREAM}"/>'
             f'{ptext(bub, bx + 15, by + 21, 3, INK)}</g>')
    s.append(f'<rect class="night" width="{W}" height="{H}" fill="#060414" opacity="0"/>')
    s.append(ptext("GOOD MORNING, I'M", 60, 34, 3, "#ffd9b0"))
    NX, NY, NP = 60, 62, 9
    for i, ch in enumerate("LOUDLYDAWN"):
        x = NX + i * ADV * NP
        s.append(f'<g class="ltr" style="animation-delay:{.15 + i * .08:.2f}s">'
                 f'<path fill="#241238" d="{text_d(ch, x + 6, NY + 6, NP)}"/>'
                 f'<path fill="url(#ng)" d="{text_d(ch, x, NY, NP)}"/></g>')
    s.append(typing(["SOFTWARE ENGINEER IN HANOI", "SHIPPING A FACTORY'S MES", "BUILDING TOOLS I USE DAILY",
                     "UP BEFORE THE ROOSTER. SOMETIMES."], 60, 150, 3, "#ffe7c8", "#ffbd59", "#ff7aa2"))
    c, cw, _ = clock(0, 0, "05:30", 4, "DAWN · HANOI")
    s.append(f'<g transform="translate({W - cw - 28} 26)">{c}</g>')
    s.append("</g></svg>")
    write("hero.svg", s)


# ------------------------------------------------------------------ street-name plates
def signs():
    for slug, top, main, bottom in [("portfolio", "PHỐ", "PORTFOLIO", "LOUDLYDAWN2108.GITHUB.IO"),
                                    ("bedge", "NGÕ", "BEDGE", "▸ TRY IT LIVE"),
                                    ("repos", "PHỐ", "REPOS", "▸ EVERYTHING ELSE")]:
        W, H, p = 400, 132, 4
        s = [svg_open(W, H, f"{main.title()}: {bottom.strip('▸ ').lower()}, on a Hanoi street-name plate")]
        s.append(f'<path fill="#0f1d3d" opacity=".55" d="{rects_to_d([(10, 8, W - 12, H - 10), (8, 10, W - 8, H - 14)])}"/>')
        iw, ih = W - 8, H - 8
        b = 3 * p
        s.append(f'<path fill="#1f4ea3" d="{rects_to_d([(p, 0, iw - 2 * p, ih), (0, p, iw, ih - 2 * p)])}"/>')
        s.append(f'<path fill="#ffffff" d="{rects_to_d([(b, b, iw - 2 * b, p), (b, ih - b - p, iw - 2 * b, p), (b, b, p, ih - 2 * b), (iw - b - p, b, p, ih - 2 * b)])}"/>')
        bolts = [(b + 2 * p, b + 2 * p), (iw - b - 3 * p, b + 2 * p), (b + 2 * p, ih - b - 3 * p),
                 (iw - b - 3 * p, ih - b - 3 * p)]
        s.append(f'<path fill="#c9d3e6" d="{rects_to_d([(x, y, p, p) for x, y in bolts])}"/>')
        s.append(ptext(top, iw / 2, 30, 2, "#ffffff", anchor="middle"))
        s.append(ptext(main, iw / 2, 46, 5, "#ffffff", anchor="middle"))
        s.append(ptext(bottom, iw / 2, 92, 2, "#dbe6ff", anchor="middle"))
        s.append("</svg>")
        write(f"sign-{slug}.svg", s)


# ------------------------------------------------------------------ time-of-day headers
HEADERS = {
    "plan": ("06:00", "TODAY'S PLAN", [(0, "#8fb8de"), (30, "#b9cfe6"), (57, "#e8cfd6"), (84, "#f7d9c4")],
             ("sun", 1060, 92, 26), INK, "#ffffff", "#6f7fa6", "#c9d3e6", 0),
    "work": ("09:00", "AT WORK", [(0, "#5fa8e0"), (36, "#86c0ea"), (69, "#b4daf4")],
             ("sun", 1000, 40, 22), INK, "#ffffff", "#5a6e96", "#dfe6f2", 0),
    "projects": ("14:00", "SIDE PROJECTS", [(0, "#2f86d6"), (39, "#4aa0e2"), (75, "#78bdee")],
                 ("sun", 760, 30, 20), CREAM, INK, "#3f5687", "#cfdcf0", 0),
    "menu": ("19:00", "TONIGHT'S MENU", [(0, "#3b2a6b"), (27, "#6b3277"), (51, "#b84a6e"), (75, "#ee7a56"),
                                          (96, "#ffb35c")], ("sun", 1050, 112, 30), CREAM, INK, "#2a1a3e", None, .25),
    "log": ("22:00", "COMMIT LOG", [(0, "#090b22"), (39, "#11123a"), (78, "#1b1a4c")],
            ("moon", 1060, 42, 20), CREAM, "#05040f", "#06071a", None, .3),
}


def time_header(slug):
    time, title, bands, (kind, cx, cy, r), fg, sh, roof, tank, lit = HEADERS[slug]
    W, H, P = 1200, 120, 3
    rng = random.Random(seed(slug))
    s = [svg_open(W, H, f"{time}, {title.lower()}")]
    s.append("<style>" + BASE_CSS + BLINK_CSS +
             ".drift{animation:drift linear infinite}@keyframes drift{from{transform:translateX(0)}to{transform:translateX(-1420px)}}"
             + REDUCED + "</style>")
    s.append(f'<defs><clipPath id="hf"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#hf)">')
    s.append(sky(f"k{slug}", bands, 0, W, H, P))
    if kind == "sun":
        s.append(f'<path fill="#fff3c4" fill-opacity=".35" d="{disc(cx, cy, r, r + 12, P)}"/>'
                 f'<path fill="#fff0c0" d="{disc(cx, cy, -1, r, P)}"/>')
    else:
        s.append(stars(rng, 26, (0, 3, W, 80), P, keep_out=[(0, 0, 720, 90)]))
        s.append(f'<path fill="#fff6d8" d="{disc(cx, cy, -1, r, P)}"/>'
                 f'<path fill="#e9dfc0" d="{disc(cx - 6, cy - 4, -1, 5, P)}{disc(cx + 7, cy + 6, -1, 4, P)}"/>')
    if lit == 0:
        for y, p, dur, delay in [(24, 4, 70, 10), (54, 3, 90, 50)]:
            s.append(f'<g class="drift" style="animation-duration:{dur}s;animation-delay:-{delay}s" opacity=".9">'
                     f'{cloud(CLOUD_S, 1230, y, p, ["#ffffff", "#ffffff", "#e8f1fb", "#d5e4f5"])}</g>')
    s.append(tube_houses(rng, 0, W, H, P, 4, 10, roof, tank=tank, window="#ffcf6e" if lit else None, lit=lit))
    c, cw, _ = clock(20, 22, time, 4)
    s.append(c)
    s.append(ptext(title, 20 + cw + 24, 30, 5, fg, shadow=sh, off=4))
    s.append("</g></svg>")
    write(f"h-{slug}.svg", s)


# ------------------------------------------------------------------ 06:00 notebook plan
def plan():
    W, H = 1200, 392
    frame, iw, ih = paper_panel(W, H, 4, fill="#fdf9f0")
    s = [svg_open(W, H, "Today's plan, handwritten in purple ink on a Vietnamese school notebook page: 05:30 wake up "
                        "loudly. 07:00 software engineering at Thuyloi University. 09:00 keep a factory's MES running "
                        "(ProVibe). 14:00 side projects. 19:00 sharpen the tools. 23:00 sleep, crossed out. "
                        "02:00 OK, one more commit.")]
    s.append("<style>" + BASE_CSS +
             ".ck{transform-origin:50% 50%;animation:ck .4s steps(3) both}@keyframes ck{from{transform:scale(0)}}"
             + REDUCED + "</style>")
    fine = "".join(f'<rect x="{8 * k}" width="1" height="32"/><rect y="{8 * k}" width="32" height="1"/>'
                   for k in (1, 2, 3))
    s.append('<defs><pattern id="oli" width="32" height="32" patternUnits="userSpaceOnUse">'
             f'<g fill="#e9e3f7">{fine}</g><rect width="1" height="32" fill="#c6bbe6"/>'
             '<rect width="32" height="1" fill="#c6bbe6"/></pattern></defs>')
    s.append(frame)
    s.append(f'<rect x="4" y="4" width="{iw - 8}" height="{ih - 8}" fill="url(#oli)"/>')
    s.append(f'<rect x="150" y="4" width="2" height="{ih - 8}" fill="#e46a6a"/>'
             f'<rect x="156" y="4" width="2" height="{ih - 8}" fill="#e46a6a"/>')
    purple, red = "#4b2a8c", "#cc3d3d"
    title = "HÔM NAY:"
    s.append(ptext(title, 184, 36, 4, purple))
    s.append(f'<rect x="184" y="70" width="{text_w(title, 4)}" height="3" fill="{purple}" opacity=".5"/>')
    rows = [("05:30", "WAKE UP. LOUDLY.", "done"), ("07:00", "SOFTWARE ENGINEERING @ THUYLOI UNIVERSITY", "done"),
            ("09:00", "KEEP A FACTORY'S MES RUNNING (PROVIBE)", "done"), ("14:00", "SIDE PROJECTS, SEE BELOW", "done"),
            ("19:00", "SHARPEN THE TOOLS", ""), ("23:00", "SLEEP", "strike"), ("02:00", "OK, ONE MORE COMMIT", "")]
    for k, (t, task, state) in enumerate(rows):
        y = 32 * (k + 4) - 23  # letters sit on the notebook's main lines
        delay = .3 + k * .45
        s.append(ptext(t, 40, y, 3, red))
        # the pen writes left to right: a clip that grows one letter at a time, then stays
        full = text_w(task, 3) + 24
        steps = ";".join(num(min(full, i * 18)) for i in range(len(task) + 2))
        s.append(f'<clipPath id="w{k}"><rect x="170" y="{y - 8}" height="40" width="0">'
                 f'<animate attributeName="width" values="{steps}" calcMode="discrete" dur="{len(task) * .04:.2f}s" '
                 f'begin="{delay:.2f}s" fill="freeze"/></rect></clipPath>')
        s.append(f'<g clip-path="url(#w{k})">{ptext(task, 184, y, 3, purple)}')
        if state == "strike":
            s.append(f'<rect x="176" y="{y + 9}" width="{text_w(task, 3) + 18}" height="4" fill="{red}"/>')
        s.append("</g>")
        if state == "done":
            s.append(f'<g class="a ck" style="animation-delay:{delay + .9:.2f}s">{ptext("✓", 1080, y, 3, "#2f7a4a")}</g>')
    s.append(rooster(1078, 280, 4, "stand", outline="#ffffff"))
    s.append("</svg>")
    write("plan.svg", s)


# ------------------------------------------------------------------ 09:00 work panels
def work_panel(slug, H, title, accent, badges, tagline, bullets, tech, footer, illo, illo_at, screen_box, label,
               hat_at=None):
    W = 1200
    css, art = illo(accent)
    frame, iw, ih = paper_panel(W, H, 4)
    s = [svg_open(W, H, label), "<style>" + BASE_CSS + css + REDUCED + "</style>", frame]
    s.append(ptext(title, 40, 36, 6, INK, shadow=accent, off=4))
    bx = 40 + text_w(title, 6) + 28
    for text, color, dot in badges:
        b, w = pbadge(bx, 40, text, color, dot)
        s.append(b)
        bx += w + 12
    s.append(ptext(tagline, 40, 104, 3, DEEP.get(accent, INK)))
    for k, line in enumerate(bullets):
        s.append(ptext("▸", 40, 150 + k * 32, 3, DEEP.get(accent, INK)))
        s.append(ptext(line, 70, 150 + k * 32, 3, INK))
    ty = 150 + len(bullets) * 32 + 14
    for line in wrap(" · ".join(tech), 64):
        s.append(ptext(line, 40, ty, 2, MUTED))
        ty += 22
    s.append(ptext(footer, iw - 40, ih - 34, 2, MUTED, anchor="end"))
    x, y, w, h = screen_box
    s.append(screen(x, y, w, h))
    s.append(f'<g transform="translate({illo_at[0]} {illo_at[1]})">{art}</g>')
    if hat_at:
        s.append(rooster(hat_at[0], hat_at[1], 3, "stand", hat=True))
    s.append("</svg>")
    write(f"work-{slug}.svg", s)


def work():
    work_panel("provibe", 470, "PROVIBE", MINT,
               [("IN PRODUCTION", DEEP[GOOD], True), ("PRIVATE · WORK", MUTED, False)],
               "THE MES A FACTORY RUNS ON, EVERY SHIFT",
               ["MOVED A FACTORY OFF GOOGLE SHEETS", "EVERYONE EDITS A DRAFT, THEN SYNCS",
                "CONFLICTS GET CAUGHT. NOTHING IS LOST.", "PERMISSIONS CHECKED ON THE SERVER",
                "AN AI ASSISTANT THAT CALLS TOOLS", "SELF-HOSTED. BACKED UP 3× A DAY.",
                "57 TEST FILES, SO I CAN SLEEP"],
               ["REACT ROUTER SSR", "TYPESCRIPT", "SQLITE", "TAILWIND", "REACT FLOW", "OPENAI API", "VITEST",
                "CADDY", "CLOUDFLARE TUNNEL"],
               "PRIVATE REPO · MAIN DEVELOPER", illo_provibe, (869, 128), (856, 70, 296, 310),
               "ProVibe, private work in production: the manufacturing execution system a factory runs on. Moved it "
               "off Google Sheets, per-user drafts with conflict-safe sync, server-side permissions, an AI assistant "
               "that calls tools, self-hosted with backups three times a day, 57 test files.",
               hat_at=(1078, 22))
    work_panel("jobup", 380, "JOBUP", BLUE, [("PRIVATE · WORK", MUTED, False)],
               "A RECRUITMENT PLATFORM. TEAM OF THREE.",
               ["BUILT MOST OF THE ADMIN DASHBOARD", "KPIS, CHARTS, USERS AND ROLES", "NEWS AND MEDIA CMS",
                "THE ASP.NET CORE ENDPOINTS BEHIND IT"],
               ["REACT", "TYPESCRIPT", "SHADCN/UI", "ASP.NET CORE", "EF CORE", "POSTGRESQL", "JWT", "DOCKER"],
               "PRIVATE REPO · ADMIN + API", illo_jobup, (869, 60), (856, 44, 296, 270),
               "JobUp, private work: a recruitment platform built by a team of three. I built most of the admin "
               "dashboard (KPIs, charts, users and roles, news and media CMS) and the ASP.NET Core endpoints behind it.")


# ------------------------------------------------------------------ 14:00 project cards
def card(slug, title, accent, lines, tech, illo, badge=None, label=""):
    W, H = 600, 404
    css, art = illo(accent)
    frame, iw, ih = paper_panel(W, H, 4)
    s = [svg_open(W, H, label), "<style>" + BASE_CSS + css + REDUCED + "</style>", frame]
    s.append(screen(20, 20, iw - 40, 160))
    s.append(f'<g transform="translate({(iw - 130) // 2} 34)">{art}</g>')
    s.append(ptext(title, 28, 202, 4, INK, shadow=accent, off=3))
    if badge:
        text, color, dot = badge
        b, _ = pbadge(28 + text_w(title, 4) + 18, 200, text, color, dot)
        s.append(b)
    for k, line in enumerate(lines):
        s.append(ptext(line, 28, 248 + k * 28, 3, INK))
    ty = 312
    for line in wrap(tech, 45):
        s.append(ptext(line, 28, ty, 2, DEEP.get(accent, MUTED)))
        ty += 20
    s.append(ptext("VIEW REPO ▸", iw - 28, ih - 32, 2, INK, anchor="end"))
    s.append("</svg>")
    write(f"card-{slug}.svg", s)


def cards():
    card("bedge", "BEDGE", AMBER, ["MY PDFS READ THEMSELVES TO", "ME NOW, ONE SENTENCE AT A TIME"],
         "SOLIDJS · MUPDF IN A WEB WORKER · EDGE NEURAL TTS", illo_bedge, ("LIVE", DEEP[GOOD], True),
         "bedge: a local-first PDF reader that reads aloud, one sentence at a time. SolidJS, MuPDF in a web worker, "
         "neural text-to-speech.")
    card("pixelverse", "PIXELVERSE", PINK, ["R/PLACE, EXCEPT I ALSO HAVE", "TO KEEP THE SERVERS ALIVE"],
         "NODE.JS · KAFKA · HAZELCAST · SOCKET.IO · POSTGRESQL", illo_pixelverse,
         label="pixelverse: an r/place-style shared canvas on Node.js microservices with Kafka and Hazelcast.")
    card("streamflix", "STREAMFLIX", VIOLET, ["VIDEO STREAMING, SPLIT INTO", "SERVICES IN THREE LANGUAGES"],
         "NESTJS · .NET · SPRING · NEXT.JS · DOCKER · K8S", illo_streamflix, ("WIP", DEEP[AMBER], False),
         "StreamFlix, work in progress: a video streaming platform split into services in NestJS, .NET and Spring.")
    card("fantasticcode", "FANTASTICCODE", TEAL, ["AN AGENT HARNESS. IT WRITES", "THE CODE, I SUPERVISE."],
         "TYPESCRIPT · NODE 22 · PLUGGABLE LLM PROVIDERS", illo_fantasticcode,
         label="fantasticcode: a scriptable CLI harness for coding agents with resumable, forkable sessions.")
    card("ailish", "AILISH", SKY, ["TELLS LEARNERS THEIR TH", "SOUNDS WRONG. NICELY."],
         "FLUTTER · CMUDICT ALIGNMENT · AZURE SPEECH", illo_ailish, ("TEAM LEAD", DEEP[SKY], False),
         "Ailish: an Android app that scores English pronunciation for Vietnamese learners. I led the team.")
    card("tcrx", "TCRX", CORAL, ["BEATS THE UNI REGISTRATION", "SERVER AT 7AM. POLITELY."],
         "REACT · SPRING BOOT 3 · JAVA 21 · EXPONENTIAL BACKOFF", illo_tcrx,
         label="tcrx: a course registration client that queues, schedules and retries with exponential backoff.")


# ------------------------------------------------------------------ 19:00 street-food menu
ICONS = {
    "ts": (["bbbbbbbbbb", "bbbbbbbbbb", "bbbbbbbbbb", "bbbbbbbbbb", "bwwwbbwwwb", "bbwbbbwbbb", "bbwbbbwwwb",
            "bbwbbbbbwb", "bbwbbbwwwb", "bbbbbbbbbb"], {"b": "#3178c6", "w": "#ffffff"}),
    "java": (["..s..s....", ".s..s.....", "..s..s....", "..........", ".oooooo...", ".oooooooo.", ".oooooo.o.",
              ".ooooooo..", "..oooo....", "bbbbbbbb.."], {"s": "#d7dde8", "o": "#e76f00", "b": "#5382a1"}),
    "cs": (["...pppp...", ".pppppppp.", "ppwwwppppp", "pwpppp#p#p", "pwppp#####", "pwpppp#p#p", "pwppp#####",
            "ppwwwp#p#p", ".pppppppp.", "...pppp..."], {"p": "#7b3fbf", "w": "#ffffff", "#": "#d9c2ff"}),
    "py": (["..bbbb....", ".bwbbbb...", ".bbbbbb...", "....bbb.yy", "bbbbbbb.yy", "bbbbbb.yyy", "yy.yyyyyyy",
            "yy.yyy....", "...yyyyyy.", "....yyyw.."], {"b": "#3776ab", "y": "#ffd43b", "w": "#ffffff"}),
    "flutter": (["......ll..", ".....ll...", "....ll....", "...ll.....", "..ll..ll..", ".ll..ll...", "..lll.....",
                 "...dll....", "....dd....", ".....d...."], {"l": "#54c5f8", "d": "#0b6fbf"}),
    "kafka": (["....cc....", "....cc....", ".....c....", "..cc.c.cc.", "..cc.c.cc.", "...ccccc..", "..cc.c.cc.",
               "..cc.c.cc.", ".....c....", "....cc...."], {"c": "#f4efe6"}),
    "db": ([".dddddddd.", "dlllllllld", ".dddddddd.", "dlllllllld", "dlllllllld", ".dddddddd.", "dlllllllld",
            "dlllllllld", ".dddddddd.", ".........."], {"d": "#2f5f8f", "l": "#7aa7d9"}),
    "docker": (["....bb....", "..b.bb....", ".bbbbbbb..", "..........", "wwwwwwwwww", "wwwwwwwwwe", "wwwwwwwww.",
                ".wwwwwwww.", "..wwwwww..", ".........."], {"b": "#8fd0ff", "w": "#2496ed", "e": "#ffffff"}),
    "nvim": (["gg......bb", "ggg.....bb", "gggg....bb", "gg.gg...bb", "gg..gg..bb", "gg...gg.bb", "gg....ggbb",
              "gg.....ggb", "gg......bb", ".........."], {"g": "#57a143", "b": "#3c8fd8"}),
    "rust": (["...r..r...", "..rrrrrr..", ".rr....rr.", "rr..ww..rr", ".r..w.w.r.", ".r..ww..r.", "rr..w.w.rr",
              ".rr....rr.", "..rrrrrr..", "...r..r..."], {"r": "#e2622b", "w": "#f4efe6"}),
}
STOOL = ["########", "########", ".#....#.", ".#....#.", "#......#"]
BOWL = ["#########", ".#######.", "..#####.."]


def menu():
    W, H, P = 1200, 680, 4
    rng = random.Random(1900)
    s = [svg_open(W, H, "19:00, tonight's menu: a Hanoi street-food stall at sunset with a chalkboard listing my "
                        "tech stack as dishes. TypeScript, house special. Java and Spring, slow-cooked. C# and .NET, "
                        "served hot. Python, always on. Dart and Flutter, takeaway. Kafka, by the stream. Postgres and "
                        "SQLite, house stock. Docker and K8s, shipped in boxes. Neovim, the chef's knife. Rust, still "
                        "testing. The rooster waits on a plastic stool next to a steaming bowl.")]
    s.append("<style>" + BASE_CSS +
             ".bulb{animation:bulb 2.4s steps(2) infinite}@keyframes bulb{50%{opacity:.35}}"
             ".steam{animation:steam 2.2s ease-out infinite}@keyframes steam{from{transform:translateY(0);opacity:.8}"
             "to{transform:translateY(-22px);opacity:0}}" + REDUCED + "</style>")
    s.append(f'<defs><clipPath id="mf"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs><g clip-path="url(#mf)">')
    s.append(sky("ms", [(0, "#2a1f55"), (48, "#4a2a6b"), (96, "#7a3370"), (136, "#b0476c"), (172, "#e06a5c"),
                        (204, "#f6955a"), (228, "#ffbd66")], 0, W, 600, P))
    s.append(f'<path fill="#ffe08a" d="{disc(1110, 250, -1, 40, P)}"/>')
    s.append(tube_houses(rng, -20, W + 20, 600, P, 30, 95, "#2a1b3d", tank="#3d2b55", window="#ffcf6e", lit=.28))
    s.append(f'<rect x="180" y="150" width="{P * 2}" height="450" fill="#c9c2d6"/>'
             f'<rect x="1012" y="150" width="{P * 2}" height="450" fill="#c9c2d6"/>')
    s.append('<rect x="160" y="96" width="880" height="56" fill="#2f63b8"/>')
    s.append(f'<path fill="#244f96" d="{rects_to_d([(x, 96, 20, 56) for x in range(180, 1040, 40)])}"/>')
    s.append(f'<path fill="#2f63b8" d="{rects_to_d([(x, 152, 20, 8) for x in range(160, 1040, 40)])}"/>')
    mid, half = 600, 412
    colors = [AMBER, PINK, CREAM, TEAL]
    for i, x in enumerate(range(196, 1012, 32)):
        y = int((168 + 26 * (1 - ((x - mid) / half) ** 2)) // P * P)
        s.append(f'<rect x="{x}" y="{y - 2}" width="32" height="2" fill="#1a1426"/>')
        s.append(f'<rect class="bulb" style="animation-delay:-{rng.uniform(0, 2.4):.2f}s" x="{x + 12}" y="{y}" '
                 f'width="{2 * P}" height="{2 * P}" fill="{colors[i % 4]}"/>')
    s.append('<rect x="250" y="206" width="700" height="384" fill="#8a5a34"/>'
             '<rect x="250" y="206" width="700" height="4" fill="#a8744a"/>'
             '<rect x="262" y="218" width="676" height="360" fill="#1f3b2f"/>')
    dust = [(rng.randrange(262, 934, P), rng.randrange(218, 574, P), P, P) for _ in range(140)]
    s.append(f'<path fill="#2c4c3e" d="{rects_to_d(dust)}"/>')
    s.append(ptext("QUÁN DAWN", W / 2, 240, 6, CREAM, anchor="middle"))
    s.append(ptext("TONIGHT'S MENU · OPEN TILL LATE", W / 2, 292, 2, "#ffd27a", anchor="middle"))
    s.append(f'<path fill="{CREAM}" opacity=".5" d="{rects_to_d([(x, 316, 8, 2) for x in range(300, 900, 16)])}"/>')
    items = [("ts", "TYPESCRIPT", "HOUSE SPECIAL"), ("java", "JAVA + SPRING", "SLOW-COOKED"),
             ("cs", "C# + .NET", "SERVED HOT"), ("py", "PYTHON", "ALWAYS ON"),
             ("flutter", "DART + FLUTTER", "TAKEAWAY"), ("kafka", "KAFKA", "BY THE STREAM"),
             ("db", "POSTGRES + SQLITE", "HOUSE STOCK"), ("docker", "DOCKER + K8S", "SHIPPED IN BOXES"),
             ("nvim", "NEOVIM", "CHEF'S KNIFE"), ("rust", "RUST", "STILL TESTING")]
    tp = 2.5
    for k, (icon, name, note) in enumerate(items):
        y = 332 + k * 24
        rows, pal = ICONS[icon]
        s.append(sprite(rows, pal, 290, y, 2))
        s.append(ptext(name, 322, y + 2, tp, CREAM))
        nx = 910 - text_w(note, tp)
        s.append(ptext(note, nx, y + 2, tp, "#ffd27a"))
        lx0 = 322 + text_w(name, tp) + 14
        dots = [(x, y + 14, 3, 3) for x in range(int(lx0), int(nx) - 10, 12)]
        s.append(f'<path fill="{CREAM}" opacity=".35" d="{rects_to_d(dots)}"/>')
    s.append(f'<rect y="590" width="{W}" height="{H - 590}" fill="#5c4a63"/>'
             f'<rect y="590" width="{W}" height="6" fill="#7a6682"/>')
    s.append(f'<path fill="#4a3a52" d="{rects_to_d([(x, 596, 2, H - 596) for x in range(0, W, 48)])}"/>')
    s.append(sprite(STOOL, {"#": "#3a7bd5"}, 120, 616, P) + sprite(STOOL, {"#": "#e0453a"}, 196, 630, P))
    s.append(sprite(STOOL, {"#": "#e0453a"}, 1000, 620, P) + sprite(STOOL, {"#": "#3a7bd5"}, 1080, 626, P))
    s.append(rooster(1002, 560, 4, "stand"))
    s.append(sprite(BOWL, {"#": "#f4efe6"}, 1082, 614, P) + '<rect x="1086" y="618" width="28" height="2" fill="#3a7bd5"/>')
    for i, sx in enumerate((1090, 1100, 1110)):
        s.append(f'<path class="steam" style="animation-delay:-{i * .7:.1f}s" fill="#ffffff" opacity=".8" '
                 f'd="{rects_to_d([(sx, 604, 3, 3), (sx + 3, 598, 3, 3), (sx, 592, 3, 3)])}"/>')
    s.append("</g></svg>")
    write("menu.svg", s)


# ------------------------------------------------------------------ 23:30 goodnight
def night():
    W, H, P = 1200, 372, 3
    HZ, DECK = 264, 249
    rng = random.Random(2330)
    s = [svg_open(W, H, "23:30: Long Bien Bridge at night with its lamps on and a lit train crossing. The rooster is "
                        "asleep on its post. Goodnight, Hanoi. See you at 05:30.")]
    s.append("<style>" + BASE_CSS +
             ".train{animation:train 22s linear infinite}@keyframes train{from{transform:translateX(-420px)}to{transform:translateX(1260px)}}"
             ".ref{animation:shim 2.6s ease-in-out infinite}@keyframes shim{0%,100%{opacity:.9}50%{opacity:.3}}"
             ".zz{animation:zz 3s ease-out infinite}@keyframes zz{from{transform:translate(0,0);opacity:0}20%{opacity:1}"
             "to{transform:translate(14px,-30px);opacity:0}}" + REDUCED + "</style>")
    s.append(f'<defs><clipPath id="nf"><rect width="{W}" height="{H}" rx="20"/></clipPath>'
             f'<clipPath id="nw"><rect y="{HZ}" width="{W}" height="{H - HZ}"/></clipPath></defs><g clip-path="url(#nf)">')
    s.append(sky("ns", [(0, "#07081d"), (48, "#0d0e2c"), (99, "#141437"), (153, "#1c1a44"), (204, "#262150")],
                 0, W, HZ, P))
    s.append(stars(rng, 60, (0, 3, W, 160), P, keep_out=[(300, 20, 900, 140), (1000, 20, 1100, 120)]))
    s.append(f'<path fill="#fff1b8" fill-opacity=".15" d="{disc(1050, 70, 30, 44, P)}"/>'
             f'<path fill="#fff6d8" d="{disc(1050, 70, -1, 30, P)}"/>'
             f'<path fill="#e8dcb4" d="{disc(1040, 62, -1, 7, P)}{disc(1060, 82, -1, 5, P)}"/>')
    s.append(tube_houses(random.Random(11), 0, W, HZ, P, 4, 12, "#151330", window="#ffcf6e", lit=.18))
    s.append(sky("nw", [(HZ, "#1a1838"), (288, "#14132e"), (318, "#0e0d24")], 0, W, H, P))
    br = bridge("nb", -60, 1260, DECK, 201, 84, 27, P,
                {"truss": "#262447", "chord": "#17152f", "deck": "#17152f", "pier": "#2a2548", "pier_hi": "#3a3460"},
                HZ, pier_depth=30)
    s.append(f'<defs>{br["defs"]}</defs>')
    lamps = list(range(-30, W + 30, 36))
    for x in lamps:
        s.append(f'<rect class="ref" style="animation-delay:-{rng.uniform(0, 2.6):.2f}s" x="{x}" '
                 f'y="{HZ + 6 + rng.randrange(0, 4) * 3}" width="3" height="{rng.choice([12, 18, 24])}" '
                 'fill="#ffcf6e" opacity=".5"/>')
    s.append(f'<g clip-path="url(#nw)" opacity=".18"><g transform="matrix(1 0 0 -1 0 {2 * HZ})">'
             f'{br["piers"]}{br["lattice"]}{br["frame"]}</g></g>')
    s.append(br["piers"] + br["lattice"])
    s.append(f'<g class="train">{train(0, DECK, P, body="#22305a", stripe="#8a96b8", window="#ffe08a", roof="#141a33")}</g>')
    s.append(br["frame"])
    s.append(f'<path fill="#ffcf6e" d="{rects_to_d([(x, DECK - 6, 3, 6) for x in lamps])}"/>')
    s.append(f'<path fill="#ffcf6e" opacity=".18" d="{rects_to_d([(x - 6, DECK - 12, 15, 15) for x in lamps])}"/>')
    moon_ref = [(1050 - w // 2, HZ + 6 + i * 9, w, 3) for i, w in enumerate([60, 44, 50, 30, 18])]
    s.append(f'<path fill="#fff1b8" opacity=".6" d="{rects_to_d(moon_ref)}"/>')
    s.append(f'<rect y="336" width="{W}" height="{H - 336}" fill="#0b0a1a"/>')
    s.append(f'<rect x="84" y="300" width="15" height="{H - 300}" fill="#2a1d24"/>'
             f'<rect x="84" y="300" width="3" height="{H - 300}" fill="#3d2a33"/>')
    s.append(rooster(58, 300 - 14 * 4, 4, "sleep"))
    for i, (zx, zp) in enumerate([(124, 3), (142, 4)]):
        s.append(f'<g class="a zz" style="animation-delay:-{i * 1.5:.1f}s">{ptext("Z", zx, 226 - i * 16, zp, CREAM, shadow="#05040f", off=2)}</g>')
    s.append(ptext("GOODNIGHT, HANOI", W / 2, 44, 6, CREAM, shadow="#05040f", off=5, anchor="middle"))
    s.append(ptext("SEE YOU AT 05:30", W / 2, 104, 3, "#ffcf6e", anchor="middle"))
    s.append("</g></svg>")
    write("night.svg", s)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    print("writing assets/")
    hero()
    signs()
    for slug in HEADERS:
        time_header(slug)
    plan()
    work()
    cards()
    menu()
    night()


if __name__ == "__main__":
    main()
