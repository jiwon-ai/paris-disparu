"""The route map shown in the notebook (Ep2): a schematic plan of the
procession of 11 January 1913, from Saint-Sulpice to La Villette.

Only what is sourced is named (docs/episode2-1913/RESEARCH.md, ART_SOURCES.md):
place Saint-Sulpice (start), the Seine, rue Saint-Martin (Meurisse 33455
caption), faubourg Saint-Martin (two horses added), rue d'Allemagne (the
destination plate), La Villette. Which bridge it crossed is not sourced, so
the crossing is drawn as a dotted line with no name. Distances and angles
are schematic, not to scale.

Drawn into the top 11 tile rows of the window (160x88); the rows under it
are the goal text. Labels are French place names, the same in every language.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes import Painter, convert, TEXT_PAL, LAMP_PAL  # noqa: E402
import scenes_1913 as T  # noqa: E402

PAPER = (28, 26, 20)
BLOCK = (23, 20, 14)
INK = (4, 4, 6)
RED = (24, 4, 5)
WATER = (14, 19, 24)
WATERD = (9, 13, 19)
GREEN = (16, 21, 12)

PALETTES = [
    [PAPER, BLOCK, INK, RED],      # 0 paper, blocks, ink, the route
    [PAPER, WATER, WATERD, INK],   # 1 the Seine
    [PAPER, GREEN, BLOCK, INK],    # 2 gardens
    LAMP_PAL,
    [PAPER, BLOCK, INK, RED],      # 4 (same as 0)
    TEXT_PAL,
    [PAPER, BLOCK, INK, RED],
    [PAPER, BLOCK, INK, RED],
]

# Where each room is on the plan (tile column, row of the marker), in the
# order of gen_assets.ROOMS.
SPOTS = {
    "saint-sulpice": (4, 9), "en-route": (6, 9), "quai": (9, 8),
    "faubourg": (11, 3), "allemagne": (15, 1), "depot": (18, 1),
}
ROOM_SPOT = {
    "grenier": "saint-sulpice", "rue": "saint-sulpice", "place": "saint-sulpice",
    "eglise": "saint-sulpice", "eglise2": "saint-sulpice", "imperiale": "en-route",
    "quai": "quai", "faubourg": "faubourg", "faubourg2": "faubourg", "cour": "faubourg",
    "allemagne": "allemagne", "bistro": "allemagne", "depot": "depot",
    "boulangerie": "allemagne",
}

ROWS = 11          # window rows 0-10; the goal text is under it

# The "you are here" mark: an 8x8 tile in palette 0 (0 paper, 2 ink, 3 red).
MARK = ["02222220", "22333322", "23333332", "23300332",
        "23300332", "23333332", "22333322", "02222220"]


def draw():
    p = Painter(PAPER)
    # city blocks: a loose grid, lighter where the route runs
    for y in range(4, 96, 12):
        for x in range(2, 160, 14):
            p.rect(x, y, x + 9, y + 7, BLOCK)
    # the Seine, west to east, with the Ile de la Cite
    for x in range(0, 160):
        yc = 66 - (x - 70) * (x - 70) // 400
        p.rect(x, yc, x, yc + 7, WATER)
        p.dot(x, yc, WATERD)
        p.dot(x, yc + 7, WATERD)
    p.ellipse(68, 63, 90, 68, WATERD)         # the Ile de la Cite
    p.ellipse(69, 64, 89, 67, PAPER)
    # gardens: the Luxembourg south of Saint-Sulpice
    p.rect(30, 82, 52, 87, GREEN)
    # the route (red): Saint-Sulpice -> the river (crossing not named,
    # dotted) -> rue Saint-Martin north -> faubourg Saint-Martin ->
    # rue d'Allemagne east -> La Villette
    ss, rv = (36, 76), (76, 70)
    p.line([ss, (56, 72)], RED, 2)
    for k in range(56, 82, 4):                # the crossing: dotted, no name
        p.rect(k, 70 - (k - 56) // 4, k + 1, 71 - (k - 56) // 4, RED)
    p.line([(82, 62), (84, 36)], RED, 2)      # rue Saint-Martin
    p.line([(84, 36), (96, 16)], RED, 2)      # faubourg Saint-Martin
    p.line([(96, 16), (150, 10)], RED, 2)     # rue d'Allemagne
    p.ellipse(33, 73, 39, 79, RED)            # start
    p.ellipse(147, 7, 153, 13, RED)           # end
    # labels (3x5 capitals, ink on a paper strip)
    T.sign_board(p, 2, 1, "PARIS 1913", bg=PAPER, fg=INK)
    lab = ((6, 81, "ST-SULPICE"), (110, 72, "SEINE"), (88, 46, "RUE ST-MARTIN"),
           (30, 24, "FBG ST-MARTIN"), (98, 1, "R. D'ALLEMAGNE"), (114, 17, "LA VILLETTE"))
    for x, y, text in lab:
        w = len(text) * 4 + 1
        p.rect(x - 1, y - 1, x + w - 1, y + 5, PAPER)
        T.sign_text(p, x, y, text, INK)
    return p.img


def build():
    img = draw()
    from PIL import Image
    full = Image.new("RGB", (160, 144), tuple(c * 8 for c in PAPER))
    full.paste(img.crop((0, 0, 160, 96)), (0, 0))
    tiles, tmap, amap, n = convert(full, PALETTES, limit=120, flips=True)
    tiles.append(list(MARK))
    return tiles, tmap[:20 * ROWS], amap[:20 * ROWS], PALETTES, len(tiles) - 1


if __name__ == "__main__":
    tiles, tmap, amap, pals, mark = build()
    print("map: %d tiles (mark = %d)" % (len(tiles), mark))
