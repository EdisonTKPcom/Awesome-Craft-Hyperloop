#!/usr/bin/env python3
"""Evening workshop pixel banner for Awesome Craft Hyperloop. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "H": ["101", "101", "111", "101", "101"],
    "L": ["100", "100", "100", "100", "111"],
    "O": ["111", "101", "101", "101", "111"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""


def glyph(ch, x, y, col="#e8f0e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


sky = ["#10141c", "#141820", "#1a2030", "#222838", "#2a3040", "#323848", "#3a404c"]
for i, c in enumerate(sky):
    r(0, i * 3, W, 3, c)
r(0, 20, W, 2, "#5a7a6a")
r(0, 22, W, 2, "#3a5044")
r(0, 24, W, 10, "#2a2018")
r(0, 24, W, 1, "#4a3828")
for x in range(0, W, 8):
    r(x, 25, 1, 9, "#231610")

title = "CRAFT HYPERLOOP"
tx, ty = 18, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8f0e8")

# Large workshop window
r(4, 8, 16, 12, "#1c2228")
r(5, 9, 14, 10, "#7ec8c0", "glow")
r(11, 9, 1, 10, "#1c2228")
r(5, 13, 14, 1, "#1c2228")

# Generic test-tube section on stands (no company marks)
# tube body
r(28, 14, 48, 10, "#4a5560")
r(29, 15, 46, 8, "#2a323c")
r(29, 15, 46, 2, "#3a4650")
r(29, 21, 46, 2, "#3a4650")
# inner bore / rails
r(29, 18, 46, 2, "#1a2228")
r(29, 17, 46, 1, "#5a6a74")
r(29, 20, 46, 1, "#5a6a74")
# tube stands
r(32, 24, 3, 6, "#4a3020")
r(68, 24, 3, 6, "#4a3020")
# generic pod silhouette inside the bore
r(46, 17, 12, 4, "#c8d0d4")
r(45, 18, 1, 2, "#a8b0b4")
r(58, 18, 1, 2, "#a8b0b4")
r(48, 18, 2, 2, "#7ec8c0", "glow2")
r(54, 18, 1, 1, "#5ae07a", "led")
# faint running lights along the tube
r(34, 16, 1, 1, "#e8c84a", "led")
r(40, 16, 1, 1, "#e8c84a", "led2")
r(62, 16, 1, 1, "#e8c84a", "led3")
r(70, 16, 1, 1, "#e8c84a", "led")

# Workbench with a small control panel
r(80, 21, 16, 2, "#6a4630")
r(81, 23, 2, 7, "#4a3020")
r(93, 23, 2, 7, "#4a3020")
r(82, 15, 12, 6, "#3a444c")
r(83, 16, 10, 4, "#1c2228")
r(84, 17, 2, 1, "#5ae07a", "led")
r(87, 17, 2, 1, "#7ec8c0", "glow3")
r(90, 17, 2, 1, "#e8c84a", "led2")

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    f"{style}{''.join(out)}</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-hyperloop.svg"
dest.parent.mkdir(exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "rects", len(out))
