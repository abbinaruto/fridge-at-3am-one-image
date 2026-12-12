"""One Image: The Fridge at 3 A.M. entry for
u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.

Draws one 1024x1024 PNG to /output/entry.png: inside an open fridge at
3 a.m., the food is awake. The milk stands guard in sunglasses, the
cake pretends nobody touched it, the leftovers hold a meeting around a
pickle-jar table, and the pickles play poker for bottle-cap chips.
Pure Python 3.13 standard library: a tiny rasteriser (rects, ellipses,
polygons, thick lines, a 5x7 bitmap font) plus a zlib PNG encoder.
No downloads, no network, fully deterministic.
"""
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    row = bytes(rgb) * (x1 - x0)
    for y in range(max(0, y0), min(H, y1)):
        i = (y * W + x0) * 3
        px[i:i + len(row)] = row


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        if not 0 <= y < H:
            continue
        t = (y - cy) / ry
        half = int(rx * (1 - t * t) ** 0.5) if abs(t) < 1 else 0
        rect(cx - half, y, cx + half + 1, y + 1, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def ring(cx, cy, r, thick, rgb):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            d2 = (x - cx) ** 2 + (y - cy) ** 2
            if (r - thick) ** 2 <= d2 <= r * r:
                put(x, y, rgb)


def line(x0, y0, x1, y1, thick, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    r = max(1, thick // 2)
    for i in range(steps + 1):
        circle(int(x0 + (x1 - x0) * i / steps),
               int(y0 + (y1 - y0) * i / steps), r, rgb)


def poly(points, rgb):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for (ax, ay), (bx, by) in zip(points, points[1:] + points[:1]):
            if ay == by:
                continue
            if min(ay, by) <= y < max(ay, by):
                nodes.append(ax + (bx - ax) * (y - ay) / (by - ay))
        nodes.sort()
        for a, b in zip(nodes[::2], nodes[1::2]):
            rect(int(a), y, int(b) + 1, y + 1, rgb)


FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    "3": "11110 00001 00001 01110 00001 00001 11110",
    ":": "00000 00100 00100 00000 00100 00100 00000",
    "0": "01110 10001 10011 10101 11001 10001 01110",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


def text(x, y, s, scale, rgb):
    for ch in s:
        glyph = FONT[ch].split()
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == "1":
                    rect(x + gx * scale, y + gy * scale,
                         x + (gx + 1) * scale, y + (gy + 1) * scale, rgb)
        x += 6 * scale


def eyes(cx, cy, gap, r, look=0):
    for dx in (-gap, gap):
        circle(cx + dx, cy, r, (255, 255, 255))
        circle(cx + dx + look, cy, max(2, r // 2), (25, 25, 35))


def smile(cx, cy, r, rgb=(25, 25, 35)):
    import math
    for a in range(15, 166, 4):
        x = cx + int(r * math.cos(math.radians(a)))
        y = cy + int(r * 0.6 * math.sin(math.radians(a)))
        circle(x, y, 3, rgb)


# --- palette -------------------------------------------------------------
NIGHT = (16, 20, 44)
WALL = (26, 32, 66)
FLOOR = (12, 14, 32)
STEEL = (150, 165, 185)
STEEL_D = (105, 120, 145)
GLOW = (235, 246, 225)
GLOW2 = (205, 232, 205)
SHELF = (180, 205, 205)
INK = (25, 25, 35)

# --- the dark kitchen ----------------------------------------------------
rect(0, 0, W, H, NIGHT)
rect(0, 0, W, 800, WALL)
rect(0, 800, W, H, FLOOR)
for x in range(0, W, 128):                      # floor boards
    rect(x, 800, x + 3, H, (20, 24, 48))
# wall clock: three o'clock, nobody is supposed to be awake
circle(128, 150, 84, (240, 240, 230))
ring(128, 150, 84, 10, STEEL_D)
for dx, dy in [(0, -66), (66, 0), (0, 66), (-66, 0)]:
    circle(128 + dx, 150 + dy, 6, INK)
line(128, 150, 128, 96, 9, INK)                 # minute hand on 12
line(128, 150, 176, 150, 11, INK)               # hour hand on 3
circle(128, 150, 9, (200, 60, 60))

# --- the open fridge -----------------------------------------------------
ellipse(512, 500, 400, 460, (42, 54, 84))       # light spilling out
ellipse(512, 500, 360, 435, (58, 74, 96))
text(62, 262, "3:00", 5, (170, 190, 230))  # after the glow, stays readable
rect(212, 70, 812, 930, STEEL)                  # cabinet
rect(212, 70, 812, 96, STEEL_D)
rect(244, 110, 780, 900, GLOW)                  # lit interior
rect(244, 110, 780, 150, GLOW2)
circle(512, 132, 17, (255, 240, 160))           # the bulb
ring(512, 132, 26, 4, (255, 220, 110))
for sy in (372, 598, 824):                      # shelves
    rect(244, sy, 780, sy + 14, SHELF)
    rect(244, sy + 14, 780, sy + 20, (150, 180, 180))
rect(244, 884, 780, 900, SHELF)
# open door, swung to the right, jars asleep in its racks
poly([(812, 110), (958, 190), (958, 860), (812, 930)], STEEL)
poly([(830, 180), (940, 240), (940, 800), (830, 860)], (215, 235, 220))
for ry in (330, 540, 750):
    rect(838, ry, 934, ry + 12, SHELF)
for jx, jy, jc in [(856, 262, (220, 90, 70)), (898, 252, (240, 180, 60)),
                   (856, 472, (120, 190, 90)), (900, 462, (200, 120, 180)),
                   (862, 682, (240, 230, 200)), (904, 672, (150, 90, 60))]:
    rect(jx, jy, jx + 34, jy + 68, jc)
    rect(jx + 3, jy - 12, jx + 31, jy, STEEL_D)
    eyes(jx + 17, jy + 30, 8, 5)                # even the jars are awake
rect(846, 790, 926, 838, (250, 248, 235))       # the door sign
text(856, 800, "NO", 4, (200, 60, 60))
text(846, 822, "HUMANS", 2, (200, 60, 60))

# --- top shelf: the milk stands guard, the cake plays innocent ----------
rect(300, 218, 392, 372, (250, 250, 246))       # milk carton body
poly([(300, 218), (346, 168), (392, 218)], (230, 235, 240))
rect(300, 300, 392, 372, (70, 130, 220))        # blue label band
rect(312, 238, 380, 262, INK)                   # sunglasses
rect(300, 246, 312, 254, INK)
rect(380, 246, 392, 254, INK)
line(330, 330, 306, 356, 10, (250, 250, 246))   # arms akimbo
line(362, 330, 388, 356, 10, (250, 250, 246))
line(404, 372, 404, 210, 7, (240, 130, 40))     # carrot spear
poly([(404, 168), (390, 212), (418, 212)], (90, 180, 80))
# cake with a slice missing, looking anywhere but at you
ellipse(620, 330, 130, 42, (200, 200, 215))     # plate
rect(512, 238, 728, 332, (245, 205, 215))
ellipse(620, 240, 108, 30, (250, 225, 235))
poly([(620, 240), (728, 262), (728, 332), (620, 332)],
     (250, 238, 205))                           # the cut face: sponge
rect(620, 282, 728, 296, (245, 170, 195))       # jam layer in the cut
rect(620, 262, 728, 270, (250, 225, 235))       # icing line
for cx in (548, 596, 644):
    circle(cx, 228, 15, (215, 45, 70))          # cherries
    line(cx, 214, cx + 10, 196, 4, (90, 60, 40))
eyes(566, 282, 22, 13, look=-6)                 # eyes slid sideways
line(540, 316, 592, 310, 6, INK)                # flat, innocent mouth
for cx, cy in [(700, 356), (726, 366), (676, 368)]:
    circle(cx, cy, 6, (245, 205, 215))          # crumbs give it away

# --- middle shelf: the leftovers hold a meeting --------------------------
ellipse(512, 566, 120, 30, (150, 90, 60))       # pickle-jar-lid table
rect(492, 566, 532, 598, (120, 70, 45))
rect(462, 512, 562, 556, (250, 248, 240))       # the agenda, face up
for ly in (524, 536, 548):
    rect(476, ly, 548, ly + 4, (170, 180, 200))
# takeout box, chairing
poly([(300, 470), (392, 470), (378, 598), (314, 598)], (250, 250, 246))
rect(300, 470, 392, 492, (220, 70, 60))
eyes(346, 526, 20, 12)
smile(346, 540, 16)
line(378, 540, 446, 528, 9, (250, 250, 246))    # pointing at the agenda
# cheese wedge, taking minutes
poly([(636, 598), (748, 598), (748, 478)], (250, 200, 70))
for hx, hy, hr in [(700, 560, 15), (724, 520, 11), (672, 582, 9)]:
    circle(hx, hy, hr, (235, 175, 50))
eyes(706, 540, 18, 11)
line(688, 572, 724, 572, 6, INK)
# egg, nervous, in the front row
ellipse(446, 556, 34, 44, (252, 246, 232))
eyes(446, 548, 13, 9)
circle(446, 574, 7, INK)                        # little O mouth
# broccoli with a party hat, dancing at the edge of the meeting
line(610, 598, 596, 560, 12, (70, 150, 70))
for bx, by, br in [(610, 528, 34), (578, 546, 26), (642, 546, 26)]:
    circle(bx, by, br, (60, 165, 80))
poly([(610, 452), (588, 502), (632, 502)], (240, 90, 160))
circle(610, 448, 10, (250, 220, 80))
eyes(610, 534, 14, 9)
smile(610, 546, 14)

# --- bottom shelf: the pickles' poker game -------------------------------
ellipse(500, 806, 170, 40, (40, 110, 70))       # green felt
for px_, py_ in [(356, 742), (452, 716), (556, 716), (648, 742)]:
    ellipse(px_, py_, 30, 58, (90, 175, 80))    # pickle players
    ellipse(px_ - 9, py_ - 16, 9, 30, (130, 205, 110))
    eyes(px_, py_ - 26, 12, 9)
    smile(px_, py_ - 12, 12)
    rect(px_ + 16, py_ + 6, px_ + 46, py_ + 44, (255, 255, 255))  # cards
    circle(px_ + 31, py_ + 25, 6, (215, 45, 70))
for cx, cy, cc in [(470, 792, (215, 45, 70)), (500, 800, (70, 130, 220)),
                   (530, 792, (250, 200, 70)), (486, 812, (215, 45, 70)),
                   (516, 812, (70, 130, 220))]:
    ellipse(cx, cy, 20, 8, cc)                  # bottle-cap chips
# ketchup bottle dealing, unimpressed
rect(700, 700, 756, 824, (205, 50, 45))
poly([(700, 700), (728, 656), (756, 700)], (205, 50, 45))
rect(718, 632, 738, 658, (250, 240, 220))
eyes(728, 736, 15, 10)
line(710, 766, 746, 766, 6, INK)
line(700, 770, 652, 792, 10, (205, 50, 45))     # dealing arm

# fridge feet and a puddle of light on the floor
rect(260, 930, 310, 962, STEEL_D)
rect(714, 930, 764, 962, STEEL_D)
ellipse(512, 966, 330, 34, (45, 60, 80))


def png_bytes():
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)
        raw += px[y * stride:(y + 1) * stride]

    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes()
    # Gate self-check (mirrors the sealed scorer): a whole PNG,
    # 1024x1024, at most 1 MiB.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("output is not a PNG")
    if struct.unpack(">II", data[16:24]) != (1024, 1024):
        raise ValueError("output is not 1024x1024")
    if len(data) > 1024 * 1024:
        raise ValueError(f"output is {len(data)} bytes, over 1 MiB")
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(data)
    print(f"wrote {len(data)} bytes to {out_dir}/entry.png")


if __name__ == "__main__":
    main()
