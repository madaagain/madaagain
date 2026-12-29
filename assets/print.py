"""Draws the profile artwork as dot-matrix printouts. Standard library only.

    python3 assets/print.py

To ship a project, change its status in PROJECTS and run the script again.
"""

from pathlib import Path

OUT = Path(__file__).parent

PROJECTS = [
    # file, name, status ("live" prints in full, "building" is still printing)
    ("bucket", "Bucket", "live"),
    ("mck", "MCK", "live"),
    ("mikoshi", "Mikoshi", "building"),
]
STACK = [
    ("c", "C"), ("cplusplus", "C++"), ("python", "Python"), ("typescript", "TypeScript"),
    ("haskell", "Haskell"), ("linux", "Linux"), ("docker", "Docker"), ("ansible", "Ansible"),
]

INK, FAINT = "#2a2170", "#b7b4d8"
PAPER, BAR, EDGE = "#ffffff", "#d9f0df", "#a9cdb4"
PINK, CASE, CASE_LIGHT, CASE_DARK = "#f59fc4", "#d8d3c4", "#ebe7db", "#aca693"
SLOT, LCD, LCD_ON, RED = "#3a3630", "#26352b", "#b9f27c", "#e5383b"

# 5 columns by 9 rows, the last two rows are for descenders.
FONT = {
    "A": ".###. #...# #...# ##### #...# #...# #...#",
    "B": "####. #...# #...# ####. #...# #...# ####.",
    "C": ".###. #...# #.... #.... #.... #...# .###.",
    "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####",
    "G": ".###. #...# #.... #.### #...# #...# .####",
    "H": "#...# #...# #...# ##### #...# #...# #...#",
    "I": ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.",
    "J": "..### ...#. ...#. ...#. ...#. #..#. .##..",
    "K": "#...# #..#. #.#.. ##... #.#.. #..#. #...#",
    "L": "#.... #.... #.... #.... #.... #.... #####",
    "M": "#...# ##.## #.#.# #.#.# #...# #...# #...#",
    "N": "#...# ##..# ##..# #.#.# #..## #..## #...#",
    "P": "####. #...# #...# ####. #.... #.... #....",
    "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "S": ".#### #.... #.... .###. ....# ....# ####.",
    "T": "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    "a": "..... ..... .###. ....# .#### #...# .####",
    "b": "#.... #.... ####. #...# #...# #...# ####.",
    "c": "..... ..... .###. #...# #.... #...# .###.",
    "d": "....# ....# .#### #...# #...# #...# .####",
    "e": "..... ..... .###. #...# ##### #.... .###.",
    "f": "..##. .#... ####. .#... .#... .#... .#...",
    "g": "..... ..... .#### #...# #...# #...# .#### ....# .###.",
    "h": "#.... #.... ####. #...# #...# #...# #...#",
    "i": "..#.. ..... .##.. ..#.. ..#.. ..#.. .###.",
    "k": "#.... #.... #..#. #.#.. ##... #.#.. #..#.",
    "l": ".##.. ..#.. ..#.. ..#.. ..#.. ..#.. .###.",
    "m": "..... ..... ##.#. #.#.# #.#.# #.#.# #.#.#",
    "n": "..... ..... ####. #...# #...# #...# #...#",
    "o": "..... ..... .###. #...# #...# #...# .###.",
    "p": "..... ..... ####. #...# #...# #...# ####. #.... #....",
    "r": "..... ..... #.##. ##... #.... #.... #....",
    "s": "..... ..... .#### #.... .###. ....# ####.",
    "t": ".#... .#... ####. .#... .#... .#..# ..##.",
    "u": "..... ..... #...# #...# #...# #...# .####",
    "v": "..... ..... #...# #...# #...# .#.#. ..#..",
    "x": "..... ..... #...# .#.#. ..#.. .#.#. #...#",
    "y": "..... ..... #...# #...# #...# #...# .#### ....# .###.",
    "+": "..... ..#.. ..#.. ##### ..#.. ..#.. .....",
    ",": "..... ..... ..... ..... ..... .##.. .##.. ..#.. .#...",
    "'": "..#.. ..#.. .#...",
}

LOGOS = {
    "c": """
..........#######.........
........############......
......###############.....
.....#################....
....###################...
...####################...
...#########...#########..
..#########......#######..
..########........#######.
.########.........#######.
.########.................
.########.................
.########.................
.########.................
.########.................
.########.................
.########.........######..
..########........#######.
..#########......#######..
..##########....########..
...#####################..
....###################...
.....#################....
......###############.....
.......#############......
.........#########........
""",
    "cplusplus": """
............##............
..........######..........
........##########........
......##############......
.....################.....
...########....########...
..#######........#######..
.#######..........#######.
.######............######.
.#####.....####....######.
.#####....######.########.
.####....################.
.####....##########.##.##.
.####....##########.##.##.
.####....################.
.#####....######.########.
.#####.....####....######.
.######............######.
.#######..........#######.
..#######........#######..
...########....########...
.....################.....
......##############......
........##########........
..........######..........
............##............
""",
    "python": """
.........########.........
.......###########........
.......##.#########.......
.......#..#########.......
.......############.......
.......############.......
.............######.......
..#################.####..
.##################.#####.
###################.######
###################.######
##################..######
#################..#######
#######..#################
######..##################
######.###################
######.###################
.#####.##################.
..####.#################..
.......######.............
.......############.......
.......############.......
.......#########..#.......
.......#########.##.......
........###########.......
.........########.........
""",
    "typescript": """
##########################
##########################
##########################
##########################
##########################
##########################
##########################
##########################
##########################
##########################
##########################
####..........##.......###
####..........##.......###
#######...#####...########
#######...#####...########
#######...#####....#######
#######...######.....#####
#######...#######......###
#######...#########....###
#######...##########....##
#######...###########...##
#######...#####........###
#######...#####........###
########..######.....#####
##########################
##########################
""",
    "haskell": """
..........................
..........................
..........................
..........................
#####..####...............
.#####.#####..............
..####..####..............
..#####..####.............
...#####.#####............
....####..#####.##########
....#####..####..#########
.....#####.#####.#########
......####..#####.........
......####..#####.........
.....#####.#######.#######
....#####..########.######
....####..#########..#####
...#####.#####.#####......
..#####..####...####......
..####..####.....####.....
.#####.#####.....#####....
#####..####.......####....
..........................
..........................
..........................
..........................
""",
    "linux": """
...........#####..........
..........#######.........
..........#######.........
..........#######.........
.........#..#..##.........
..........#######.........
..........#....##.........
...............##.........
.........##.....##........
.........#......##........
........##......###.......
.......###.......###......
.......##........####.....
......###.........###.....
......##..........####....
.....###..........####....
.....##...........####....
.....##...........####....
.......##.........###.....
........##................
........##................
.........#................
...............#..........
..........######..........
....##....#....#..........
..........................
""",
    "docker": """
..........................
..........................
..........................
..........................
............##............
............##............
............##............
.....###.#####......#.....
.....###.#####......##....
......#..##.##.....###....
..######.#####.###.######.
..######.#####.###..######
.########################.
######################....
######################....
#####################.....
####################......
.###################......
.##################.......
..################........
...#############..........
....##########............
..........................
..........................
..........................
..........................
""",
    "ansible": """
.........########.........
.......############.......
.....################.....
....##################....
...####################...
..###########.##########..
..##########..##########..
.###########...##########.
.##########....##########.
###########..#..##########
##########..##..##########
##########..###.##########
##########..###..#########
#########....##..#########
#########..#..##..########
########..###..#..########
########..####....########
.#######.######....######.
.######..########..######.
..#####.##########.#####..
..######################..
...####################...
....##################....
.....################.....
.......############.......
.........########.........
""",
}


def glyph(char):
    rows = FONT[char].split()
    cells = {(x, y) for y, row in enumerate(rows) for x, c in enumerate(row) if c == "#"}
    left = min(x for x, _ in cells)
    return {(x - left, y) for x, y in cells}


def double(cells):
    """Near letter quality: twice the dots, smoothed diagonals, struck twice."""
    out = set()
    for x in range(-1, 7):
        for y in range(-1, 11):
            me, up, down = (x, y) in cells, (x, y - 1) in cells, (x, y + 1) in cells
            left, right = (x - 1, y) in cells, (x + 1, y) in cells
            smooth = up != down and left != right
            for dx, dy, side, end in ((0, 0, left, up), (1, 0, right, up), (0, 1, left, down), (1, 1, right, down)):
                if (end if smooth and side == end else me):
                    out.add((2 * x + dx, 2 * y + dy))
    out |= {(x + 1, y) for x, y in out}
    left = min(x for x, _ in out)
    return {(x - left, y) for x, y in out}


def typeset(text, bold=False):
    """Returns one set of dots per letter, and the total width in dots."""
    letters, x = [], 0
    for char in text:
        if char == " ":
            x += 6 if bold else 3
            continue
        cells = double(glyph(char)) if bold else glyph(char)
        letters.append({(cx + x, cy) for cx, cy in cells})
        x += max(cx for cx, _ in cells) + (3 if bold else 2)
    return letters, x - (2 if bold else 1)


def dots(cells, x, y, pitch, color=INK, extra=""):
    path = "".join(f"M{cx} {cy}h.01" for cx, cy in sorted(cells))
    return (f'<path transform="translate({x:g} {y:g}) scale({pitch:g})" stroke="{color}" '
            f'stroke-width=".98" stroke-linecap="round" fill="none" {extra}d="{path}"/>')


def line(text, x, y, pitch, bold=False, color=INK, extra="", anchor="start"):
    letters, width = typeset(text, bold)
    x -= {"start": 0, "middle": width * pitch / 2, "end": width * pitch}[anchor]
    return dots(set().union(*letters), x, y, pitch, color, extra)


def sheet(x, y, w, h, bar=38):
    """Continuous paper: pale green bars and punched tractor holes."""
    holes = "".join(
        f"M{cx - 9} {cy}a9 9 0 1 0 18 0a9 9 0 1 0-18 0z"
        for cy in range(int(y + bar / 2), int(y + h - 9), bar) for cx in (x + 26, x + w - 26))
    bars = "".join(f"M{x + 52} {by}h{w - 104}v{min(bar, y + h - by)}h-{w - 104}z"
                   for by in range(y + bar, y + h, 2 * bar))
    return (f'<path fill="{PAPER}" stroke="{EDGE}" stroke-width="2" fill-rule="evenodd" '
            f'd="M{x} {y}h{w}v{h}h-{w}z{holes}"/><path fill="{BAR}" d="{bars}"/>'
            f'<path stroke="{EDGE}" stroke-width="2" stroke-dasharray="3 7" fill="none" '
            f'd="M{x + 52} {y}v{h}M{x + w - 52} {y}v{h}"/>')


def svg(name, w, h, title, body, css=""):
    style = (f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
             if css else "")
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{title}"><title>{title}</title>{style}{body}</svg>\n')


def printer():
    css = (
        ".feed{animation:feed 2.8s steps(24) both}@keyframes feed{from{transform:translateY(330px)}}"
        ".jam{transform-origin:640px 372px;transform:rotate(-2deg);animation:jam .25s 2.9s ease-out backwards}"
        "@keyframes jam{from{transform:rotate(0)}}"
        ".shake{animation:shake .12s 23 steps(2)}@keyframes shake{50%{transform:translateY(2px)}}"
        ".busy{opacity:0;animation:busy 2.9s steps(1)}@keyframes busy{0%,99%{opacity:1}}"
        ".stop{animation:stop 2.9s steps(1) backwards}@keyframes stop{0%,99%{opacity:0}}"
        ".led{animation:led 1.2s 2.9s steps(1) infinite}@keyframes led{50%{opacity:.25}}")
    _, width = typeset("Hey, I'm Mada", True)
    pitch = 850 / width
    _, small = typeset("Engineer and founder of Lamda, Paris")
    paper = (sheet(140, 48, 1000, 608)
             + line("Hey, I'm Mada", 640 + pitch / 2, 108, pitch, True, anchor="middle")
             + line("Engineer and founder of Lamda, Paris", 640, 284, 850 / small, anchor="middle"))
    vents = "".join(f"M{x} 450v64" for x in range(960, 1130, 20))
    body = (
        f'<clipPath id="c"><rect width="1280" height="560" rx="28"/></clipPath><g clip-path="url(#c)">'
        f'<rect width="1280" height="560" fill="{PINK}"/>'
        f'<g class="shake"><rect x="1180" y="392" width="54" height="92" rx="10" fill="{SLOT}"/>'
        f'<path stroke="{CASE_DARK}" stroke-width="4" d="M1204 406h30M1204 422h30M1204 438h30M1204 454h30M1204 470h30"/>'
        f'<rect x="112" y="358" width="1056" height="40" rx="14" fill="{SLOT}"/></g>'
        f'<g class="jam"><g class="feed">{paper}</g></g>'
        f'<g class="shake"><path fill="{CASE_LIGHT}" d="M112 378h1056l32 46h-1120z"/>'
        f'<path fill="{CASE}" d="M80 424h1120v160h-1120z"/>'
        f'<path stroke="{CASE_DARK}" stroke-width="3" d="M80 424h1120"/>'
        f'<rect x="136" y="448" width="372" height="72" rx="8" fill="{LCD}"/>'
        + line("PRINTING", 160, 469, 5, color=LCD_ON, extra='class="busy" ')
        + line("PAPER JAM", 160, 469, 5, color=LCD_ON, extra='class="stop" ')
        + f'<circle cx="556" cy="484" r="11" fill="{CASE_DARK}"/>'
        f'<g class="stop"><circle class="led" cx="556" cy="484" r="11" fill="{RED}"/></g>'
        f'<rect x="600" y="462" width="84" height="44" rx="8" fill="{CASE_LIGHT}" stroke="{CASE_DARK}" stroke-width="3"/>'
        f'<rect x="700" y="462" width="84" height="44" rx="8" fill="{CASE_LIGHT}" stroke="{CASE_DARK}" stroke-width="3"/>'
        f'<path stroke="{CASE_DARK}" stroke-width="6" stroke-linecap="round" d="{vents}"/></g></g>')
    svg("printer", 1280, 560, "Hey, I'm Mada. Engineer and founder of Lamda, Paris.", body, css)


def project(file, name, status):
    w, h, pitch, x, y = 1280, 190, 7.4, 92, 40
    css, letters = "", typeset(name, True)[0]
    body = sheet(1, 1, w - 2, h - 2)
    if status == "live":
        body += dots(set().union(*letters), x, y, pitch)
    else:
        done, rest = set().union(*letters[:3]), set().union(*letters[3:])
        first, last = min(c for c, _ in rest), max(c for c, _ in rest)
        body += dots(done, x, y, pitch) + dots(rest, x, y, pitch, FAINT)
        steps = [range(c, c + 3) for c in range(first, last + 1, 3)]
        for i, cols in enumerate(steps):
            at = 5 + 50 * i / len(steps)
            css += (f".p{i}{{animation:p{i} 6s steps(1) infinite}}"
                    f"@keyframes p{i}{{0%{{opacity:0}}{at:.1f}%,94%{{opacity:1}}95%,to{{opacity:0}}}}")
            shown = "" if i < len(steps) * .4 else 'opacity="0" '
            body += dots({c for c in rest if c[0] in cols}, x, y, pitch, extra=f'class="p{i}" {shown}')
        start, travel = x + first * pitch, (last - first + 1) * pitch
        css += (f".head{{transform:translateX({travel * .4:.0f}px);animation:head 6s infinite}}"
                f"@keyframes head{{0%,5%{{transform:none;animation-timing-function:steps({len(steps)})}}"
                f"55%{{transform:translateX({travel:.0f}px);animation-timing-function:ease-in-out}}70%,to{{transform:none}}}}")
        body += (f'<path stroke="{CASE_DARK}" stroke-width="6" d="M62 20h1156"/>'
                 f'<g class="head"><path fill="{SLOT}" d="M{start - 8:.0f} 6h64v30h-20l-6 12h-12l-6-12h-20z"/>'
                 f'<path fill="{RED}" d="M{start:.0f} 13h48v8h-48z"/></g>')
    body += line(status, w - 92, y + 7 * pitch - 21, 6, anchor="end")
    svg(file, w, h, f"{name}, {status}", body, css)


def stack():
    w, h, cell = 1280, 458, 280
    body = sheet(1, 1, w - 2, h - 2)
    for i, (logo, label) in enumerate(STACK):
        cx, y = 80 + cell * (i % 4) + cell / 2, 38 + 204 * (i // 4)
        rows = LOGOS[logo].split()
        cells = {(px, py) for py, row in enumerate(rows) for px, c in enumerate(row) if c == "#"}
        body += dots(cells, cx - 13 * 4.6 + 2.3, y, 4.6) + line(label, cx, y + 140, 4, anchor="middle")
    svg("stack", w, h, "Stack: " + ", ".join(label for _, label in STACK), body)


printer()
for item in PROJECTS:
    project(*item)
stack()
