#!/usr/bin/env python3
"""Cat Crime Scene: wordless comedy illustration, 1024x1024 PNG."""
import math
import os
from PIL import Image, ImageDraw

S = 2  # supersample factor; canvas is 2048, downscaled to 1024
W = 1024 * S
OUT = "/output/entry.png"

INK = (74, 44, 32, 255)
WALL = (253, 231, 199, 255)
WALL2 = (248, 214, 176, 255)
FLOOR = (222, 172, 120, 255)
FLOOR_LINE = (196, 143, 94, 255)
RUG = (38, 139, 137, 255)
RUG_D = (27, 110, 110, 255)
RUG_L = (86, 178, 169, 255)
ORANGE = (244, 141, 52, 255)
ORANGE_D = (214, 103, 32, 255)
ORANGE_L = (252, 183, 106, 255)
CREAM = (255, 240, 214, 255)
PINK = (244, 150, 150, 255)
TERRA = (196, 96, 58, 255)
TERRA_D = (160, 70, 40, 255)
TERRA_L = (222, 128, 84, 255)
SOIL = (101, 67, 42, 255)
SOIL_D = (74, 47, 29, 255)
SOIL_L = (133, 94, 60, 255)
LEAF = (62, 158, 74, 255)
LEAF_D = (38, 118, 55, 255)
LEAF_L = (110, 196, 105, 255)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def ellipse(d, b, fill, outline=None, width=0):
    d.ellipse(box(*b), fill=fill, outline=outline, width=int(sc(width)) if width else 1)


def poly(d, seq, fill, outline=None, width=0, joint="curve"):
    d.polygon(pts(seq), fill=fill)
    if outline and width:
        d.line(pts(seq + [seq[0]]), fill=outline, width=int(sc(width)), joint=joint)


def line(d, seq, fill, width, joint="curve"):
    d.line(pts(seq), fill=fill, width=int(sc(width)), joint=joint)


def arc(d, b, start, end, fill, width):
    d.arc(box(*b), start, end, fill=fill, width=int(sc(width)))


def leaf(d, cx, cy, length, width, angle_deg, fill=LEAF):
    """A pointed leaf shape centered at cx,cy pointing along angle."""
    a = math.radians(angle_deg)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    tip = (cx + ux * length / 2, cy + uy * length / 2)
    base = (cx - ux * length / 2, cy - uy * length / 2)
    left = []
    right = []
    for i in range(13):
        t = i / 12
        w = math.sin(math.pi * t) * width / 2
        mx = base[0] + (tip[0] - base[0]) * t
        my = base[1] + (tip[1] - base[1]) * t
        left.append((mx + px * w, my + py * w))
        right.append((mx - px * w, my - py * w))
    shape = left + right[::-1]
    poly(d, shape, fill, INK, 4)
    line(d, [base, tip], LEAF_D, 3)


def paw_print(d, cx, cy, angle_deg, scale=1.0, fill=SOIL_D):
    a = math.radians(angle_deg)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux

    def blob(ox, oy, r):
        x = cx + (ux * ox + px * oy) * scale
        y = cy + (uy * ox + py * oy) * scale
        ellipse(d, (x - r * scale, y - r * 0.8 * scale,
                    x + r * scale, y + r * 0.8 * scale), fill)

    blob(0, 0, 15)
    blob(13, -13, 7)
    blob(19, -4, 7.5)
    blob(19, 6, 7.5)
    blob(12, 14, 7)


def draw_scene(d):
    # wall with soft gradient bands
    d.rectangle(box(0, 0, 1024, 1024), fill=WALL)
    for i in range(28):
        y = i * 24
        t = i / 27
        c = tuple(int(WALL[j] + (WALL2[j] - WALL[j]) * t) for j in range(3)) + (255,)
        d.rectangle(box(0, y, 1024, y + 25), fill=c)
    # floor
    d.rectangle(box(0, 668, 1024, 1024), fill=FLOOR)
    line(d, [(0, 668), (1024, 668)], INK, 6)
    for y in (730, 800, 878, 962):
        line(d, [(0, y), (1024, y)], FLOOR_LINE, 4)
    for x, y0, y1 in ((150, 668, 730), (520, 668, 730), (880, 668, 730),
                      (330, 730, 800), (720, 730, 800), (90, 800, 878),
                      (470, 800, 878), (850, 800, 878), (250, 878, 962),
                      (640, 878, 962), (420, 962, 1024), (810, 962, 1024)):
        line(d, [(x, y0), (x - 18, y1)], FLOOR_LINE, 4)
    # skirting board
    d.rectangle(box(0, 640, 1024, 668), fill=(255, 246, 226, 255))
    line(d, [(0, 640), (1024, 640)], INK, 4)

    # window, upper left, with plant-free sill
    d.rounded_rectangle(box(66, 64, 330, 400), radius=sc(18),
                        fill=(191, 228, 238, 255), outline=INK, width=int(sc(8)))
    d.rectangle(box(188, 64, 208, 400), fill=(255, 248, 230, 255), outline=INK, width=int(sc(4)))
    d.rectangle(box(66, 220, 330, 240), fill=(255, 248, 230, 255), outline=INK, width=int(sc(4)))
    ellipse(d, (96, 92, 168, 164), (255, 222, 110, 255))
    # simple distant hills in window
    poly(d, [(74, 392), (150, 300), (240, 392)], (150, 205, 160, 255))
    poly(d, [(190, 392), (272, 316), (322, 392)], (120, 188, 140, 255))
    d.rounded_rectangle(box(46, 398, 352, 428), radius=sc(10),
                        fill=(255, 248, 230, 255), outline=INK, width=int(sc(6)))

    # picture frame on wall, abstract shapes only
    d.rounded_rectangle(box(428, 78, 612, 240), radius=sc(12),
                        fill=(255, 248, 230, 255), outline=INK, width=int(sc(7)))
    ellipse(d, (466, 104, 524, 162), (250, 190, 90, 255))
    ellipse(d, (462, 168, 556, 216), (110, 180, 165, 255))
    poly(d, [(548, 192), (592, 166), (592, 218)], (110, 180, 165, 255))
    ellipse(d, (482, 182, 496, 196), (255, 248, 230, 255))

    # sunlight shaft from window
    shaft = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shaft)
    sd.polygon(pts([(330, 110), (700, 668), (430, 668), (150, 400)]),
               fill=(255, 236, 170, 70))
    sd.polygon(pts([(330, 260), (880, 760), (700, 760), (330, 400)]),
               fill=(255, 236, 170, 45))
    return shaft


def draw_rug_and_shadows(d):
    ellipse(d, (92, 742, 946, 952), RUG, INK, 7)
    ellipse(d, (140, 772, 898, 928), RUG_L)
    ellipse(d, (196, 800, 842, 908), RUG)
    # contact shadows
    shadow = (90, 60, 40, 90)
    ellipse(d, (96, 842, 470, 930), shadow)
    ellipse(d, (520, 846, 918, 946), shadow)


def draw_mess(d):
    # spilled soil mound spreading right from the pot mouth
    soil_blob = [(292, 884), (338, 812), (428, 786), (524, 806), (592, 850),
                 (588, 912), (500, 946), (392, 946), (310, 926)]
    poly(d, soil_blob, SOIL, INK, 5)
    for cx, cy, r, c in ((392, 858, 34, SOIL_L), (468, 874, 28, SOIL_D),
                         (430, 830, 22, SOIL_D), (518, 862, 18, SOIL_L),
                         (350, 888, 20, SOIL_D), (492, 902, 16, SOIL_L)):
        ellipse(d, (cx - r, cy - r * 0.55, cx + r, cy + r * 0.55), c)
    # scattered crumbs
    crumbs = [(596, 884, 10), (628, 858, 8), (578, 922, 9), (660, 904, 7),
              (300, 946, 9), (240, 922, 8), (540, 940, 8), (700, 872, 6),
              (262, 866, 7), (612, 934, 7), (452, 958, 7), (368, 954, 8)]
    for cx, cy, r in crumbs:
        ellipse(d, (cx - r, cy - r * 0.7, cx + r, cy + r * 0.7), SOIL_D)
    # soil smear trail toward the cat
    for cx, cy, r in ((580, 896, 26), (640, 902, 20), (696, 906, 15)):
        ellipse(d, (cx - r, cy - r * 0.4, cx + r, cy + r * 0.4), (101, 67, 42, 160))

    # plant stems sprawling out of the pot mouth across the soil
    line(d, [(352, 838), (440, 796), (540, 800), (620, 836)], LEAF_D, 9)
    line(d, [(356, 856), (452, 846), (548, 872), (632, 898)], LEAF_D, 8)
    line(d, [(348, 820), (420, 758), (512, 736)], LEAF_D, 8)
    line(d, [(360, 874), (446, 910), (530, 922)], LEAF_D, 7)
    leaf(d, 622, 830, 104, 52, 18, LEAF)
    leaf(d, 636, 900, 96, 48, 32, LEAF_L)
    leaf(d, 516, 728, 108, 54, -28, LEAF)
    leaf(d, 452, 778, 92, 46, -52, LEAF_L)
    leaf(d, 540, 806, 88, 44, -6, LEAF_D)
    leaf(d, 534, 924, 86, 42, 14, LEAF)
    leaf(d, 446, 912, 78, 40, 48, LEAF_L)
    leaf(d, 470, 836, 80, 42, -70, LEAF)

    # tipped terracotta pot, lying on its side, wide mouth facing right
    body = [(196, 756), (338, 726), (356, 918), (210, 898), (182, 826)]
    poly(d, body, TERRA, INK, 8)
    poly(d, [(188, 846), (352, 850), (356, 918), (210, 898), (190, 880)], TERRA_D)
    poly(d, [(196, 756), (338, 726), (344, 766), (202, 792)], TERRA_L)
    # narrow base at left end
    ellipse(d, (158, 748, 238, 906), TERRA_D, INK, 8)
    ellipse(d, (180, 778, 224, 876), TERRA)
    # thick rim band at the mouth
    ellipse(d, (306, 714, 412, 930), TERRA_L, INK, 8)
    ellipse(d, (334, 748, 396, 896), SOIL_D, INK, 6)
    ellipse(d, (348, 772, 386, 872), SOIL)
    # crack on the body
    line(d, [(252, 796), (276, 826), (258, 852), (284, 882)], INK, 5)
    line(d, [(276, 826), (306, 816)], INK, 4)
    # chipped shards beside the pot
    poly(d, [(196, 934), (258, 922), (272, 952), (214, 962)], TERRA, INK, 5)
    poly(d, [(120, 900), (168, 892), (176, 920), (128, 928)], TERRA_L, INK, 5)

    # fallen leaves on the floor, a couple still airborne
    leaf(d, 286, 690, 74, 38, -34, LEAF_L)
    leaf(d, 398, 660, 66, 34, 22, LEAF)
    leaf(d, 512, 700, 60, 30, -14, LEAF_L)
    leaf(d, 168, 964, 80, 40, 8, LEAF_D)
    leaf(d, 742, 958, 72, 36, -20, LEAF)

    # guilty paw prints: from the soil, marching to the cat
    paw_print(d, 392, 970, -6, 1.25, SOIL)
    paw_print(d, 486, 986, 5, 1.25, SOIL)
    paw_print(d, 578, 968, -5, 1.2, SOIL)
    paw_print(d, 312, 948, 8, 1.1, SOIL)


def draw_cat(d):
    cx = 726  # cat center x
    # tail curling around the front, tip pointing away casually
    arc(d, (520, 742, 952, 972), 18, 168, ORANGE, 54)
    arc(d, (520, 742, 952, 972), 18, 168, INK, 4)
    # tail tip
    ellipse(d, (888, 828, 958, 892), ORANGE, INK, 6)
    ellipse(d, (916, 840, 952, 880), CREAM)

    # haunches
    ellipse(d, (560, 668, 902, 926), ORANGE, INK, 8)
    # torso: proud upright chest
    torso = [(614, 884), (598, 660), (612, 520), (664, 452), (726, 436),
             (792, 452), (844, 520), (858, 660), (844, 884)]
    poly(d, torso, ORANGE, INK, 8)
    # side shading
    poly(d, [(796, 470), (858, 660), (844, 884), (792, 884), (800, 640)], ORANGE_D)
    # cream chest bib, puffed out
    ellipse(d, (648, 500, 806, 812), CREAM)
    ellipse(d, (648, 500, 806, 812), None, INK, 0)
    # back stripes peeking at the sides
    for y in (560, 626, 692):
        line(d, [(612, y), (652, y + 16)], ORANGE_D, 14)
        line(d, [(846, y), (806, y + 16)], ORANGE_D, 14)
    # haunch stripes
    for x, y in ((592, 760), (606, 812), (862, 756), (852, 810)):
        line(d, [(x, y), (x + 34, y + 12)], ORANGE_D, 13)

    # hind paws at the base
    ellipse(d, (566, 862, 676, 922), ORANGE_L, INK, 7)
    ellipse(d, (788, 862, 898, 922), ORANGE_L, INK, 7)
    for x in (606, 638, 828, 860):
        line(d, [(x, 874), (x, 906)], INK, 5)

    # planted front leg (left, viewer's left)
    d.rounded_rectangle(box(644, 692, 704, 892), radius=sc(28), fill=ORANGE, outline=INK, width=int(sc(7)))
    ellipse(d, (634, 858, 716, 916), CREAM, INK, 7)
    for x in (662, 688):
        line(d, [(x, 872), (x, 900)], INK, 5)
    line(d, [(650, 756), (698, 756)], ORANGE_D, 12)
    line(d, [(650, 806), (698, 806)], ORANGE_D, 12)

    # raised front paw, held up by the chest (the alibi)
    poly(d, [(744, 740), (806, 726), (838, 618), (786, 596), (736, 676)],
         ORANGE, INK, 7)
    ellipse(d, (756, 516, 866, 632), CREAM, INK, 7)
    for x in (792, 820, 846):
        line(d, [(x, 532), (x - 4, 566)], INK, 5)
    ellipse(d, (796, 578, 836, 612), PINK)
    ellipse(d, (772, 560, 792, 582), PINK)
    ellipse(d, (838, 556, 856, 578), PINK)
    line(d, [(762, 682), (812, 666)], ORANGE_D, 12)

    # head, chin lifted high
    hx, hy = cx + 6, 356
    # ears
    poly(d, [(hx - 128, hy - 66), (hx - 148, hy - 196), (hx - 30, hy - 128)],
         ORANGE, INK, 8)
    poly(d, [(hx + 128, hy - 66), (hx + 152, hy - 196), (hx + 34, hy - 128)],
         ORANGE, INK, 8)
    poly(d, [(hx - 116, hy - 88), (hx - 128, hy - 168), (hx - 56, hy - 118)], PINK)
    poly(d, [(hx + 118, hy - 88), (hx + 132, hy - 168), (hx + 58, hy - 118)], PINK)
    ellipse(d, (hx - 148, hy - 142, hx + 148, hy + 132), ORANGE, INK, 8)
    # cheek shading
    arc(d, (hx - 148, hy - 142, hx + 148, hy + 132), -58, 58, ORANGE_D, 26)
    # forehead tabby stripes
    for dx in (-52, 0, 52):
        line(d, [(hx + dx, hy - 138), (hx + dx, hy - 92)], ORANGE_D, 14)
    # cream muzzle
    ellipse(d, (hx - 84, hy + 18, hx + 84, hy + 122), CREAM)
    # nose
    poly(d, [(hx - 20, hy + 34), (hx + 20, hy + 34), (hx, hy + 58)], PINK, INK, 4)
    # smug little smile, slightly lopsided
    arc(d, (hx - 46, hy + 44, hx + 2, hy + 92), 18, 128, INK, 6)
    arc(d, (hx - 2, hy + 44, hx + 54, hy + 96), 30, 150, INK, 6)
    # half-closed innocent eyes, pupils slid up-right, away from the mess
    for ex in (hx - 72, hx + 72):
        ellipse(d, (ex - 34, hy - 52, ex + 34, hy + 6), (255, 255, 255, 255), INK, 6)
        ellipse(d, (ex + 8, hy - 48, ex + 33, hy - 12), (52, 34, 26, 255))
        ellipse(d, (ex + 20, hy - 44, ex + 29, hy - 33), (255, 255, 255, 255))
        # heavy lid pressing down
        poly(d, [(ex - 36, hy - 56), (ex + 36, hy - 56), (ex + 34, hy - 34),
                 (ex, hy - 26), (ex - 34, hy - 34)], ORANGE)
        arc(d, (ex - 36, hy - 58, ex + 36, hy + 2), 196, 344, INK, 7)
    # raised innocent brows
    arc(d, (hx - 108, hy - 104, hx - 38, hy - 58), 205, 330, INK, 6)
    arc(d, (hx + 38, hy - 104, hx + 108, hy - 58), 210, 335, INK, 6)
    # whiskers
    for dy, tilt in ((-6, -14), (14, 2), (34, 18)):
        line(d, [(hx - 70, hy + 52 + dy), (hx - 196, hy + 52 + dy + tilt)], INK, 4)
        line(d, [(hx + 70, hy + 52 + dy), (hx + 196, hy + 52 + dy + tilt)], INK, 4)
    # cheek stripes
    line(d, [(hx - 142, hy + 6), (hx - 102, hy + 16)], ORANGE_D, 12)
    line(d, [(hx + 142, hy + 6), (hx + 102, hy + 16)], ORANGE_D, 12)

    ellipse(d, (652, 888, 688, 908), (101, 67, 42, 150))
    # THE punchline: a leaf stuck on the head, unnoticed
    leaf(d, hx - 96, hy - 168, 118, 58, -38, LEAF)
    leaf(d, hx - 40, hy - 196, 84, 42, -8, LEAF_L)


def main():
    img = Image.new("RGBA", (W, W), WALL)
    d = ImageDraw.Draw(img)
    shaft = draw_scene(d)
    img.alpha_composite(shaft)
    d = ImageDraw.Draw(img)
    draw_rug_and_shadows(d)
    draw_mess(d)
    draw_cat(d)
    img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)


if __name__ == "__main__":
    main()
