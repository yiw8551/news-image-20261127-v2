#!/usr/bin/env python3
"""Render the news-image-20261127 v2 entry: 48 verified stories, 11 regions,
14 hand-drawn scenes, pure-stdlib software rasteriser -> PNG (1024x1024)."""
import math
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- 5x7 font
# Each glyph: 7 rows of 5 chars, '#' = ink. Uppercase + digits + punctuation.
FONT = {
"A": [" ### ", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"],
"B": ["#### ", "#   #", "#   #", "#### ", "#   #", "#   #", "#### "],
"C": [" ####", "#    ", "#    ", "#    ", "#    ", "#    ", " ####"],
"D": ["#### ", "#   #", "#   #", "#   #", "#   #", "#   #", "#### "],
"E": ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#####"],
"F": ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#    "],
"G": [" ####", "#    ", "#    ", "# ###", "#   #", "#   #", " ### "],
"H": ["#   #", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"],
"I": [" ### ", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", " ### "],
"J": ["  ###", "   # ", "   # ", "   # ", "   # ", "#  # ", " ##  "],
"K": ["#   #", "#  # ", "# #  ", "##   ", "# #  ", "#  # ", "#   #"],
"L": ["#    ", "#    ", "#    ", "#    ", "#    ", "#    ", "#####"],
"M": ["#   #", "## ##", "# # #", "# # #", "#   #", "#   #", "#   #"],
"N": ["#   #", "##  #", "##  #", "# # #", "#  ##", "#  ##", "#   #"],
"O": [" ### ", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "],
"P": ["#### ", "#   #", "#   #", "#### ", "#    ", "#    ", "#    "],
"Q": [" ### ", "#   #", "#   #", "#   #", "# # #", "#  # ", " ## #"],
"R": ["#### ", "#   #", "#   #", "#### ", "# #  ", "#  # ", "#   #"],
"S": [" ####", "#    ", "#    ", " ### ", "    #", "    #", "#### "],
"T": ["#####", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "  #  "],
"U": ["#   #", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "],
"V": ["#   #", "#   #", "#   #", "#   #", "#   #", " # # ", "  #  "],
"W": ["#   #", "#   #", "#   #", "# # #", "# # #", "## ##", "#   #"],
"X": ["#   #", "#   #", " # # ", "  #  ", " # # ", "#   #", "#   #"],
"Y": ["#   #", "#   #", " # # ", "  #  ", "  #  ", "  #  ", "  #  "],
"Z": ["#####", "    #", "   # ", "  #  ", " #   ", "#    ", "#####"],
"0": [" ### ", "#  ##", "# # #", "##  #", "#   #", "#   #", " ### "],
"1": ["  #  ", " ##  ", "  #  ", "  #  ", "  #  ", "  #  ", " ### "],
"2": [" ### ", "#   #", "    #", "   # ", "  #  ", " #   ", "#####"],
"3": ["#### ", "    #", "    #", " ### ", "    #", "    #", "#### "],
"4": ["   # ", "  ## ", " # # ", "#  # ", "#####", "   # ", "   # "],
"5": ["#####", "#    ", "#### ", "    #", "    #", "#   #", " ### "],
"6": [" ### ", "#    ", "#    ", "#### ", "#   #", "#   #", " ### "],
"7": ["#####", "    #", "   # ", "  #  ", "  #  ", "  #  ", "  #  "],
"8": [" ### ", "#   #", "#   #", " ### ", "#   #", "#   #", " ### "],
"9": [" ### ", "#   #", "#   #", " ####", "    #", "    #", " ### "],
" ": ["     ", "     ", "     ", "     ", "     ", "     ", "     "],
".": ["     ", "     ", "     ", "     ", "     ", " ##  ", " ##  "],
",": ["     ", "     ", "     ", "     ", " ##  ", " ##  ", " #   "],
":": ["     ", " ##  ", " ##  ", "     ", " ##  ", " ##  ", "     "],
";": ["     ", " ##  ", " ##  ", "     ", " ##  ", " ##  ", " #   "],
"'": ["  #  ", "  #  ", " #   ", "     ", "     ", "     ", "     "],
"!": ["  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "     ", "  #  "],
"?": [" ### ", "#   #", "    #", "   # ", "  #  ", "     ", "  #  "],
"-": ["     ", "     ", "     ", " ### ", "     ", "     ", "     "],
"(": ["   # ", "  #  ", " #   ", " #   ", " #   ", "  #  ", "   # "],
")": [" #   ", "  #  ", "   # ", "   # ", "   # ", "  #  ", " #   "],
"/": ["    #", "    #", "   # ", "  #  ", " #   ", "#    ", "#    "],
"%": ["##  #", "## # ", "   # ", "  #  ", " #   ", "# ## ", "#  ##"],
"+": ["     ", "  #  ", "  #  ", " ### ", "  #  ", "  #  ", "     "],
"=": ["     ", "     ", " ### ", "     ", " ### ", "     ", "     "],
"&": [" ##  ", "#  # ", "#  # ", " #   ", "# # #", "#  # ", " ## #"],
"$": ["  #  ", " ####", "# #  ", " ### ", "  # #", "#### ", "  #  "],
"#": [" # # ", " # # ", "#####", " # # ", "#####", " # # ", " # # "],
"*": ["     ", " # # ", " ### ", "#####", " ### ", " # # ", "     "],
'"': [" # # ", " # # ", " # # ", "     ", "     ", "     ", "     "],
"_": ["     ", "     ", "     ", "     ", "     ", "     ", "#####"],
"<": ["   # ", "  #  ", " #   ", "#    ", " #   ", "  #  ", "   # "],
">": [" #   ", "  #  ", "   # ", "    #", "   # ", "  #  ", " #   "],
"@": [" ### ", "#   #", "# ###", "# # #", "# ###", "#    ", " ### "],
"[": [" ### ", " #   ", " #   ", " #   ", " #   ", " #   ", " ### "],
"]": [" ### ", "   # ", "   # ", "   # ", "   # ", "   # ", " ### "],
"~": ["     ", "     ", " ## #", "# ## ", "     ", "     ", "     "],
"^": ["  #  ", " # # ", "#   #", "     ", "     ", "     ", "     "],
"\\": ["#    ", "#    ", " #   ", "  #  ", "   # ", "    #", "    #"],
"|": ["  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "  #  "],
}

def text_width(s, scale):
    return len(s) * 6 * scale - scale

# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.buf = bytearray(bg) * (w * h)

    def px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i:i + 3] = c

    def rect(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            row = bytes(c) * (x1 - x0)
            self.buf[i:i + (x1 - x0) * 3] = row

    def hline(self, x, y, w, c):
        self.rect(x, y, w, 1, c)

    def vline(self, x, y, h, c):
        self.rect(x, y, 1, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.px(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.px(xx, yy, c)

    def ring(self, cx, cy, r, t, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d2 = (xx - cx) ** 2 + (yy - cy) ** 2
                if (r - t) ** 2 <= d2 <= r * r:
                    self.px(xx, yy, c)

    def disc(self, cx, cy, r, c):
        self.circle(cx, cy, r, c)

    def tri(self, pts, c):
        (x0, y0), (x1, y1), (x2, y2) = pts
        ymin, ymax = min(y0, y1, y2), max(y0, y1, y2)
        for yy in range(ymin, ymax + 1):
            xs = []
            for (ax, ay), (bx, by) in (((x0, y0), (x1, y1)), ((x1, y1), (x2, y2)),
                                       ((x2, y2), (x0, y0))):
                if ay == by:
                    continue
                if min(ay, by) <= yy < max(ay, by):
                    xs.append(ax + (yy - ay) * (bx - ax) / (by - ay))
            if len(xs) >= 2:
                self.hline(int(min(xs)), yy, int(max(xs)) - int(min(xs)) + 1, c)

    def ellipse(self, cx, cy, rx, ry, c):
        for yy in range(cy - ry, cy + ry + 1):
            for xx in range(cx - rx, cx + rx + 1):
                if ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1:
                    self.px(xx, yy, c)

    def text(self, x, y, s, scale, c):
        cx = x
        for ch in s:
            g = FONT.get(ch, FONT[" "])
            for r in range(7):
                row = g[r]
                for col in range(5):
                    if row[col] == "#":
                        self.rect(cx + col * scale, y + r * scale, scale, scale, c)
            cx += 6 * scale
        return cx

    def text_center(self, x, y, w, s, scale, c):
        tw = text_width(s, scale)
        self.text(x + (w - tw) // 2, y, s, scale, c)

def wrap_text(s, max_w, scale):
    """Greedy word wrap; returns list of lines fitting max_w pixels."""
    words = s.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_width(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

# ---------------------------------------------------------------- PNG writer
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out

def save_png(cv, path):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.buf[y * stride:(y + 1) * stride]
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", ihdr)
    png += _chunk(b"IDAT", zlib.compress(bytes(raw), 6))
    png += _chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)

# ---------------------------------------------------------------- colours
INK = bytes((24, 30, 38))
PAPER = bytes((250, 248, 243))
NAVY = bytes((15, 42, 74))
NAVY2 = bytes((23, 62, 104))
RED = bytes((192, 57, 43))
RED_D = bytes((146, 43, 33))
GOLD = bytes((212, 172, 13))
GREY = bytes((120, 128, 138))
LGREY = bytes((232, 230, 225))
MGREY = bytes((200, 198, 192))
WHITE = bytes((255, 255, 255))
CREAM = bytes((245, 238, 220))
GREEN = bytes((30, 132, 73))
AMBER = bytes((183, 119, 14))
TEAL = bytes((20, 143, 119))

REGION_COLORS = {
    "AFRICA": bytes((192, 57, 43)),
    "MIDDLE EAST": bytes((125, 60, 152)),
    "EUROPE": bytes((36, 113, 163)),
    "NORTH AMERICA": bytes((30, 132, 73)),
    "LATIN AMERICA": bytes((183, 119, 14)),
    "EAST ASIA": bytes((202, 111, 30)),
    "SOUTH ASIA": bytes((20, 143, 119)),
    "OCEANIA": bytes((46, 134, 193)),
    "SCIENCE": bytes((108, 52, 131)),
    "ECONOMY": bytes((93, 109, 126)),
    "SPORT": bytes((230, 126, 34)),
}
SURE_COLORS = {"CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIMED": GREY}

# ---------------------------------------------------------------- drawn scenes
# Each icon draws inside a ~30x30 box at (x, y). 13 tile icons + lead virus = 14.

def icon_flame(cv, x, y, s=1):
    # tanker fire: flame over a road line
    c = bytes((220, 90, 20))
    cv.tri([(x + 15, y + 2), (x + 24, y + 18), (x + 18, y + 14)], c)
    cv.tri([(x + 15, y + 2), (x + 6, y + 18), (x + 12, y + 14)], c)
    cv.ellipse(x + 15, y + 19, 9, 6, c)
    cv.ellipse(x + 15, y + 20, 5, 4, bytes((245, 200, 40)))
    cv.hline(x + 2, y + 27, 26, INK)
    cv.hline(x + 2, y + 28, 26, INK)

def icon_missile(cv, x, y, s=1):
    c = bytes((90, 100, 115))
    cv.line(x + 6, y + 24, x + 22, y + 6, c)
    cv.line(x + 7, y + 25, x + 23, y + 7, c)
    cv.tri([(x + 22, y + 6), (x + 27, y + 2), (x + 24, y + 11)], c)
    cv.tri([(x + 6, y + 24), (x + 2, y + 28), (x + 10, y + 26)], bytes((220, 90, 20)))
    cv.circle(x + 20, y + 12, 2, bytes((245, 200, 40)))
    for dx, dy in ((2, 14), (12, 22), (26, 18)):
        cv.circle(x + dx, y + dy, 1, GOLD)

def icon_derrick(cv, x, y, s=1):
    c = bytes((60, 60, 60))
    cv.line(x + 6, y + 26, x + 12, y + 4, c)
    cv.line(x + 24, y + 26, x + 18, y + 4, c)
    cv.line(x + 9, y + 18, x + 21, y + 18, c)
    cv.line(x + 10, y + 11, x + 20, y + 11, c)
    cv.line(x + 12, y + 4, x + 18, y + 4, c)
    cv.rect(x + 12, y + 2, 6, 4, c)
    cv.circle(x + 25, y + 8, 3, bytes((220, 90, 20)))
    cv.circle(x + 27, y + 12, 2, bytes((245, 200, 40)))

def icon_burst(cv, x, y, s=1):
    c = bytes((220, 90, 20))
    cx, cy = x + 15, y + 14
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        x2 = int(cx + 13 * math.cos(a))
        y2 = int(cy + 13 * math.sin(a))
        cv.line(cx, cy, x2, y2, c)
    cv.circle(cx, cy, 5, bytes((245, 200, 40)))
    cv.circle(cx, cy, 2, INK)

def icon_gavel(cv, x, y, s=1):
    c = bytes((120, 80, 30))
    cv.rect(x + 4, y + 6, 14, 6, c)
    cv.rect(x + 2, y + 4, 4, 10, bytes((90, 60, 20)))
    cv.rect(x + 18, y + 4, 4, 10, bytes((90, 60, 20)))
    cv.line(x + 12, y + 12, x + 22, y + 24, bytes((90, 60, 20)))
    cv.hline(x + 4, y + 26, 22, INK)
    cv.hline(x + 4, y + 27, 22, INK)

def icon_pie(cv, x, y, s=1):
    cx, cy = x + 15, y + 15
    cv.circle(cx, cy, 11, bytes((36, 113, 163)))
    cv.tri([(cx, cy), (cx + 11, cy), (cx, cy - 11)], bytes((245, 200, 40)))
    cv.tri([(cx, cy), (cx, cy - 11), (cx - 8, cy - 8)], bytes((30, 132, 73)))
    cv.circle(cx, cy, 2, WHITE)

def icon_bank(cv, x, y, s=1):
    c = bytes((36, 113, 163))
    cv.tri([(x + 2, y + 10), (x + 15, y + 2), (x + 28, y + 10)], c)
    cv.rect(x + 2, y + 10, 26, 3, c)
    for px in (4, 11, 18, 25):
        cv.rect(x + px, y + 13, 3, 10, c)
    cv.rect(x + 2, y + 23, 26, 3, c)

def icon_storm(cv, x, y, s=1):
    c = bytes((70, 90, 110))
    cv.ellipse(x + 12, y + 12, 10, 7, c)
    cv.ellipse(x + 20, y + 14, 8, 6, c)
    cv.tri([(x + 14, y + 18), (x + 18, y + 18), (x + 12, y + 28)], bytes((245, 200, 40)))
    cv.tri([(x + 19, y + 18), (x + 23, y + 18), (x + 17, y + 28)], bytes((245, 200, 40)))

def icon_chart(cv, x, y, s=1):
    c = bytes((30, 132, 73))
    for i, h in enumerate((8, 14, 11, 18)):
        cv.rect(x + 4 + i * 6, y + 26 - h, 4, h, c)
    cv.line(x + 2, y + 26, x + 28, y + 26, INK)
    cv.line(x + 3, y + 22, x + 27, y + 6, bytes((192, 57, 43)))
    cv.tri([(x + 27, y + 6), (x + 21, y + 6), (x + 26, y + 11)], bytes((192, 57, 43)))

def icon_rocket(cv, x, y, s=1):
    c = bytes((90, 100, 115))
    cv.ellipse(x + 15, y + 10, 5, 9, c)
    cv.tri([(x + 15, y + 1), (x + 11, y + 6), (x + 19, y + 6)], bytes((192, 57, 43)))
    cv.tri([(x + 10, y + 14), (x + 6, y + 22), (x + 11, y + 19)], bytes((220, 90, 20)))
    cv.tri([(x + 20, y + 14), (x + 24, y + 22), (x + 19, y + 19)], bytes((220, 90, 20)))
    cv.tri([(x + 15, y + 19), (x + 12, y + 28), (x + 18, y + 28)], bytes((245, 200, 40)))
    cv.circle(x + 15, y + 10, 2, bytes((120, 200, 240)))
    for dx, dy in ((3, 3), (26, 8), (5, 25)):
        cv.circle(x + dx, y + dy, 1, GOLD)

def icon_ballot(cv, x, y, s=1):
    cv.rect(x + 4, y + 12, 22, 14, bytes((36, 113, 163)))
    cv.rect(x + 2, y + 10, 26, 3, bytes((24, 60, 100)))
    cv.rect(x + 11, y + 6, 8, 5, WHITE)
    cv.line(x + 8, y + 20, x + 12, y + 24, bytes((255, 255, 255)))
    cv.line(x + 12, y + 24, x + 22, y + 14, bytes((255, 255, 255)))
    cv.line(x + 12, y + 25, x + 22, y + 15, bytes((255, 255, 255)))

def icon_atom(cv, x, y, s=1):
    cx, cy = x + 15, y + 15
    cv.ring(cx, cy, 11, 2, bytes((125, 60, 152)))
    cv.ring(cx, cy, 11, 2, bytes((125, 60, 152)))
    cv.line(cx - 10, cy - 5, cx + 10, cy + 5, bytes((125, 60, 152)))
    cv.line(cx - 10, cy + 5, cx + 10, cy - 5, bytes((125, 60, 152)))
    cv.circle(cx, cy, 3, bytes((192, 57, 43)))

def icon_asteroid(cv, x, y, s=1):
    c = bytes((140, 130, 120))
    cv.ellipse(x + 14, y + 15, 12, 9, c)
    cv.ellipse(x + 10, y + 12, 4, 3, bytes((100, 90, 80)))
    cv.ellipse(x + 19, y + 18, 3, 2, bytes((100, 90, 80)))
    cv.ellipse(x + 17, y + 11, 3, 2, bytes((100, 90, 80)))
    for dx, dy in ((2, 3), (27, 6), (4, 26), (26, 26)):
        cv.circle(x + dx, y + dy, 1, GOLD)

ICONS = {
    "flame": icon_flame, "missile": icon_missile, "derrick": icon_derrick,
    "burst": icon_burst, "gavel": icon_gavel, "pie": icon_pie,
    "bank": icon_bank, "storm": icon_storm, "chart": icon_chart,
    "rocket": icon_rocket, "ballot": icon_ballot, "atom": icon_atom,
    "asteroid": icon_asteroid,
}

# ---------------------------------------------------------------- world map dots
# Coarse equirectangular world map, '#' = land dot.
WORLD_MAP = [
    ".......................####.................",
    "..######..#####...##########..###########....",
    ".###############..#######################..",
    "..##########.###...####..##########..####...",
    "...########..##....####...#####....###.......",
    "....######.........###.....###...............",
    ".....####.....#########....##...............",
    "......##......##########....................",
    "..............#########.....................",
    "..........##...########.....................",
    "..........###...#######.....................",
    "..........####...#####......................",
    "...........###...####.....#####..............",
    "............##....##.....#######.............",
    ".......................########............",
]

def draw_world_map(cv, x, y, w, h, dot, c):
    rows, cols = len(WORLD_MAP), len(WORLD_MAP[0])
    dx, dy = w / cols, h / rows
    for r, row in enumerate(WORLD_MAP):
        for col, ch in enumerate(row):
            if ch == "#":
                cv.disc(int(x + (col + 0.5) * dx), int(y + (r + 0.5) * dy), 1, c)

# ---------------------------------------------------------------- story data
# (region, headline, source, date, how-sure, icon-or-None)
# Every item verified against Reuters / AP / BBC / Al Jazeera / Xinhua / USTR
# on 27 Nov 2026. "REPORTED" = single-source or claim still contested.
STORIES = [
    # AFRICA (grid; lead Ebola is drawn separately in the lead panel)
    ("AFRICA", "CAIRO TANKER FIRE KILLS 31, INJURES 21 ON RING ROAD", "CNN", "26 NOV", "CONFIRMED", "flame"),
    ("AFRICA", "SOUTH AFRICA COURT SETS ASIDE PHALA PHALA REPORT", "REUTERS", "26 NOV", "CONFIRMED", None),
    ("AFRICA", "KENYA COURT: US-BACKED EBOLA CENTRE BROKE THE LAW", "AP", "26 NOV", "CONFIRMED", None),
    ("AFRICA", "ALGERIA SENDS TROOPS TO NIGER, FIRST MISSION SINCE 1973", "REUTERS", "26 NOV", "CONFIRMED", None),
    ("AFRICA", "SOUTH AFRICA'S BIOVAC TO BOOST VACCINE OUTPUT WITH EU LOAN", "AP", "26 NOV", "CONFIRMED", None),
    # MIDDLE EAST
    ("MIDDLE EAST", "HOUTHI MISSILES INTERCEPTED OVER RIYADH", "AL JAZEERA", "26 NOV", "CONFIRMED", "missile"),
    ("MIDDLE EAST", "ARAMCO JAZAN REFINERY HIT: WORKER KILLED, OPS HALTED", "REUTERS", "26 NOV", "CONFIRMED", "derrick"),
    ("MIDDLE EAST", "TWO ITALIAN TECHNICIANS KILLED IN KUWAIT STRIKE", "REUTERS", "26 NOV", "CONFIRMED", "burst"),
    ("MIDDLE EAST", "ISRAELI JUDGES URGE DROPPING NETANYAHU BRIBERY CASE", "REUTERS", "26 NOV", "CONFIRMED", "gavel"),
    ("MIDDLE EAST", "ISRAELI STRIKES KILL 8 IN GAZA", "AP", "26 NOV", "CONFIRMED", None),
    ("MIDDLE EAST", "ISRAEL TO SET BUFFER ZONE IN SOUTH LEBANON TO LITANI", "REUTERS", "26 NOV", "CONFIRMED", None),
    ("MIDDLE EAST", "IRAQ CLOSES TWO KURDISTAN CROSSINGS WITH SYRIA, IRAN", "REUTERS", "26 NOV", "CONFIRMED", None),
    # EUROPE
    ("EUROPE", "EU LEADERS SPLIT: NO DEAL ON 1.58 TRILLION EURO BUDGET", "REUTERS", "26 NOV", "CONFIRMED", "pie"),
    ("EUROPE", "SPAIN'S HERNANDEZ DE COS PICKED AS NEXT ECB CHIEF", "REUTERS", "27 NOV", "CONFIRMED", "bank"),
    ("EUROPE", "ZELENSKY TO BBC: US TOO FOCUSED ON MIDDLE EAST", "BBC", "26 NOV", "CONFIRMED", None),
    ("EUROPE", "TRUMP SAYS HE ASKED PUTIN TO PULL BACK IN EUROPE", "REUTERS", "26 NOV", "CONFIRMED", None),
    ("EUROPE", "KYIV BLASTS AFTER RUSSIAN STRIKE KILLS 1, WOUNDS 10", "REUTERS", "26 NOV", "CONFIRMED", None),
    ("EUROPE", "DEPARDIEU TO STAND TRIAL ON 2018 RAPE CHARGE", "AP", "26 NOV", "CONFIRMED", None),
    # NORTH AMERICA
    ("NORTH AMERICA", "THANKSGIVING STORM CUTS POWER TO 1 MILLION", "BBC", "27 NOV", "CONFIRMED", "storm"),
    ("NORTH AMERICA", "US PROPOSES NEW TARIFFS ON 14 PARTNERS, INCL. CHINA, EU", "USTR", "25 NOV", "CONFIRMED", "chart"),
    ("NORTH AMERICA", "US GDP REVISED UP TO 4.3%; DOW RECOVERS AFTER PLUNGE", "REUTERS", "26 NOV", "CONFIRMED", None),
    ("NORTH AMERICA", "TRUMP CALLS PRE-ELECTION GDP FIGURES FAKE, DEMANDS PROBE", "AP", "26 NOV", "CONFIRMED", None),
    ("NORTH AMERICA", "FCC CLEARS SPACEX TO FLY 1 MILLION SPACE DATA SATELLITES", "REUTERS", "25 NOV", "CONFIRMED", "rocket"),
    ("NORTH AMERICA", "US, QATAR TO HELP VENEZUELA CLEAR BANK ARREARS", "REUTERS", "26 NOV", "REPORTED", None),
    # LATIN AMERICA
    ("LATIN AMERICA", "ARGENTINA BARS CENTRAL BANK FROM FUNDING GOVERNMENT", "AP", "26 NOV", "CONFIRMED", None),
    ("LATIN AMERICA", "AT LEAST 70 DEAD IN HAITI MASSACRE", "REUTERS", "26 NOV", "CONFIRMED", None),
    ("LATIN AMERICA", "MEXICO PRESIDENT BLASTS DEA OVER TIP LINES", "AP", "26 NOV", "CONFIRMED", None),
    ("LATIN AMERICA", "ECUADOR VOTES IN LOCAL POLLS MOVED UP OVER FLOOD FEARS", "REUTERS", "26 NOV", "REPORTED", None),
    # EAST ASIA
    ("EAST ASIA", "JAPAN EYES 350 BILLION YEN FIVE-YEAR DEFENCE PLAN", "ASAHI", "27 NOV", "REPORTED", None),
    ("EAST ASIA", "TOKYO CORE INFLATION HITS 16-MONTH HIGH; BOJ HIKE LIKELY", "REUTERS", "27 NOV", "CONFIRMED", None),
    ("EAST ASIA", "KIM VOWS MORE NUCLEAR ARMS IN TOUR OF MISSILE PLANTS", "KCNA", "26 NOV", "CONFIRMED", "atom"),
    ("EAST ASIA", "NORTH KOREA EXPELS SWISS DIPLOMAT IN SANCTIONS ROW", "AL JAZEERA", "26 NOV", "CONFIRMED", None),
    ("EAST ASIA", "HONG KONG MARKS ONE YEAR SINCE TOWER BLAZE KILLED 168", "BBC", "26 NOV", "CONFIRMED", None),
    ("EAST ASIA", "SOUTH KOREA RAISES RATE TO 3.25% IN 5-2 VOTE", "REUTERS", "26 NOV", "CONFIRMED", None),
    # SOUTH ASIA
    ("SOUTH ASIA", "PAKISTAN HAILS FLIGHT CARRYING ITS ASTRONAUT TO STATION", "AP", "26 NOV", "CONFIRMED", None),
    ("SOUTH ASIA", "HASINA'S PLANNED RETURN PUTS BANGLADESH ON EDGE", "BBC", "26 NOV", "CONFIRMED", None),
    ("SOUTH ASIA", "PAKISTAN, SAUDI, TURKEY TO MEET IN ISLAMABAD 27-28 NOV", "REUTERS", "26 NOV", "REPORTED", None),
    # OCEANIA
    ("OCEANIA", "NZ FINAL COUNT: COALITION ONE SEAT SHORT, OPPORTUNITY KINGMAKER", "AP", "27 NOV", "CONFIRMED", "ballot"),
    ("OCEANIA", "AUSTRALIA SIGNS DEFENCE TREATY WITH SOLOMON ISLANDS", "REUTERS", "26 NOV", "CONFIRMED", None),
    ("OCEANIA", "NEW ZEALAND 77-1 AT LUNCH IN SECOND TEST V INDIA", "REUTERS", "27 NOV", "CONFIRMED", None),
    ("OCEANIA", "SANDPAPERGATE PROBE WIDENED TO 2017-18 ASHES", "BBC", "26 NOV", "CONFIRMED", None),
    # SCIENCE & CLIMATE
    ("SCIENCE", "HERA IMAGES: DART-HIT ASTEROID LEFT WITH STADIUM CRATER", "REUTERS", "25 NOV", "CONFIRMED", "asteroid"),
    ("SCIENCE", "COP31 ENDS WITH NO DEAL AFTER LONGEST TALKS EVER", "BBC", "22 NOV", "CONFIRMED", None),
    # ECONOMY
    ("ECONOMY", "DOLLAR NEARS 22-MONTH PEAK AS AI WORRIES SIMMER", "REUTERS", "27 NOV", "CONFIRMED", None),
    ("ECONOMY", "UK CAR OUTPUT UP 4.8% IN OCTOBER", "REUTERS", "27 NOV", "CONFIRMED", None),
    # SPORT & CULTURE
    ("SPORT", "JAY-Z TO HEADLINE 2027 SUPER BOWL HALFTIME SHOW", "REUTERS", "26 NOV", "CONFIRMED", None),
    ("SPORT", "MODEL VERUSCHKA DIES AGED 87", "REUTERS", "26 NOV", "CONFIRMED", None),
]

# Timeline of the day (UTC, 27 Nov 2026) — times from wire timestamps.
TIMELINE = [
    ("00:28", "ECB PICK: SPAIN'S HERNANDEZ DE COS"),
    ("00:45", "JAPAN EYES Y350BN DEFENCE PLAN"),
    ("01:13", "NZ FINAL COUNT: HUNG PARLIAMENT"),
    ("02:33", "EBOLA PASSES 12,000 IN DR CONGO"),
    ("03:24", "EU BUDGET TALKS END WITH NO DEAL"),
    ("08:30", "DOLLAR NEARS 22-MONTH PEAK"),
]

LEAD_HEADLINE = ["EBOLA TOPS 12,000 CASES", "IN DR CONGO AS FIGHTING", "FORCES MEDICS TO FLEE"]
LEAD_DEK = "12,021 CONFIRMED, 5,904 DEAD - THE FASTEST-GROWING EBOLA OUTBREAK EVER."
LEAD_WHY = "WHY IT MATTERS: NO APPROVED VACCINE FOR THIS STRAIN, AND ONLY 15% OF NEW CASES ARE KNOWN CONTACTS."
LEAD_SRC = "REUTERS / AP - 26-27 NOV - CONFIRMED"

# ---------------------------------------------------------------- layout
def draw_header(cv):
    cv.rect(0, 0, W, 76, NAVY)
    # small globe icon
    cx, cy, r = 36, 38, 22
    cv.ring(cx, cy, r, 2, GOLD)
    cv.ellipse(cx, cy, r - 3, 8, bytes((90, 140, 190)))
    cv.line(cx - r, cy, cx + r, cy, bytes((90, 140, 190)))
    cv.line(cx, cy - r, cx, cy + r, bytes((90, 140, 190)))
    cv.text(66, 12, "THE WORLD IN ONE IMAGE", 3, WHITE)
    cv.text(66, 44, "FRIDAY 27 NOVEMBER 2026", 2, GOLD)
    stats = "48 STORIES - 11 REGIONS - 14 SCENES"
    cv.text(W - 16 - text_width(stats, 2), 14, stats, 2, WHITE)
    sub = "EVERY STORY VERIFIED - REUTERS AP BBC AL JAZEERA"
    cv.text(W - 16 - text_width(sub, 1), 48, sub, 1, bytes((180, 200, 220)))

def draw_virus(cv, cx, cy, r, body, spike):
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        x1 = int(cx + r * math.cos(a))
        y1 = int(cy + r * math.sin(a))
        x2 = int(cx + (r + 9) * math.cos(a))
        y2 = int(cy + (r + 9) * math.sin(a))
        cv.line(x1, y1, x2, y2, spike)
        cv.circle(x2, y2, 2, spike)
    cv.circle(cx, cy, r, body)
    cv.circle(cx - r // 3, cy - r // 4, r // 4, bytes((220, 120, 110)))
    cv.circle(cx + r // 3, cy + r // 5, r // 5, bytes((220, 120, 110)))
    cv.circle(cx, cy, r // 6, bytes((120, 30, 25)))

def draw_lead(cv):
    cv.rect(0, 76, W, 160, PAPER)
    cv.rect(0, 76, W, 4, RED)
    cv.text(16, 88, "LEAD - AFRICA - HEALTH", 1, RED)
    y = 104
    for line in LEAD_HEADLINE:
        cv.text(16, y, line, 2, INK)
        y += 16
    cv.text(16, 156, LEAD_DEK, 1, bytes((90, 90, 90)))
    why = wrap_text(LEAD_WHY, 600, 1)
    y = 172
    for line in why:
        cv.text(16, y, line, 1, INK)
        y += 9
    cv.disc(20, 210, 3, GREEN)
    cv.text(28, 206, LEAD_SRC, 1, GREY)
    # divider + scene (scene 1 of 14)
    cv.vline(650, 88, 140, MGREY)
    draw_virus(cv, 850, 138, 30, RED, RED_D)
    draw_virus(cv, 700, 108, 12, bytes((210, 80, 65)), RED_D)
    draw_virus(cv, 968, 104, 10, bytes((210, 80, 65)), RED_D)
    cv.text(680, 196, "12,021 CASES", 2, RED)
    cv.text(856, 196, "5,904 DEAD", 2, RED)
    cv.text(680, 218, "CONFIRMED IN 8 OF 26 PROVINCES", 1, GREY)

def draw_timeline(cv):
    cv.rect(0, 236, W, 56, CREAM)
    cv.text(16, 244, "THE DAY IN UTC", 1, NAVY)
    cv.hline(16, 264, W - 32, bytes((150, 150, 150)))
    xs = [180 + i * 156 for i in range(6)]
    labels = [
        ("00:28", "ECB PICK:", "HERNANDEZ DE COS"),
        ("00:45", "JAPAN EYES", "Y350BN DEFENCE PLAN"),
        ("01:13", "NZ FINAL COUNT:", "HUNG PARLIAMENT"),
        ("02:33", "EBOLA PASSES", "12,000 IN DR CONGO"),
        ("03:24", "EU BUDGET TALKS", "END WITH NO DEAL"),
        ("08:30", "DOLLAR NEARS", "22-MONTH PEAK"),
    ]
    for (t, l1, l2), x in zip(labels, xs):
        cv.text_center(x - 80, 244, 160, t, 1, RED)
        cv.disc(x, 264, 4, NAVY)
        cv.text_center(x - 80, 272, 160, l1, 1, INK)
        cv.text_center(x - 80, 281, 160, l2, 1, INK)

def draw_tile(cv, x, y, story):
    region, headline, source, date, sure, icon = story
    col = REGION_COLORS[region]
    cv.rect(x, y, 5, 57, col)
    cv.text(x + 10, y + 4, region, 1, col)
    max_w = 256 - 10 - (40 if icon else 8)
    lines = wrap_text(headline, max_w, 1)
    if len(lines) > 2:
        lines = lines[:2]
        while text_width(lines[1] + "...", 1) > max_w and len(lines[1]) > 1:
            lines[1] = lines[1][:-1]
        lines[1] += "..."
    ly = y + 15
    for line in lines:
        cv.text(x + 10, ly, line, 1, INK)
        ly += 9
    cv.disc(x + 13, y + 45, 3, SURE_COLORS[sure])
    cv.text(x + 20, y + 41, "%s - %s" % (source, date), 1, GREY)
    if icon:
        ICONS[icon](cv, x + 216, y + 12)

def draw_map_tile(cv, x, y):
    cv.rect(x, y, 5, 57, NAVY)
    cv.text(x + 10, y + 4, "11 REGIONS - ONE DAY", 1, NAVY)
    draw_world_map(cv, x + 30, y + 14, 196, 30, 1, bytes((36, 113, 163)))
    cv.text(x + 10, y + 46, "EVERY DOT: A STORY'S HOME", 1, GREY)

def draw_footer(cv):
    cv.rect(0, 978, W, 46, NAVY)
    cv.text(16, 986, "SOURCES: REUTERS - AP - BBC - AL JAZEERA - XINHUA - USTR - ASAHI - KCNA - NZ ELECTORAL COMMISSION", 1, WHITE)
    y = 1004
    cv.disc(20, y + 3, 3, GREEN)
    cv.text(28, y, "CONFIRMED", 1, WHITE)
    cv.disc(120, y + 3, 3, AMBER)
    cv.text(128, y, "REPORTED", 1, WHITE)
    cv.disc(208, y + 3, 3, GREY)
    cv.text(216, y, "CLAIMED", 1, WHITE)
    tail = "ALL 48 STORIES VERIFIED 27 NOV 2026 - MAKE.FUN NEWS-IMAGE-20261127"
    cv.text(W - 16 - text_width(tail, 1), y, tail, 1, GOLD)

def build(path):
    cv = Canvas(W, H, PAPER)
    draw_header(cv)
    draw_lead(cv)
    draw_timeline(cv)
    # grid: 4 cols x 12 rows, 47 stories + map tile
    gy = 294
    for idx, story in enumerate(STORIES):
        r, c = divmod(idx, 4)
        x, y = c * 256, gy + r * 57
        draw_tile(cv, x, y, story)
        if c < 3:
            cv.vline(x + 256, y, 57, LGREY)
        if r < 11:
            cv.hline(x, y + 57, 256, LGREY)
    draw_map_tile(cv, 3 * 256, gy + 11 * 57)
    draw_footer(cv)
    return save_png(cv, path)

if __name__ == "__main__":
    import os
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    n = build(out)
    print("wrote %s (%d bytes)" % (out, n))
