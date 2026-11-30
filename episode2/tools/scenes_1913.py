"""Episode 2 scenes: Saturday 11 January 1913, the last horse omnibus.

One function per room (see scenes.py for the format). A mild, wet winter
day: no snow, bare trees, puddles (docs/episode2-1913/RESEARCH.md, 3).
Streets: gas lanterns and arc lamps side by side, a wooden-bodied motor
bus, women in big hats, men in bowlers and caps (RESEARCH 7.4).
All drawings are original and simplified; nothing is traced from a photo.
Places whose exact look is not sourced (the riverside, the courtyard, the
depot, the bistro) are generic and carry no name.
"""
import random

from scenes import Painter, scene, TEXT_PAL, LAMP_PAL

# ---------------------------------------------------------------- colours
# 5-bit CGB RGB. A grey January noon.
SKY0, SKY1, SKY2, SKY3 = (21, 22, 24), (23, 24, 25), (26, 26, 27), (28, 28, 28)   # white overcast (Rol photos, 11-1-13)
INK = (3, 3, 5)
STONE0, STONE1, STONE2, STONE3 = (8, 8, 9), (13, 13, 14), (19, 19, 18), (24, 24, 22)   # grey limestone
SLATE0, SLATE1, SLATE2 = (6, 7, 10), (10, 12, 16), (15, 17, 21)
WET0, WET1, WET2, WET3 = (5, 5, 7), (10, 10, 12), (14, 14, 16), (20, 21, 23)
TREE0, TREE1 = (5, 4, 4), (9, 8, 7)
GREEN0, GREEN1, GREEN2 = (2, 6, 4), (4, 10, 6), (8, 15, 9)
WOOD0, WOOD1, WOOD2 = (8, 5, 3), (14, 9, 5), (21, 15, 9)
CREAM = (28, 26, 21)
RED0, RED1, RED2 = (11, 2, 3), (20, 4, 5), (28, 9, 9)
MIMOSA0, MIMOSA1 = (24, 19, 2), (31, 28, 6)
VIOLET0, VIOLET1 = (10, 5, 16), (17, 10, 24)
HORSE0, HORSE1, HORSE2 = (12, 12, 13), (20, 20, 20), (27, 27, 26)   # dapple-grey Percherons (photos)
BODY0, BODY1, BODY2 = (4, 4, 5), (7, 7, 8), (17, 15, 13)             # omnibus body: dark varnish (photos)
GLASS0, GLASS1 = (8, 10, 13), (16, 19, 23)
WATER0, WATER1, WATER2 = (8, 7, 5), (13, 11, 8), (18, 16, 12)        # the Seine, high and brown
WARM0, WARM1, WARM2, WARM3 = (6, 3, 2), (13, 8, 4), (22, 15, 7), (30, 24, 12)   # indoor lamp light
ZINC0, ZINC1, ZINC2 = (10, 11, 12), (17, 18, 19), (25, 26, 26)
DUSK0, DUSK1, DUSK2, DUSK3 = (10, 7, 12), (17, 10, 12), (25, 15, 11), (30, 22, 13)

# Day lamps: the lantern unlit (palette 3 keeps the flicker slots).
DAY_LAMP = LAMP_PAL


def sky(p, y1, seed=1):
    """A flat white January overcast, a little brighter low down (in all the
    11-1-13 press photos the sky is a uniform pale haze, no clouds)."""
    p.dither(0, 0, 159, y1, SKY1, SKY3)


def mist(p, x0, y0, x1, y1):
    """Distance fading into the haze: lighten what is already drawn."""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x + y) % 2 == 0:
                p.dot(x, y, SKY2)


def rain(p, x0, y0, x1, y1, c, seed=5, n=40):
    r = random.Random(seed)
    for _ in range(n):
        x, y = r.randrange(x0, x1), r.randrange(y0, y1)
        p.line([(x, y), (x - 1, y + 3)], c)


def setts(p, x0, y0, x1, y1):
    """Wet paving setts with a few bright puddles."""
    p.rect(x0, y0, x1, y1, WET1)
    p.pattern(x0, y0, x1, y1, ["00010000", "11121111", "00000000", "00000000",
                               "00000001", "11111211", "00000000", "00000000"],
              {"0": WET1, "1": WET0, "2": WET2})


def puddle(p, x, y, w):
    p.ellipse(x, y, x + w, y + 4, WET2)
    p.ellipse(x + 2, y + 1, x + w - 3, y + 3, WET3)


def facade(p, x0, x1, top, bottom, seed, wall=STONE2, shop=None, floors=4, balcony=2):
    """A Haussmann-style front: mansard roof, tall windows on an 8 px grid
    (so the tiles repeat), an iron balcony, a shop at street level."""
    r = random.Random(seed)
    top = (top // 8) * 8
    p.rect(x0, top, x1, bottom, wall)
    p.poly([(x0 - 1, top), (x0 + 3, top - 9), (x1 - 3, top - 9), (x1 + 1, top)], SLATE1)
    p.rect(x0 - 1, top - 1, x1 + 1, top, STONE3)
    gx0 = ((x0 + 7) // 8) * 8
    for dx in range(gx0, x1 - 6, 16):                   # dormers
        p.rect(dx + 1, top - 8, dx + 5, top - 2, STONE3)
        p.rect(dx + 2, top - 7, dx + 4, top - 3, SLATE0)
    for cx in range(gx0 + 8, x1 - 4, 32):               # chimney stacks
        p.rect(cx, top - 15, cx + 5, top - 9, STONE1)
        p.rect(cx, top - 16, cx + 5, top - 16, INK)
    shop_y = bottom - 18
    y = top + 3
    f = 0
    while y + 14 <= shop_y and f < floors:
        for x in range(gx0, x1 - 6, 8):
            p.rect(x + 1, y, x + 6, y + 11, STONE1)
            p.rect(x + 2, y + 1, x + 5, y + 10, GLASS0)
            p.rect(x + 2, y + 1, x + 3, y + 3, GLASS1)
            p.rect(x + 2, y + 5, x + 5, y + 5, STONE1)
        if f == balcony - 1:                            # iron balcony all along
            p.rect(x0 + 1, y + 9, x1 - 1, y + 9, INK)
            for x in range(x0 + 2, x1 - 1, 2):
                p.dot(x, y + 10, INK)
            p.rect(x0 + 1, y + 11, x1 - 1, y + 11, INK)
        p.rect(x0, y + 13, x1, y + 13, STONE1)          # string course
        y += 16
        f += 1
    p.rect(x0, shop_y, x1, bottom, shop or STONE1)
    if shop:
        p.rect(x0, shop_y, x1, shop_y + 3, INK)
        for x in range(gx0, x1 - 8, 16):
            p.rect(x + 2, shop_y + 6, x + 13, bottom - 1, GLASS0)
            p.rect(x + 3, shop_y + 7, x + 12, shop_y + 9, GLASS1)


def old_houses(p, x0, x1, top, bottom, seed):
    """A row of older, pre-Haussmann houses: plastered fronts of different
    tints, tall narrow windows with folded shutters, no balconies, chimney
    pots, shop fronts at street level (rue Saint-Martin, 11-1-13 photos)."""
    shop_y = bottom - 26
    top = (top // 8) * 8
    for n, x in enumerate(range(x0, x1 + 1, 40)):           # houses 40 px wide
        wall = STONE3 if n % 2 else STONE2
        h = top + (8 if n % 2 else 0)
        p.rect(x, h, x + 39, shop_y, wall)
        p.rect(x, h - 2, x + 39, h - 1, SLATE1)              # roof edge
        p.rect(x + 28, h - 8, x + 33, h - 3, STONE1)         # chimney
        p.rect(x + 29, h - 9, x + 30, h - 8, WOOD1)          # chimney pots
        for wy in range(h + 4, shop_y - 12, 14):
            for wx in range(x + 8, x + 33, 8):
                p.rect(wx + 1, wy, wx + 2, wy + 9, STONE1)   # shutters, folded back
                p.rect(wx + 3, wy, wx + 5, wy + 9, GLASS0)
                p.rect(wx + 3, wy, wx + 3, wy + 9, INK)
                p.rect(wx + 6, wy, wx + 6, wy + 9, STONE1)
            p.rect(x, wy + 11, x + 39, wy + 11, STONE1)      # sill course
        p.rect(x, h, x, shop_y, STONE1)                      # party wall
    p.rect(x0, shop_y, x1, bottom, WOOD0)                       # shop fronts
    p.rect(x0, shop_y, x1, shop_y + 2, INK)
    for sx in range(x0 + 4, x1 - 8, 16):
        p.rect(sx, shop_y + 6, sx + 10, bottom - 2, GLASS0)
        p.rect(sx + 1, shop_y + 7, sx + 9, shop_y + 8, GLASS1)


def gaslamp(p, x, top, bottom):
    """A Paris lantern on a cast-iron post (unlit by day)."""
    p.rect(x, top + 8, x + 1, bottom, LAMP_PAL[1])
    p.rect(x - 2, bottom - 1, x + 3, bottom, LAMP_PAL[1])
    p.rect(x - 1, top + 8, x + 2, top + 9, LAMP_PAL[1])
    p.poly([(x - 3, top + 1), (x + 4, top + 1), (x + 3, top + 7), (x - 2, top + 7)], LAMP_PAL[0])
    p.rect(x - 1, top + 2, x + 2, top + 6, LAMP_PAL[1])
    p.poly([(x - 4, top + 1), (x + 0.5, top - 2), (x + 5, top + 1)], LAMP_PAL[1])


def bare_tree(p, cx, top, bottom, seed=2):
    """A plane tree in January: trunk and a net of bare branches."""
    r = random.Random(seed)
    p.rect(cx - 2, top + 18, cx + 1, bottom, TREE1)
    p.rect(cx - 2, top + 18, cx - 2, bottom, TREE0)

    def branch(x, y, ang, ln, depth):
        import math
        if depth == 0 or ln < 3:
            return
        x2 = x + math.cos(ang) * ln
        y2 = y - math.sin(ang) * ln
        p.line([(x, y), (x2, y2)], TREE1 if depth > 2 else TREE0)
        for d in (-0.5, 0.45):
            branch(x2, y2, ang + d + r.uniform(-0.2, 0.2), ln * 0.7, depth - 1)
    branch(cx, top + 20, 1.57, 9, 5)


def morris(p, x, y):
    """A dark green advertising column with a domed top and posters."""
    p.rect(x, y + 8, x + 11, y + 46, GREEN1)
    p.rect(x, y + 8, x + 1, y + 46, GREEN2)
    p.rect(x + 10, y + 8, x + 11, y + 46, GREEN0)
    p.ellipse(x - 1, y, x + 12, y + 10, GREEN0)
    p.ellipse(x + 3, y - 3, x + 8, y + 2, GREEN1)
    p.rect(x - 1, y + 9, x + 12, y + 10, GREEN0)
    for py, c in ((y + 13, CREAM), (y + 25, CREAM), (y + 35, CREAM)):
        p.rect(x + 2, py, x + 9, py + 8, c)
        p.rect(x + 3, py + 2, x + 8, py + 2, INK)
        p.rect(x + 3, py + 5, x + 6, py + 5, INK)
    p.rect(x - 1, y + 45, x + 12, y + 47, GREEN0)


def bitmap(p, x, y, rows, cmap, face=1):
    w = len(rows[0])
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch in cmap:
                p.dot(x + (dx if face > 0 else w - 1 - dx), y + dy, cmap[ch])


# 3x5 capitals for painted signs (shop fascias, the omnibus boards).
FONT3 = {
    "A": ["010", "101", "111", "101", "101"], "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"], "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"], "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"], "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"], "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"], "N": ["101", "111", "111", "111", "101"],
    "O": ["010", "101", "101", "101", "010"], "P": ["110", "101", "110", "100", "100"],
    "Q": ["010", "101", "101", "111", "011"], "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"], "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "111"], "V": ["101", "101", "101", "101", "010"],
    "X": ["101", "101", "010", "101", "101"], "Y": ["101", "101", "010", "010", "010"],
    "Z": ["111", "001", "010", "100", "111"], "'": ["010", "010", "000", "000", "000"],
    "-": ["000", "000", "111", "000", "000"], " ": ["000"] * 5,
    ".": ["000", "000", "000", "000", "010"],
    "0": ["111", "101", "101", "101", "111"], "1": ["010", "110", "010", "010", "111"],
    "2": ["110", "001", "010", "100", "111"], "3": ["110", "001", "010", "001", "110"],
    "4": ["101", "101", "111", "001", "001"], "5": ["111", "100", "110", "001", "110"],
    "6": ["011", "100", "111", "101", "111"], "7": ["111", "001", "010", "010", "010"],
    "8": ["111", "101", "111", "101", "111"], "9": ["111", "101", "111", "001", "110"],
}


def sign_text(p, x, y, text, c):
    """Painted capitals, 4 px a letter (shop signs of the 11-1-13 photos:
    POMPES FUNEBRES, COURONNES, RESTAURANT on rue Saint-Martin)."""
    for ch in text:
        for ry, row in enumerate(FONT3[ch]):
            for rx, v in enumerate(row):
                if v == "1":
                    p.dot(x + rx, y + ry, c)
        x += 4
    return x


def sign_board(p, x0, y0, text, bg=None, fg=INK):
    """A fascia board just big enough for its text (TEXT_PAL colours)."""
    w = len(text) * 4 + 3
    p.rect(x0, y0, x0 + w, y0 + 8, bg or TEXT_PAL[0])
    p.box(x0, y0, x0 + w, y0 + 8, fg)
    sign_text(p, x0 + 2, y0 + 2, text, fg)
    return x0 + w


def _blob(p, shapes, outline=True):
    """Draw ('e'llipse | 'p'olygon | 'r'ect, colour, coords) shapes; with
    outline, an ink silhouette 1 px larger first, so the figure reads."""
    if outline:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            for kind, _c, pts in shapes:
                if kind == "e":
                    x0, y0, x1, y1 = pts
                    p.ellipse(x0 + dx, y0 + dy, x1 + dx, y1 + dy, INK)
                elif kind == "r":
                    x0, y0, x1, y1 = pts
                    p.rect(x0 + dx, y0 + dy, x1 + dx, y1 + dy, INK)
                else:
                    p.poly([(a + dx, b + dy) for a, b in pts], INK)
    for kind, c, pts in shapes:
        if kind == "e":
            p.ellipse(*pts, c)
        elif kind == "r":
            p.rect(*pts, c)
        else:
            p.poly(pts, c)


HORSE_BM = [   # chibi dapple-grey draught horse, 42x36, facing right
    "..........................................",
    "..............................k..k........",
    ".............................klkklk.......",
    "............................kldddmlk......",
    "...........................klmdddmmlk.....",
    "..........................klmmmddmkmlk....",
    "..........................kmmmddkkkmmlk...",
    ".........................klmmmddkkkmmmlk..",
    ".........................kmmmddmmmkkkmmk..",
    "........................klmmddmmmmkmmmmlk.",
    "........................kmmdddmmmmkmmmmmk.",
    "........................kmmddmddmkkkkkkkk.",
    ".......................klmdkkkmmddmmmmdmk.",
    "........kkkkkkkkkkkkkk.kmdkmmmkmmmmmmmmk..",
    "...kkkkkllllllllllllllklddlmmmkmmmmmmmk...",
    "..kddlllmmmmmmmkkkkkmmlmddkmmmkmkmmmmk....",
    ".kdddmmmmmmmmmmkdddkmmmmdmkmmmkk.kkkk.....",
    "kddddmmmmmmmmmmkkkkkmmmmmklmmmk...........",
    "kddddmmmllmmmmmmmkllmmmmmkmmmmk...........",
    "kddddmmmlmmmmmmmmklmmmmmmkmmmk............",
    "kdddmmmmmmmmmmmmmkmmmmmmmmlmmk............",
    "kdddmllmmmmmmllmmkmmmmllmmkmmk............",
    "kddddlmmmmmmmlmmmkmmmmlmmmkmdk............",
    "kdddkmmmmmmmmmmmmkmmmmmmmmkmk.............",
    "kddddmmmmmdddddddddddddmmmmkk.............",
    "kdddkdmmmmkddddkkkkdddkdmmmmk.............",
    "kdddkdmmmmkddddk..kdddkdmmmmk.............",
    "dddkkdmmmmkddddk..kdddkdmmmmk.............",
    "dddkkdmmmmkddddk..kdddkdmmmmk.............",
    "dddk.kdmmmkddddk..kdddkdmmmk..............",
    "kkk..kdmmmkddddk..kdddkdmmmk..............",
    ".....kllllkmmmmk..kmmmmllllk..............",
    ".....kllllkmmmmk..kmmmmllllkk.............",
    "....kkkkkkkkkkkkkkkkkkkkkkkkkk............",
    ".....kkkkkkkkkkk..kkkkkkkkkkk.............",
    "..........................................",
]


def horse(p, x, y, face=1, c=(HORSE0, HORSE1, HORSE2), deco=None):
    """A dapple-grey draught horse (42x36, chibi), side view, facing right
    (face=1) or left (-1); (x, y) = top-left, hooves on y + 35. After the
    11-1-13 photos: deep body, thick arched neck, broad head with blinkers,
    a dark collar with brass hames, the back pad and breeching, dapples,
    white feathered fetlocks over big hooves."""
    c0, c1, c2 = c
    bitmap(p, x, y, HORSE_BM, {"k": INK, "d": c0, "m": c1, "l": c2}, face)

    def X(dx):
        return x + dx if face > 0 else x + 41 - dx
    # (mane, harness and bridle are in the bitmap: collar with brass hames,
    #  back pad, girth, traces, breeching, blinkers, rein)
    if deco:                                                      # flowers on the collar
        for k, col in enumerate(deco):
            fx, fy = X(27), y + 14 + k * 4
            p.ellipse(fx - 1, fy - 1, fx + 1, fy + 1, col)


def pair(p, x, y, face=1, deco=None, dark=False):
    """Two horses abreast on the pole, side view: the far one a little behind
    and darker. dark: a pair of dark horses (the leaders on rue Saint-Martin,
    Meurisse 33455)."""
    near = (BODY0, BODY1, BODY2) if dark else (HORSE0, HORSE1, HORSE2)
    far = (INK, BODY0, BODY1) if dark else (INK, HORSE0, HORSE1)
    horse(p, x + 4 * face, y - 2, face, c=far)
    horse(p, x, y, face, c=near, deco=deco)


def omnibus(p, x, y, deco=False, horses=2):
    """The CGO horse omnibus with its impériale, side view facing right,
    after the Rol and Meurisse photos of 11-1-13 (RESEARCH 8): a dark
    varnished box with a light lettering band under the deck, a huge rear
    wheel and a small front one, the open rear platform with its iron spiral
    stair, the destination plate at the stair head, men standing on the
    deck, the driver's high seat at the front, two grey horses on a pole.
    Dressed (deco): big laurel wreaths at the front corners with mimosa and
    roses, and the placard on the deck - a horse's head in a laurel crown
    and MERCI. (x, y) = top-left of the deck rail; wheels rest on y + 52."""
    import math
    # Body features repeat every 8 px (x should be a multiple of 8) so the
    # picture fits the 128-tile budget of a room.
    # --- passengers standing on the deck (bowlers, caps, one top hat):
    # round faces and shoulders, so they read at a glance
    for k, hx in enumerate(range(x + 4, x + 60, 8)):
        hy = y - 7 + (k % 2)
        p.rect(hx - 3, hy + 5, hx + 3, y + 6, INK)            # dark coat, shoulders
        p.rect(hx - 2, hy + 1, hx + 2, hy + 4, STONE3)        # face
        p.dot(hx + 1, hy + 2, INK)                            # eye
        if k == 3:                                            # top hat
            p.rect(hx - 2, hy - 4, hx + 2, hy, INK)
            p.rect(hx - 3, hy, hx + 3, hy, INK)
        elif k % 2:                                           # cap
            p.rect(hx - 2, hy - 1, hx + 3, hy, STONE1)
            p.rect(hx - 2, hy - 2, hx + 1, hy - 2, STONE1)
        else:                                                 # bowler
            p.rect(hx - 2, hy - 2, hx + 2, hy, INK)
            p.rect(hx - 3, hy, hx + 3, hy, INK)
    # --- deck rail (garden-seat backs), then the box
    p.rect(x, y + 2, x + 63, y + 3, INK)
    for rx in range(x, x + 64, 4):
        p.rect(rx, y + 3, rx, y + 9, INK)
    p.rect(x - 1, y + 9, x + 63, y + 10, INK)
    p.rect(x, y + 11, x + 63, y + 14, TEXT_PAL[0])            # the light lettering band
    p.rect(x + 4, y + 12, x + 27, y + 12, BODY1)              # (names suggested, not spelled:
    p.rect(x + 36, y + 12, x + 59, y + 12, BODY1)             #  the 1913 wording is not sourced)
    p.rect(x, y + 15, x + 63, y + 38, BODY1)
    p.rect(x, y + 15, x + 63, y + 15, INK)
    for wx in range(x + 1, x + 63, 8):                        # the saloon windows
        p.rect(wx, y + 17, wx + 5, y + 29, INK)
        p.rect(wx + 1, y + 18, wx + 4, y + 28, HORSE0)
        p.rect(wx + 1, y + 18, wx + 2, y + 23, HORSE1)
    p.rect(x, y + 31, x + 63, y + 38, BODY0)                  # lower panel
    p.rect(x + 2, y + 32, x + 61, y + 36, BODY2)
    p.rect(x + 3, y + 33, x + 60, y + 35, BODY0)
    p.rect(x - 1, y + 38, x + 63, y + 40, INK)                # chassis
    # --- rear platform and the iron spiral stair (left end)
    p.rect(x - 10, y + 40, x, y + 42, INK)                    # platform floor
    p.rect(x - 1, y + 15, x, y + 40, INK)                     # door post
    for k in range(7):                                        # steps winding up
        sx = x - 9 + int(4 * math.sin(k * 0.9))
        sy = y + 37 - k * 4
        p.rect(sx, sy, sx + 5, sy, INK)
    p.line([(x - 10, y + 40), (x - 6, y + 22), (x - 1, y + 9)], INK)     # stringer
    p.line([(x - 12, y + 36), (x - 12, y + 18), (x - 8, y + 6), (x - 2, y + 2)], INK)   # hand rail
    p.ellipse(x - 9, y - 3, x - 1, y + 1, TEXT_PAL[0])        # destination plate
    p.box(x - 9, y - 3, x - 1, y + 1, INK)
    # --- wheels: huge at the back, small at the front
    for cx, cy, rr in ((x + 14, y + 40, 12), (x + 54, y + 44, 8)):
        p.ellipse(cx - rr, cy - rr, cx + rr, cy + rr, INK)
        p.ellipse(cx - rr + 2, cy - rr + 2, cx + rr - 2, cy + rr - 2, BODY2)
        for a in range(10):
            p.line([(cx, cy), (cx + math.cos(a * 0.628) * (rr - 2), cy + math.sin(a * 0.628) * (rr - 2))], INK)
        p.ellipse(cx - 2, cy - 2, cx + 2, cy + 2, INK)
    # --- the driver's high seat at the front, the pole to the horses
    p.rect(x + 62, y + 4, x + 70, y + 7, BODY0)               # seat
    p.rect(x + 62, y + 8, x + 66, y + 30, BODY0)              # footboard post
    p.rect(x + 63, y + 30, x + 72, y + 31, INK)
    p.line([(x + 70, y + 2), (x + 74, y - 10)], INK)          # the whip in its socket
    p.line([(x + 62, y + 40), (x + 88, y + 38)], INK, 2)      # pole
    if deco:
        # laurel wreaths at the front corners, mimosa and roses in them:
        # neat rings of leaves with flowers set round them
        for wx, wy, rw in ((x + 52, y - 4, 7), (x + 38, y - 2, 6)):
            p.ellipse(wx - rw - 1, wy - rw - 1, wx + rw + 1, wy + rw + 1, INK)
            p.ellipse(wx - rw, wy - rw, wx + rw, wy + rw, GREEN1)
            p.ellipse(wx - rw + 3, wy - rw + 3, wx + rw - 3, wy + rw - 3, INK)
            p.ellipse(wx - rw + 4, wy - rw + 4, wx + rw - 4, wy + rw - 4, BODY1)
            for a in range(0, 360, 45):
                fx = wx + int(round(math.cos(math.radians(a)) * (rw - 1.5)))
                fy = wy + int(round(math.sin(math.radians(a)) * (rw - 1.5)))
                p.rect(fx, fy, fx + 1, fy + 1, MIMOSA1 if a % 90 else RED2)
        # the placard: a horse's head in a laurel crown, MERCI underneath
        bx0, by0 = x + 4, y - 18
        p.rect(bx0, by0, bx0 + 21, by0 + 25, TEXT_PAL[0])
        p.box(bx0, by0, bx0 + 21, by0 + 25, INK)
        p.ellipse(bx0 + 3, by0 + 2, bx0 + 18, by0 + 16, GREEN1)       # laurel ring
        p.ellipse(bx0 + 5, by0 + 4, bx0 + 16, by0 + 14, TEXT_PAL[0])
        p.poly([(bx0 + 8, by0 + 5), (bx0 + 13, by0 + 6), (bx0 + 14, by0 + 13), (bx0 + 11, by0 + 13), (bx0 + 9, by0 + 9)], HORSE1)
        p.dot(bx0 + 12, by0 + 7, INK)
        sign_text(p, bx0 + 1, by0 + 18, "MERCI", INK)
    flowers = (MIMOSA1, RED2) if deco else None
    if horses >= 4:                                  # the two extra horses in front
        pair(p, x + 106, y + 17, 1, deco=flowers, dark=True)    # (drawn first: the wheelers' heads
    if horses >= 2:                                  #  overlap the leaders' quarters)
        pair(p, x + 68, y + 17, 1, deco=flowers)


def crowd(p, x0, x1, y, seed, n=14):
    """A row of people in dark winter coats, as in every 11-1-13 photo:
    mostly bowlers, some caps and top hats, women in wide hats with a
    plume. Stone palette only (ink, grey, pale faces)."""
    r = random.Random(seed)
    xs = sorted(r.randrange(x0, x1) for _ in range(n))
    for x in xs:
        k = r.random()
        h = r.randrange(0, 3)
        p.rect(x - 3, y + 4 - h, x + 3, y + 16, INK if r.random() < 0.7 else STONE0)   # coat
        p.rect(x - 1, y + 5 - h, x + 1, y + 6 - h, STONE1)                             # collar
        p.rect(x - 2, y + 1 - h, x + 2, y + 4 - h, STONE3)                             # face
        if k < 0.45:                                   # bowler
            p.rect(x - 2, y - 2 - h, x + 2, y + 0 - h, INK)
            p.rect(x - 3, y + 0 - h, x + 3, y + 0 - h, INK)
        elif k < 0.65:                                 # flat cap
            p.rect(x - 2, y - 1 - h, x + 3, y + 0 - h, STONE1)
        elif k < 0.75:                                 # top hat
            p.rect(x - 2, y - 4 - h, x + 2, y + 0 - h, INK)
            p.rect(x - 3, y + 0 - h, x + 3, y + 0 - h, INK)
        else:                                          # a woman's wide hat with a plume
            p.ellipse(x - 6, y - 2 - h, x + 6, y + 1 - h, INK)
            p.line([(x + 1, y - 2 - h), (x + 5, y - 6 - h)], STONE3)


def mask(walk_top, extra=None):
    m = ["#" * 20] * walk_top + ["." * 20] * (18 - walk_top)
    for k, v in (extra or {}).items():
        m[k] = v
    return m


# =================================================================== rooms

@scene("grenier")
def grenier():
    """The poet's attic room under the roof: a sloped ceiling, the skylight
    with rain on it, an iron bed, a table with the inkwell, a stove."""
    pals = [
        [WARM0, WARM1, WARM2, WARM3],      # 0 wood and walls in lamp light
        [INK, SLATE1, SKY1, SKY3],         # 1 skylight, rain
        [WARM0, WOOD0, WOOD1, WOOD2],      # 2 floorboards
        LAMP_PAL,
        [INK, STONE1, STONE2, CREAM],      # 4 plaster, linen, paper
        TEXT_PAL,
        [INK, RED0, RED1, CREAM],          # 6 the blanket, the scarf
        [INK, ZINC0, ZINC1, ZINC2],        # 7 the stove, the bed frame
    ]
    p = Painter(WARM1)
    p.rect(0, 0, 159, 87, STONE2)                       # plaster wall
    p.pattern(0, 0, 159, 87, ["00000000", "00010000", "00000000", "00000001"], {"0": STONE2, "1": STONE1})
    p.poly([(0, 0), (159, 0), (159, 22), (0, 52)], WARM1)   # sloped ceiling
    for k in range(0, 160, 20):                         # rafters
        p.line([(k, 0), (k, 52 - k * 30 // 159)], WARM0, 2)
    p.line([(0, 52), (159, 22)], WARM0, 2)
    # skylight in the slope, rain streaks
    p.poly([(92, 8), (132, 2), (132, 24), (92, 30)], INK)
    p.poly([(94, 9), (130, 4), (130, 22), (94, 28)], SKY1)
    p.line([(112, 6), (112, 26)], INK)
    rain(p, 95, 6, 129, 26, SKY3, seed=8, n=14)
    p.rect(0, 88, 159, 143, WOOD1)                      # floorboards
    for y in range(90, 144, 6):
        p.rect(0, y, 159, y, WOOD0)
        r = random.Random(y)
        for _ in range(3):
            x = r.randrange(0, 150)
            p.rect(x, y - 5, x, y - 1, WOOD0)
    p.rect(0, 86, 159, 88, WARM0)                       # skirting
    # the iron bed (left), red blanket
    p.rect(6, 66, 54, 92, ZINC1)
    p.rect(8, 70, 52, 88, RED1)
    p.rect(8, 70, 52, 72, RED2)
    p.rect(8, 64, 22, 72, CREAM)                        # pillow
    p.rect(4, 56, 6, 96, ZINC0)
    p.rect(54, 62, 56, 96, ZINC0)
    p.rect(4, 56, 6, 58, ZINC2)
    # a shelf of books
    p.rect(62, 46, 92, 47, WOOD0)
    for k, c in enumerate((RED1, GREEN1, CREAM, WOOD2, RED0, SLATE1, CREAM)):
        p.rect(63 + k * 4, 38 + (k % 3), 65 + k * 4, 45, c)
    # the table with inkwell, paper, the candle
    p.rect(100, 70, 146, 74, WOOD2)
    p.rect(102, 74, 104, 96, WOOD0)
    p.rect(142, 74, 144, 96, WOOD0)
    p.rect(110, 66, 124, 69, CREAM)                     # a page
    p.rect(114, 67, 121, 67, INK)
    p.rect(128, 64, 131, 69, INK)                       # inkwell
    p.line([(130, 63), (134, 57)], CREAM)               # the pen
    p.rect(138, 60, 139, 69, CREAM)                     # candle
    p.dot(138, 58, WARM3)
    p.dot(138, 59, WARM2)
    # the little stove and its pipe
    p.rect(64, 70, 80, 92, ZINC0)
    p.rect(66, 74, 78, 80, INK)
    p.rect(68, 76, 76, 78, WARM2)
    p.rect(70, 20, 73, 70, ZINC0)
    # coat on its hook, the long scarf
    p.rect(150, 40, 151, 42, INK)
    p.rect(146, 42, 156, 66, SLATE0)
    p.rect(149, 42, 151, 72, RED1)
    # door at the bottom (exit)
    p.rect(68, 136, 92, 143, WARM0)
    return pals, p.img, MASKS["grenier"]


@scene("rue")
def rue():
    """A street near Saint-Sulpice: the poet's house door, a bakery, the
    paper boy's corner, a Morris column. The street runs on to the right."""
    pals = [
        [SKY0, SKY1, SKY2, SKY3],          # 0 sky
        [INK, STONE1, STONE2, STONE3],     # 1 stone fronts
        [WET0, WET1, WET2, WET3],          # 2 wet setts
        LAMP_PAL,
        [INK, GREEN0, GREEN1, CREAM],      # 4 Morris column and its posters
        TEXT_PAL,
        [INK, SLATE0, SLATE1, SLATE2],     # 6 roofs, glass
        [INK, WOOD1, MIMOSA0, CREAM],      # 7 bakery front, posters
    ]
    p = Painter(SKY1)
    sky(p, 30, seed=3)
    facade(p, 0, 70, 22, 98, 1, wall=STONE2, shop=WOOD1)
    facade(p, 74, 159, 18, 98, 4, wall=STONE3, shop=WOOD1)
    p.rect(71, 10, 73, 98, STONE1)
    # the poet's door (left house): a carriage door
    p.rect(14, 80, 34, 98, WOOD0)
    p.poly([(14, 80), (24, 74), (34, 80)], WOOD0)
    p.rect(24, 80, 24, 98, INK)
    p.dot(22, 89, MIMOSA1)
    p.dot(26, 89, MIMOSA1)
    # the bakery (right house): cream sign band, loaves in the window
    sign_board(p, 80, 76, "BOULANGERIE")
    for bx in range(92, 146, 9):
        p.ellipse(bx, 90, bx + 6, 93, MIMOSA0)
    rain(p, 0, 0, 159, 100, SKY3, seed=2, n=26)
    setts(p, 0, 99, 159, 143)
    p.rect(0, 98, 159, 100, STONE3)                     # kerb
    puddle(p, 40, 120, 18)
    puddle(p, 110, 132, 14)
    morris(p, 128, 70)
    gaslamp(p, 60, 62, 108)
    return pals, p.img, MASKS["rue"]


@scene("place")
def place():
    """Place Saint-Sulpice: the great fountain with its basins, the church's
    north tower behind, bare trees, the flower stall. On to the church."""
    pals = [
        [SKY0, SKY1, SKY2, SKY3],
        [INK, STONE1, STONE2, STONE3],
        [WET0, WET1, WET2, WET3],
        LAMP_PAL,
        [INK, TREE0, TREE1, STONE1],       # 4 bare trees
        TEXT_PAL,
        [INK, MIMOSA0, MIMOSA1, CREAM],    # 6 mimosa on the stall
        [INK, RED1, VIOLET1, GREEN1],      # 7 roses, violets, the awning
    ]
    p = Painter(SKY1)
    sky(p, 60, seed=4)
    # the church's tower at the right, far
    p.rect(118, 6, 159, 70, STONE2)
    p.rect(118, 6, 159, 9, STONE3)
    for k in range(3):
        p.rect(124 + k * 12, 14, 130 + k * 12, 34, STONE1)
        p.ellipse(124 + k * 12, 11, 130 + k * 12, 17, STONE1)
    p.rect(118, 38, 159, 40, STONE1)
    for k in range(4):
        p.rect(121 + k * 10, 44, 125 + k * 10, 70, STONE3)
        p.rect(121 + k * 10, 44, 121 + k * 10, 70, STONE1)
    # houses on the left
    facade(p, 0, 60, 26, 74, 7, wall=STONE2)
    facade(p, 62, 116, 30, 74, 9, wall=STONE3)
    bare_tree(p, 20, 30, 86, seed=3)
    bare_tree(p, 100, 34, 86, seed=5)
    p.rect(0, 74, 159, 86, STONE1)
    setts(p, 0, 86, 159, 143)
    p.rect(0, 85, 159, 86, STONE3)
    # the fountain: big lower basin, a tiered pavilion, small upper basins
    cx = 74
    p.ellipse(cx - 44, 92, cx + 44, 112, STONE1)
    p.ellipse(cx - 42, 92, cx + 42, 108, STONE3)
    p.ellipse(cx - 38, 94, cx + 38, 106, WET2)
    p.ellipse(cx - 30, 96, cx + 30, 104, WET3)
    p.rect(cx - 14, 56, cx + 14, 100, STONE2)
    p.rect(cx - 16, 54, cx + 16, 58, STONE3)
    p.poly([(cx - 14, 54), (cx, 44), (cx + 14, 54)], STONE2)
    p.rect(cx - 2, 38, cx + 2, 46, STONE3)
    for nx in (cx - 10, cx + 3):                        # two niches with seated figures
        p.rect(nx, 62, nx + 7, 80, STONE1)
        p.ellipse(nx + 2, 64, nx + 5, 67, STONE3)
        p.rect(nx + 1, 68, nx + 6, 79, STONE3)
    p.ellipse(cx - 24, 82, cx + 24, 92, STONE3)         # middle basin
    p.ellipse(cx - 22, 84, cx + 22, 90, WET3)
    for lx in (cx - 22, cx + 16):                       # lions at the corners
        p.ellipse(lx, 96, lx + 8, 102, STONE2)
        p.ellipse(lx + (6 if lx > cx else 0), 94, lx + (8 if lx > cx else 2), 98, STONE1)
    # the flower stall (left, under a striped awning)
    p.rect(4, 100, 30, 120, WOOD1)
    p.rect(2, 94, 32, 98, GREEN1)
    for k in range(2, 32, 6):
        p.rect(k, 94, k + 2, 98, CREAM)
    for k in range(6, 28, 5):
        p.ellipse(k, 99, k + 4, 103, MIMOSA1 if k % 2 else MIMOSA0)
        p.ellipse(k + 1, 104, k + 4, 107, RED1 if k % 3 else VIOLET1)
    gaslamp(p, 140, 84, 120)
    puddle(p, 120, 130, 16)
    return pals, p.img, MASKS["place"]


def _eglise(deco):
    pals = [
        [SKY0, SKY1, SKY2, SKY3],
        [INK, STONE1, STONE2, STONE3],
        [WET0, WET1, WET2, WET3],
        LAMP_PAL,
        [INK, BODY0, BODY1, BODY2],        # 4 omnibus body
        TEXT_PAL,
        [INK, HORSE0, HORSE1, HORSE2],     # 6 grey horses, glass
        [INK, GREEN1, MIMOSA1, RED2] if deco else [INK, CREAM, WOOD1, GLASS1],   # 7 flowers / trim
    ]
    p = Painter(SKY1)
    sky(p, 20, seed=6)
    # the church front: two storeys of columns (portico), steps
    p.rect(0, 8, 159, 82, STONE2)
    p.rect(0, 8, 159, 11, STONE3)
    p.rect(0, 40, 159, 44, STONE3)
    p.rect(0, 44, 159, 46, STONE1)
    for k in range(0, 160, 16):
        p.rect(k + 4, 12, k + 9, 40, STONE3)
        p.rect(k + 4, 12, k + 4, 40, STONE1)
        p.rect(k + 3, 12, k + 10, 13, STONE3)
        p.rect(k + 3, 48, k + 11, 80, STONE3)
        p.rect(k + 3, 48, k + 4, 80, STONE1)
        p.rect(k + 2, 46, k + 12, 47, STONE3)
        p.rect(k + 11, 14, k + 18, 40, STONE1)
        p.rect(k + 12, 49, k + 18, 80, STONE0)
    for y in (80, 83, 86):                              # steps
        p.rect(0, y, 159, y + 1, STONE3)
        p.rect(0, y + 2, 159, y + 2, STONE1)
    setts(p, 0, 89, 159, 143)
    crowd(p, 128, 159, 80, seed=11, n=5)
    omnibus(p, 16, 66, deco=deco, horses=2)
    gaslamp(p, 150, 92, 132)
    puddle(p, 120, 132, 20)
    return pals, p.img, MASKS["eglise"]


@scene("eglise")
def eglise():
    """Before the church: the last omnibus waits, two grey horses."""
    return _eglise(False)


@scene("eglise2")
def eglise2():
    """The same, dressed: mimosa, roses, violets, the MERCI banner."""
    return _eglise(True)


@scene("imperiale")
def imperiale():
    """On the upper deck: the rail in front, the benches, the singing men;
    rooftops and chimneys going by under the grey sky."""
    pals = [
        [SKY0, SKY1, SKY2, SKY3],
        [INK, SLATE0, SLATE1, SLATE2],     # 1 roofs
        [INK, BODY0, BODY1, BODY2],        # 2 deck boards, benches
        LAMP_PAL,
        [INK, STONE1, STONE2, STONE3],     # 4 chimneys, stone
        TEXT_PAL,
        [INK, MIMOSA0, MIMOSA1, CREAM],    # 6 mimosa on the rail
        [INK, RED1, VIOLET1, GREEN1],      # 7 wreaths
    ]
    p = Painter(SKY1)
    sky(p, 70, seed=9)
    rain(p, 0, 0, 159, 60, SKY3, seed=3, n=30)
    r = random.Random(4)
    x = 0
    while x < 160:                                      # roofs going by
        w = r.randrange(26, 44)
        top = r.randrange(36, 52)
        p.rect(x, top, x + w, 74, SLATE1)
        p.poly([(x, top), (x + 4, top - 6), (x + w - 4, top - 6), (x + w, top)], SLATE2)
        for cx in range(x + 4, x + w - 4, 9):
            p.rect(cx, top - 12, cx + 3, top - 6, STONE2)
            p.rect(cx, top - 13, cx + 3, top - 13, STONE1)
        x += w + 1
    p.rect(0, 74, 159, 143, BODY1)                      # the deck
    for y in range(78, 144, 8):
        p.rect(0, y, 159, y, BODY0)
    for by in (92, 118):                                # two benches, back to back
        p.rect(4, by, 155, by + 6, BODY2)
        p.rect(4, by + 6, 155, by + 8, BODY0)
    p.rect(0, 70, 159, 72, INK)                         # the rail
    for k in range(0, 160, 6):
        p.rect(k, 72, k, 78, INK)
        p.ellipse(k, 66, k + 4, 70, MIMOSA1 if k % 12 else MIMOSA0)
    p.rect(0, 78, 159, 79, INK)
    for wx in (30, 110):                                # wreaths hung on the rail
        p.ellipse(wx, 60, wx + 14, 74, GREEN1)
        p.ellipse(wx + 3, 63, wx + 11, 71, BODY1)
        p.ellipse(wx, 66, wx + 4, 70, RED1)
        p.ellipse(wx + 10, 62, wx + 14, 66, VIOLET1)
        p.rect(wx + 5, 72, wx + 9, 82, CREAM)           # ribbon
    p.rect(0, 136, 159, 143, INK)                       # stair hole at the back
    return pals, p.img, MASKS["imperiale"]


@scene("quai")
def quai():
    """The riverside: the parapet with the booksellers' boxes, the Seine
    high and brown after the rain, a stone bridge downstream (not named:
    which bridge the procession crossed is not sourced)."""
    pals = [
        [SKY0, SKY1, SKY2, SKY3],
        [INK, STONE1, STONE2, STONE3],
        [WET0, WET1, WET2, WET3],
        LAMP_PAL,
        [INK, TREE0, TREE1, STONE1],
        TEXT_PAL,
        [WATER0, WATER1, WATER2, SKY2],    # 6 river
        [INK, GREEN0, GREEN1, CREAM],      # 7 bookboxes
    ]
    p = Painter(SKY1)
    sky(p, 40, seed=12)
    # the far bank: low houses
    for k, x in enumerate(range(0, 160, 22)):
        h = 12 + (k * 7) % 10
        p.rect(x, 40 - h, x + 20, 44, STONE2 if k % 2 else STONE1)
        p.rect(x, 40 - h, x + 20, 40 - h + 2, SLATE1)
    # the bridge: three arches
    p.rect(0, 44, 159, 50, STONE2)
    for ax in (10, 62, 114):
        p.ellipse(ax, 46, ax + 36, 70, WATER0)
    p.rect(0, 43, 159, 44, STONE3)
    p.rect(0, 58, 159, 82, WATER1)
    p.dither(0, 52, 159, 82, WATER1, WATER0)
    r = random.Random(6)
    for _ in range(40):                                 # fast water
        x, y = r.randrange(0, 150), r.randrange(54, 80)
        p.rect(x, y, x + r.randrange(3, 9), y, WATER2)
    for ax in (10, 62, 114):
        p.rect(ax + 14, 50, ax + 22, 56, STONE1)
    # the parapet and the green boxes on it
    p.rect(0, 82, 159, 92, STONE2)
    p.rect(0, 82, 159, 83, STONE3)
    for bx in (6, 46, 86, 126):
        p.rect(bx, 72, bx + 28, 82, GREEN1)
        p.rect(bx, 72, bx + 28, 73, GREEN2)
        p.rect(bx + 2, 75, bx + 26, 81, GREEN0)
        for k in range(bx + 3, bx + 26, 3):
            p.rect(k, 76, k + 1, 81, (CREAM, GREEN2, STONE3)[k % 3])
    setts(p, 0, 93, 159, 143)
    p.rect(0, 92, 159, 93, STONE3)
    puddle(p, 70, 120, 18)
    gaslamp(p, 80, 92, 124)
    omnibus(p, 128, 66, deco=True, horses=0)     # waiting on the right: board it there
    return pals, p.img, MASKS["quai"]


def _faubourg(horses):
    pals = [
        [SKY0, SKY1, SKY2, SKY3],
        [INK, STONE1, STONE2, STONE3],
        [WET0, WET1, WET2, WET3],
        LAMP_PAL,
        [INK, BODY0, BODY1, BODY2],
        TEXT_PAL,
        [INK, HORSE0, HORSE1, HORSE2],
        [INK, GREEN1, MIMOSA1, RED2],
    ]
    p = Painter(SKY1)
    sky(p, 24, seed=14)
    # Older houses as on the 11-1-13 rue Saint-Martin photo (Meurisse 33455):
    # plain plastered fronts, tall windows with folded shutters, painted
    # fascia boards over the shops. Windows on an 8 px grid so tiles repeat.
    old_houses(p, 0, 159, 8, 92, seed=21)
    sign_board(p, 112, 56, "RESTAURANT")
    # the carriage gate to the courtyard (left house)
    p.rect(2, 64, 25, 92, INK)                          # porte cochere
    p.rect(4, 66, 23, 92, STONE1)
    for gx in range(4, 24, 4):
        p.rect(gx, 66, gx, 92, INK)
    p.rect(4, 76, 23, 76, INK)
    setts(p, 0, 93, 159, 143)
    p.rect(0, 92, 159, 94, STONE3)
    omnibus(p, 48 if horses == 2 else 0, 74, deco=True, horses=horses)
    puddle(p, 6, 130, 22)
    return pals, p.img, MASKS["faubourg" + ("2" if horses == 4 else "")]


@scene("faubourg")
def faubourg():
    """Rue du Faubourg-Saint-Martin: the omnibus is too full for two horses
    (source: two horses were added here). A carriage gate to a courtyard."""
    return _faubourg(2)


@scene("faubourg2")
def faubourg2():
    return _faubourg(4)


@scene("cour")
def cour():
    """A carter's courtyard (generic, not a sourced place): stable doors,
    hay, a water trough, puddles."""
    pals = [
        [SKY0, SKY1, SKY2, SKY3],
        [INK, STONE1, STONE2, STONE3],
        [WET0, WET1, WET2, WET3],
        LAMP_PAL,
        [INK, WOOD0, WOOD1, WOOD2],        # 4 stable doors
        TEXT_PAL,
        [INK, MIMOSA0, MIMOSA1, CREAM],    # 6 hay
        [INK, ZINC0, ZINC1, ZINC2],        # 7 trough, buckets
    ]
    p = Painter(SKY1)
    sky(p, 18, seed=16)
    p.rect(0, 12, 159, 76, STONE2)
    p.rect(0, 12, 159, 14, STONE3)
    for k, x in enumerate((8, 56, 104)):                # three stable doors
        p.rect(x, 40, x + 40, 76, WOOD1)
        p.rect(x, 40, x + 40, 42, WOOD0)
        p.rect(x + 20, 40, x + 20, 76, WOOD0)
        p.rect(x, 56, x + 40, 57, WOOD0)
        p.line([(x, 42), (x + 20, 56)], WOOD0)
        p.line([(x + 20, 42), (x + 40, 56)], WOOD0)
        p.rect(x + 4, 20, x + 36, 32, STONE1)           # hay loft hatch
        p.rect(x + 6, 22, x + 34, 30, MIMOSA0)
        p.rect(x + 6, 22, x + 34, 23, MIMOSA1)
    setts(p, 0, 77, 159, 143)
    p.rect(0, 76, 159, 77, STONE3)
    p.ellipse(110, 92, 150, 104, MIMOSA0)               # a heap of hay
    p.ellipse(114, 90, 146, 100, MIMOSA1)
    p.rect(10, 96, 50, 106, ZINC0)                      # trough
    p.rect(12, 96, 48, 99, ZINC2)
    p.rect(60, 100, 66, 108, ZINC1)                     # bucket
    puddle(p, 70, 126, 24)
    return pals, p.img, MASKS["cour"]


@scene("allemagne")
def allemagne():
    """Rue d'Allemagne, late afternoon: a bistro on the left (where some of
    the procession slipped away: source), a bakery on the right."""
    pals = [
        [SKY0, SKY1, SKY2, SKY3],
        [INK, STONE1, STONE2, STONE3],
        [WET0, WET1, WET2, WET3],
        LAMP_PAL,
        [INK, RED0, RED1, CREAM],          # 4 bistro front
        TEXT_PAL,
        [INK, WARM1, WARM2, WARM3],        # 6 lit windows
        [INK, WOOD1, MIMOSA0, CREAM],      # 7 bakery
    ]
    p = Painter(SKY1)
    sky(p, 28, seed=18)
    facade(p, 0, 76, 22, 96, 31, wall=STONE2, shop=RED0)
    facade(p, 80, 159, 24, 96, 32, wall=STONE3, shop=WOOD1)
    # bistro: lit windows, door
    for wx in (6, 46):                                  # windows: dim, lace half-curtains
        p.rect(wx, 82, wx + 22, 96, RED0)
        p.rect(wx + 2, 84, wx + 20, 94, WARM1)
        p.rect(wx + 2, 89, wx + 20, 94, CREAM)
    p.rect(31, 79, 43, 96, INK)                         # the bistro door, open and lit
    p.rect(33, 81, 41, 96, WARM3)
    p.rect(33, 90, 41, 96, WARM2)
    p.rect(36, 83, 38, 89, WARM1)                       # someone inside
    sign_board(p, 27, 71, "CAFE")
    sign_board(p, 6, 71, "VINS")
    # bakery: loaves
    sign_board(p, 96, 72, "BOULANGERIE")
    for bx in range(90, 148, 8):
        p.ellipse(bx, 88, bx + 6, 92, MIMOSA0)
        p.ellipse(bx + 1, 88, bx + 5, 90, CREAM)
    p.rect(115, 83, 125, 96, INK)                       # the bakery door, open
    p.rect(117, 85, 123, 96, CREAM)
    setts(p, 0, 97, 159, 143)
    p.rect(0, 96, 159, 98, STONE3)
    crowd(p, 56, 100, 82, seed=19, n=6)
    gaslamp(p, 78, 60, 112)
    puddle(p, 30, 124, 20)
    return pals, p.img, MASKS["allemagne"]


@scene("bistro")
def bistro():
    """Inside the bistro: the zinc counter, a mirror, a stove, a piano."""
    pals = [
        [WARM0, WARM1, WARM2, WARM3],      # 0 walls in lamplight
        [INK, ZINC0, ZINC1, ZINC2],        # 1 the zinc
        [WARM0, WOOD0, WOOD1, WOOD2],      # 2 floor, tables
        LAMP_PAL,
        [INK, GLASS0, GLASS1, CREAM],      # 4 mirror, bottles
        TEXT_PAL,
        [INK, RED0, RED1, CREAM],          # 6 banquette
        [INK, STONE0, STONE1, STONE3],     # 7 tiles
    ]
    p = Painter(WARM1)
    p.rect(0, 0, 159, 70, WARM1)
    p.pattern(0, 0, 159, 70, ["0000", "0001"], {"0": WARM1, "1": WARM0})
    p.rect(10, 10, 90, 40, GLASS0)                      # mirror
    p.rect(12, 12, 88, 38, GLASS1)
    p.line([(20, 36), (40, 14)], CREAM)
    p.rect(8, 8, 92, 9, WARM3)
    for k in range(14, 88, 6):                          # bottles on the shelf
        p.rect(k, 42, k + 3, 52, (GLASS0, RED1, GREEN1, WOOD1)[k % 4])
    p.rect(10, 52, 92, 53, WOOD0)
    p.rect(0, 58, 100, 74, ZINC1)                       # the counter
    p.rect(0, 58, 100, 60, ZINC2)
    p.rect(0, 74, 100, 78, WOOD0)
    p.rect(104, 30, 156, 70, WOOD0)                     # upright piano
    p.rect(106, 32, 154, 50, WOOD1)
    p.rect(106, 54, 154, 58, CREAM)
    for k in range(108, 154, 4):
        p.rect(k, 54, k + 1, 56, INK)
    p.rect(108, 58, 112, 76, WOOD0)
    p.rect(148, 58, 152, 76, WOOD0)
    p.rect(0, 78, 159, 143, STONE1)                     # tiled floor
    p.pattern(0, 78, 159, 143, ["0011", "0011", "1100", "1100"], {"0": STONE1, "1": STONE3})
    for tx in (20, 76, 128):                            # little round tables
        for cx, f in ((tx - 7, 1), (tx + 21, -1)):      # bentwood chairs either side
            p.line([(cx + 3, 96), (cx + 3, 112)], WOOD0, 2)        # back post, curved top
            p.ellipse(cx + (0 if f > 0 else 2), 94, cx + (5 if f > 0 else 7), 100, WOOD0)
            p.rect(cx, 110, cx + 6, 111, WOOD1)                    # seat
            p.ellipse(cx + 1, 111, cx + 5, 114, WOOD0)             # the ring under it
            p.line([(cx, 112), (cx - 1, 124)], WOOD0)
            p.line([(cx + 6, 112), (cx + 7, 124)], WOOD0)
        p.ellipse(tx, 104, tx + 20, 110, CREAM)         # marble top
        p.ellipse(tx, 104, tx + 20, 109, STONE3)
        p.rect(tx + 9, 110, tx + 11, 124, WOOD0)
        p.rect(tx + 5, 124, tx + 15, 125, WOOD0)
    p.rect(26, 100, 28, 104, GLASS1)                    # a glass and a saucer on two tables
    p.rect(132, 101, 134, 104, GLASS1)
    p.rect(138, 102, 141, 104, GREEN1)
    # the absinthe fountain on the zinc: a glass bowl on a stand, four taps,
    # glasses under them with a slotted spoon and a sugar lump
    p.rect(64, 36, 74, 46, GLASS1)
    p.box(64, 36, 74, 46, INK)
    p.rect(66, 38, 67, 44, CREAM)
    p.rect(68, 46, 70, 56, ZINC2)
    p.rect(62, 47, 76, 48, ZINC2)
    for k in (62, 67, 71, 76):
        p.rect(k, 49, k, 50, INK)
    for k in (60, 74):
        p.rect(k, 52, k + 4, 57, GLASS1)
        p.rect(k, 54, k + 4, 57, GREEN1)
        p.rect(k - 1, 51, k + 5, 51, ZINC0)
        p.rect(k + 1, 50, k + 2, 50, CREAM)
    for k in (24, 34):                                  # two seltzer siphons
        p.rect(k, 47, k + 4, 57, GLASS0)
        p.rect(k + 1, 48, k + 2, 56, GLASS1)
        p.rect(k, 43, k + 4, 46, ZINC2)
        p.rect(k + 4, 44, k + 6, 44, ZINC2)
    p.ellipse(124, 8, 140, 24, WOOD0)                   # the wall clock over the piano
    p.ellipse(126, 10, 138, 22, CREAM)
    p.line([(132, 16), (132, 11)], INK)
    p.line([(132, 16), (136, 16)], INK)
    p.rect(154, 82, 155, 130, WOOD0)                    # the coat stand by the wall
    p.rect(150, 82, 159, 83, WOOD0)
    p.ellipse(148, 78, 154, 83, INK)                    # a bowler on it
    p.rect(146, 83, 156, 83, INK)
    p.rect(151, 130, 158, 131, WOOD0)
    p.rect(64, 136, 92, 143, WARM0)                     # the door
    return pals, p.img, MASKS["bistro"]


@scene("boulangerie")
def boulangerie():
    """Inside the bakery on rue d'Allemagne (generic, not a sourced shop):
    painted glass panels with wheat over the shelves, long loaves standing
    in baskets, round loaves, a marble counter with a glass case of
    croissants, a tiled floor. Painted glass ceilings and wall panels were
    a common Belle Epoque bakery decor; this one is invented."""
    pals = [
        [INK, CREAM, MIMOSA0, WOOD1],      # 0 painted glass panels: wheat
        [INK, WOOD0, WOOD1, WOOD2],        # 1 shelves, baskets
        [INK, WOOD1, WOOD2, CREAM],        # 2 loaves
        LAMP_PAL,
        [INK, STONE1, STONE3, CREAM],      # 4 marble, floor tiles
        TEXT_PAL,
        [INK, GLASS0, GLASS1, CREAM],      # 6 the glass case
        [INK, MIMOSA0, WOOD2, CREAM],      # 7 croissants
    ]
    p = Painter(CREAM)
    p.rect(0, 0, 159, 4, WOOD0)                         # cornice
    for px0 in (4, 56, 108):                            # three painted glass panels
        p.rect(px0, 6, px0 + 47, 36, WOOD1)
        p.rect(px0 + 2, 8, px0 + 45, 34, CREAM)
        for k in range(5):                              # a sheaf of wheat
            cx = px0 + 14 + k * 5
            p.line([(px0 + 24, 32), (cx, 14)], MIMOSA0)
            p.ellipse(cx - 1, 11, cx + 1, 16, MIMOSA0)
        p.rect(px0 + 20, 26, px0 + 28, 27, WOOD1)       # the band round it
    p.rect(0, 38, 159, 39, WOOD0)
    p.rect(0, 40, 159, 66, WOOD0)                       # shelves
    for sy in (52, 64):
        p.rect(0, sy, 159, sy + 1, WOOD2)
    for bx in range(4, 156, 12):                        # long loaves standing in baskets
        for k in range(3):
            lx = bx + k * 3
            p.line([(lx, 51), (lx + 2, 41)], WOOD2, 2)
            p.dot(lx + 2, 41, CREAM)
        p.rect(bx - 1, 46, bx + 9, 51, WOOD1)
        p.rect(bx - 1, 46, bx + 9, 46, INK)
    for rx in range(6, 156, 10):                        # round loaves
        p.ellipse(rx, 56, rx + 8, 63, WOOD1)
        p.line([(rx + 2, 59), (rx + 6, 59)], CREAM)
    p.rect(0, 67, 159, 70, STONE3)                      # the marble counter
    p.rect(0, 70, 159, 71, STONE1)
    p.rect(0, 72, 159, 86, WOOD1)
    for gx in (8, 88):                                  # glass cases of croissants
        p.rect(gx, 73, gx + 63, 85, INK)
        p.rect(gx + 1, 74, gx + 62, 84, GLASS1)
        for cx in range(gx + 4, gx + 60, 8):
            p.ellipse(cx, 78, cx + 6, 82, MIMOSA0)
            p.line([(cx + 1, 80), (cx + 5, 80)], WOOD2)
    p.rect(0, 87, 159, 143, STONE3)                     # tiled floor
    p.pattern(0, 87, 159, 143, ["0001", "0010", "0100", "1000"], {"0": STONE3, "1": STONE1})
    # the brass scale on the counter: two pans, a beam, a row of weights
    p.rect(77, 64, 85, 66, WOOD0)
    p.rect(80, 58, 82, 64, WOOD2)
    p.rect(74, 58, 88, 58, WOOD2)
    p.ellipse(72, 56, 78, 59, WOOD2)
    p.ellipse(84, 56, 90, 59, WOOD2)
    for k, h in ((92, 2), (95, 3), (99, 4), (104, 5)):
        p.rect(k, 66 - h, k + h - 1, 66, WOOD2)
        p.rect(k, 66 - h, k + h - 1, 66 - h, CREAM)
    # sweets in glass jars at the end of the counter
    for k, c in ((140, RED2), (150, MIMOSA1)):
        p.rect(k, 56, k + 7, 66, GLASS1)
        p.box(k, 56, k + 7, 66, INK)
        p.rect(k + 1, 61, k + 6, 65, c)
        p.rect(k + 1, 54, k + 6, 55, WOOD1)
    # flour sacks by the door (one with a cat-shaped dent), a basket of loaves
    for sx, sy in ((14, 112), (26, 114), (19, 104)):
        p.ellipse(sx - 1, sy - 1, sx + 13, sy + 21, INK)
        p.ellipse(sx, sy, sx + 12, sy + 20, CREAM)
        p.rect(sx + 3, sy + 1, sx + 9, sy + 2, WOOD1)
        p.line([(sx + 3, sy + 10), (sx + 9, sy + 10)], WOOD1)
    p.ellipse(22, 104, 30, 108, STONE3)                 # the dent
    p.ellipse(120, 118, 144, 134, INK)                  # the basket
    p.ellipse(121, 119, 143, 133, WOOD1)
    p.pattern(122, 124, 142, 132, ["01", "10"], {"0": WOOD1, "1": WOOD0})
    for k in range(124, 142, 5):
        p.line([(k, 124), (k + 3, 108)], WOOD2, 2)
        p.dot(k + 3, 108, CREAM)
    p.rect(64, 136, 92, 143, WOOD0)                     # the door
    return pals, p.img, MASKS["boulangerie"]


@scene("depot")
def depot():
    """The depot at La Villette end, late afternoon (generic: its name and
    look are not sourced). The omnibus is unharnessed, the horses wait, a
    long table for the lunch."""
    pals = [
        [STONE0, GLASS1, SKY1, SKY3],      # 0 glazed roof, grey daylight
        [INK, STONE1, STONE2, STONE3],
        [WET0, WET1, WET2, WET3],
        LAMP_PAL,
        [INK, BODY0, BODY1, BODY2],
        TEXT_PAL,
        [INK, HORSE0, HORSE1, HORSE2],
        [INK, GREEN1, MIMOSA1, RED2],
    ]
    p = Painter(SKY1)
    # An iron-and-glass depot shed (generic: the La Villette depot's look is
    # not sourced; Paris omnibus depots of the period were iron-framed halls
    # with glazed roofs - see docs/episode2-1913/ART_SOURCES.md).
    p.rect(0, 0, 159, 80, INK)                                   # dark hall
    for y in range(0, 40, 8):                                    # glazed roof, grey light through it
        p.rect(0, y, 159, y + 6, SKY3 if y < 16 else SKY1)
        p.rect(0, y + 7, 159, y + 7, STONE0)
    for x in range(0, 160, 8):
        p.rect(x, 0, x, 39, STONE0)                               # glazing bars
    p.rect(0, 40, 159, 43, STONE1)                               # iron girder
    for x in range(0, 160, 8):
        p.line([(x, 40), (x + 4, 43)], INK)                      # lattice
        p.line([(x + 4, 43), (x + 8, 40)], INK)
    for x in range(8, 160, 32):                                  # cast-iron columns
        p.rect(x, 44, x + 2, 80, STONE1)
        p.rect(x - 1, 44, x + 3, 46, STONE2)
        p.rect(x - 1, 78, x + 3, 80, STONE2)
    setts(p, 0, 81, 159, 143)
    p.rect(0, 80, 159, 81, STONE3)
    omnibus(p, 16, 50, deco=True, horses=0)
    horse(p, 92, 70, 1, deco=(MIMOSA1, RED2, CREAM))     # the horses, unharnessed
    horse(p, 116, 78, -1, deco=(MIMOSA1, RED2, CREAM))
    p.rect(10, 118, 90, 122, CREAM)                      # the lunch table
    p.rect(14, 122, 16, 134, WOOD0)
    p.rect(84, 122, 86, 134, WOOD0)
    for k in range(16, 88, 10):
        p.rect(k, 115, k + 2, 118, RED2 if k % 20 else CREAM)
    gaslamp(p, 150, 92, 132)
    return pals, p.img, MASKS["depot"]


# Walk masks ('.' walk, '#' solid), read off the pictures (/tmp/maskview).
MASKS = {
    "grenier": ["#" * 20] * 11 + [
        "#######.##..#######.",
        "#..................#",
        "#..................#",
        "#..................#",
        "#..................#",
        "#..................#",
        "..............######",
    ],
    "rue": ["#" * 20] * 12 + [
        ".......#........###.",
        ".......#........###.",
        "................###.",
        "....................",
        "....................",
        "....................",
    ],
    "place": ["#" * 20] * 11 + [
        "pppppp#######.......",
        "pppp###########.....",
        "###############.....",
        "####.............#..",
        "....................",
        "....................",
        "....................",
    ],
    "eglise": ["#" * 20] * 11 + [
        "ppppppppppppppppp...",
        "ppppppppppppppppp...",
        "ppppppppppppppppp...",
        ".################...",
        "....................",
        "....................",
        "....................",
    ],
    "imperiale": ["#" * 20] * 12 + [
        "....................",
        "....................",
        "....................",
        "....................",
        "....................",
        "..............######",
    ],
    "quai": ["#" * 20] * 12 + [
        "..............######",
        ".........#....######",
        ".........#....######",
        "....................",
        "....................",
        "....................",
    ],
    "faubourg": ["#" * 20] * 12 + [
        "..............######",
        "..............######",
        "..............######",
        "....##############..",
        "....................",
        "....................",
    ],
    "faubourg2": ["#" * 20] * 12 + [
        "..............######",
        "..............######",
        "..............######",
        "..............######",
        "....................",
        "....................",
    ],
    "cour": ["#" * 20] * 10 + [
        "....................",
        ".............######.",
        ".######......######.",
        ".######.##..........",
        "....................",
        "....................",
        "....................",
        "....................",
    ],
    "allemagne": ["#" * 20] * 12 + [
        ".........#..........",
        ".........#..........",
        "....................",
        "....................",
        "....................",
        "....................",
    ],
    "bistro": ["#" * 20] * 10 + [
        "....................",
        "....................",
        ".#####..######.#####",
        ".#####..######.#####",
        "...................#",
        "...................#",
        "...................#",
        "..............######",
    ],
    "boulangerie": ["#" * 20] * 11 + [
        "....................",
        "..###...............",
        ".#####.........###..",
        ".#####.........###..",
        "...............###..",
        "....................",
        "....................",
    ],
    "depot": ["#" * 20] * 13 + [
        "..............######",
        "..............######",
        ".###########......#.",
        ".###########......#.",
        "....................",
    ],
}
for _k, _m in MASKS.items():
    assert len(_m) == 18 and all(len(r) == 20 for r in _m), _k

ALL = ["grenier", "rue", "place", "eglise", "eglise2", "imperiale", "quai",
       "faubourg", "faubourg2", "cour", "allemagne", "bistro", "depot", "boulangerie"]
