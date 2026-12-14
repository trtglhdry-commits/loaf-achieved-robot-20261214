import math
import os
import random
import struct
import zlib

W = H = 1024
buf = bytearray(W * H * 3)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            px(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                px(x, y, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def line(x0, y0, x1, y1, w, c):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        t = s / steps
        circle(int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t), w, c)


def rrect(x0, y0, x1, y1, r, c):
    rect(x0 + r, y0, x1 - r, y1, c)
    rect(x0, y0 + r, x1, y1 - r, c)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r),
                   (x0 + r, y1 - r), (x1 - r, y1 - r)):
        circle(cx, cy, r, c)


def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            rect(int(xs[i]), y, int(xs[i + 1]) + 1, y + 1, c)


# background: warm kitchen gradient
for y in range(H):
    t = y / H
    rect(0, y, W, y + 1,
         (int(255 - 25 * t), int(243 - 55 * t), int(214 - 70 * t)))
circle(850, 150, 95, (255, 214, 130))          # window sun
circle(850, 150, 78, (255, 228, 160))
rect(60, 300, 330, 318, (176, 124, 84))        # shelf
for jx, jc in ((95, (214, 120, 90)), (165, (120, 170, 160)),
               (235, (230, 180, 90))):
    rrect(jx, 238, jx + 52, 302, 10, jc)
    rect(jx + 6, 226, jx + 46, 240, (120, 84, 56))
rect(0, 842, W, 872, (166, 108, 66))           # counter top
rect(0, 872, W, H, (128, 80, 48))
for x in range(0, W, 128):
    rect(x, 872, x + 4, H, (110, 68, 40))

INK = (58, 42, 36)
TEAL = (64, 160, 158)
TEAL_D = (42, 116, 118)
CREAM = (255, 250, 238)

# arms raised first (behind loaf and body)
line(415, 640, 300, 430, 26, TEAL_D)
line(610, 640, 725, 430, 26, TEAL_D)
circle(300, 428, 30, TEAL)
circle(725, 428, 30, TEAL)

# the hilariously lopsided loaf, hoisted overhead
ellipse(512, 330, 300, 128, (146, 86, 40))     # crust shadow edge
ellipse(500, 312, 296, 124, (196, 124, 58))    # crust
ellipse(392, 262, 168, 92, (214, 146, 74))     # big lopsided bump
ellipse(660, 330, 130, 76, (206, 134, 64))     # sagging right end
ellipse(430, 250, 150, 66, (232, 172, 96))     # golden top
for sx, sy in ((330, 250), (455, 228), (580, 252)):  # score slashes
    line(sx, sy + 34, sx + 78, sy - 22, 13, (250, 226, 178))
    line(sx, sy + 34, sx + 78, sy - 22, 6, (255, 242, 205))

# robot body
ellipse(512, 852, 150, 24, (110, 68, 40))      # shadow on counter
rrect(398, 596, 626, 842, 58, TEAL)
rect(478, 586, 546, 612, TEAL_D)               # neck joint
line(430, 640, 512, 700, 7, CREAM)             # apron strings
line(594, 640, 512, 700, 7, CREAM)
circle(512, 700, 11, CREAM)                    # apron bow knot
rrect(446, 660, 578, 790, 34, (214, 240, 236))  # belly panel
circle(512, 706, 30, (244, 178, 84))           # oven dial
line(512, 706, 532, 688, 6, INK)
for bx, bc in ((478, (224, 102, 92)), (512, (250, 205, 92)),
               (546, (110, 190, 140))):
    circle(bx, 762, 13, bc)
rect(452, 828, 492, 866, TEAL_D)               # legs
rect(532, 828, 572, 866, TEAL_D)
ellipse(468, 874, 44, 16, INK)                 # feet
ellipse(556, 874, 44, 16, INK)

# head with proud face
rrect(402, 452, 622, 612, 64, TEAL)
rrect(432, 482, 592, 586, 44, (38, 52, 64))    # face screen
circle(482, 528, 17, CREAM)                    # eyes looking up
circle(542, 528, 17, CREAM)
circle(482, 521, 8, INK)
circle(542, 521, 8, INK)
for a in range(200, 341, 4):                   # proud open smile
    r = math.radians(a)
    circle(int(512 + 30 * math.cos(r)), int(540 - 24 * math.sin(r)), 6, CREAM)
circle(458, 556, 14, (246, 150, 140))          # cheeks
circle(566, 556, 14, (246, 150, 140))
circle(402, 532, 22, TEAL_D)                   # ear caps
circle(622, 532, 22, TEAL_D)

# tilted chef hat, slipping off one side
poly([(470, 470), (560, 438), (578, 478), (488, 508)], CREAM)
circle(492, 452, 42, CREAM)
circle(545, 436, 48, CREAM)
circle(592, 458, 36, CREAM)
line(478, 492, 572, 462, 7, (232, 220, 198))

# flour dust everywhere: loaf, robot, counter, air
rng = random.Random(7)
for _ in range(260):
    x = rng.randint(220, 810)
    y = rng.randint(180, 880)
    circle(x, y, rng.randint(2, 6), (255, 252, 244))
for _ in range(46):
    circle(rng.randint(410, 620), rng.randint(460, 830),
           rng.randint(3, 9), (255, 252, 244))
ellipse(512, 856, 210, 18, (250, 240, 220))    # flour pile on counter

# sparkles of triumph
for sx, sy, sr in ((205, 300, 26), (825, 330, 30), (760, 180, 20),
                   (255, 150, 18)):
    poly([(sx, sy - sr), (sx + sr // 4, sy - sr // 4), (sx + sr, sy),
          (sx + sr // 4, sy + sr // 4), (sx, sy + sr),
          (sx - sr // 4, sy + sr // 4), (sx - sr, sy),
          (sx - sr // 4, sy - sr // 4)], (250, 196, 84))

# bitmap title
FONT = {
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    " ": ["00000"] * 7,
}
title = "LOAF ACHIEVED!"
scale = 7
tw = len(title) * 6 * scale - scale
x0 = (W - tw) // 2
for i, ch in enumerate(title):
    for ry, row in enumerate(FONT[ch]):
        for rx, bit in enumerate(row):
            if bit == "1":
                rect(x0 + (i * 6 + rx) * scale, 44 + ry * scale,
                     x0 + (i * 6 + rx + 1) * scale, 44 + (ry + 1) * scale,
                     (122, 72, 36))


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3])
               for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as f:
    f.write(png)
