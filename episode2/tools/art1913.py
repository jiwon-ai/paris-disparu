"""Episode 2 (11 January 1913) sprites. Imported at the end of art.py and
overrides its sprite lists. Original pixel art, 16x16, chibi proportions.

'.' transparent, '#' colour 1 (outline/dark), 'o' colour 2 (clothes),
's' colour 3 (skin or light). Clothes follow RESEARCH 7.4 (bowlers, caps,
big feathered hats, long coats; no trench coats). Real people appear only
as "motifs" (no names on screen) - see docs/episode2-1913/DESIGN.md 7.
"""

INK = (3, 3, 6)
SKIN = (28, 21, 16)
SPR_PALETTES = [
    [(0, 0, 0), INK, (6, 8, 15), SKIN],        # 0 the poet: navy coat
    [(0, 0, 0), INK, (14, 14, 16), SKIN],      # 1 grey suits and coats
    [(0, 0, 0), INK, (15, 4, 6), SKIN],        # 2 dark red (shawls, hats): muted like the photos
    [(0, 0, 0), INK, (28, 28, 27), SKIN],      # 3 white aprons
    [(0, 0, 0), INK, (17, 11, 6), SKIN],       # 4 brown coats
    [(0, 0, 0), INK, (5, 8, 16), SKIN],        # 5 dark blue smocks, uniforms
    [(0, 0, 0), INK, (18, 18, 19), (27, 27, 27)],   # 6 grey horses, the cat
    [(0, 0, 0), INK, (31, 26, 6), (25, 14, 5)],     # 7 mimosa, croissants, notes
]

# ------------------------------------------------------------- the poet
P_DOWN = [   # wide black hat, a floppy bow (lavalliere), long navy coat
    "....########....",
    "..############..",
    "...#ssssssss#...",
    "...#s#ssss#s#...",
    "...#ssssssss#...",
    "....#ssssss#....",
    ".....#s##s#.....",
    "....##o##o##....",
    "...#oo#oo#oo#...",
    "...#oooooooo#...",
    "...so#oooo#os...",
    "....#oooooo#....",
]
P_UP = [
    "....########....",
    "..############..",
    "...##########...",
    "...##########...",
    "...#.######.#...",
    "....########....",
    ".....######.....",
    "....#oooooo#....",
    "...#oooooooo#...",
    "...#oooooooo#...",
    "...so#oooo#os...",
    "....#oooooo#....",
]
P_SIDE = [
    ".....######.....",
    "...##########...",
    "....###sssss....",
    "....##ssss#s....",
    "....##ssssss....",
    ".....#ssss......",
    "......#s##......",
    ".....##o##......",
    "....#ooooo#.....",
    "....#o#ooo#.....",
    "....#os#oo#.....",
    ".....#oooo#.....",
]
LEGS_FRONT_STAND = [
    "....#oo##oo#....",
    ".....##..##.....",
    ".....##..##.....",
    "....###..###....",
]
LEGS_FRONT_STEP = [
    "....#oo##oo#....",
    ".....##..##.....",
    ".....##...##....",
    "....###...###...",
]
LEGS_SIDE_STAND = [
    ".....#oooo#.....",
    "......####......",
    "......#..#......",
    ".....##..##.....",
]
LEGS_SIDE_STEP = [
    ".....#oooo#.....",
    ".....##..##.....",
    "....##....##....",
    "...###....###...",
]


def mirror(rows):
    return [r[::-1] for r in rows]


def bob(rows):
    """Idle frame: the body one pixel lower (breathing)."""
    return ["................"] + rows[:-1]


# --------------------------------------------------- two-frame (VRAM bank 0)
DRIVER = [   # Louis Hesse, the driver: low light hat, moustache, a dark shoulder
    ".............#..",   # cape (pelerine) over the coat, the whip (11-1-13 photos)
    "......####..#...",
    ".....#oooo#.#...",
    "...#oooooooo##..",
    "....#ssssss#.#..",
    "....s#ss#ss..#..",
    "....##ssss##.#..",
    ".....#s##s#..#..",
    "..##########.#..",
    ".#####o#####s#..",
    "##############..",
    ".#oooooooooo#...",
    "..#oooooooo#....",
    "...#oooooo#.....",
    ".....##..##.....",
    "....###..###....",
]
DRIVER_1 = list(DRIVER)
DRIVER_1[0] = "................"
DRIVER_1[1] = "......####....##"
DRIVER_1[2] = ".....#oooo#.##.."
DRIVER_1[3] = "...#oooooooo#..."
DRIVER_1[4] = "....#ssssss##..."
DRIVER_1[5] = "....s#ss#ss.#..."
DRIVER_1[6] = "....##ssss##.#.."
DRIVER_1[7] = ".....#s##s#..#.."

SINGER = [   # a singing passenger: bowler, mouth open, an arm up
    "................",
    "......####......",
    ".....######.....",
    "....########....",
    "....#ssssss#....",
    "....s#ss#ss.....",
    ".....ss##ss.....",
    ".....#s##s#.....",
    "...#oooooooo#.s.",
    "..#oo#oooooo#o#.",
    "..so#oooooooo#..",
    "...#oooooooo#...",
    "...#oooooooo#...",
    "....#oooooo#....",
    ".....##..##.....",
    "....###..###....",
]
SINGER_1 = list(SINGER)
SINGER_1[6] = ".....ss#sss....."
SINGER_1[8] = "...#oooooooo#..."
SINGER_1[9] = "..#oo#oooooo#os."
SINGER_1[10] = "..so#oooooooo#.."

CONDUCTOR = [   # the conductor: kepi, ticket box on a strap, the punch
    "................",
    ".....######.....",
    "....#oooooo#....",
    "....########....",
    "....#ssssss#....",
    "....s#ss#ss.....",
    ".....ssssss.....",
    ".....#s##s#.....",
    "...#oooooooo#...",
    "..#oo#s#oooo#...",
    "..#o#ss#ooo#os..",
    "..s##ss#oooo#...",
    "...#oooooooo#...",
    "....#oooooo#....",
    ".....##..##.....",
    "....###..###....",
]

CRIER = [   # the paper boy: cap, a bundle of papers under the arm
    "................",
    "................",
    ".....######.....",
    "....#oooooo##...",
    "....#ssssss#....",
    "....s#ss#ss.....",
    ".....ss##ss.....",
    ".....#ssss#.....",
    "...#oooooo#ss...",
    "..#oooooo#ssss..",
    "..so#oooo#ssss..",
    "...#ooooo#ssss..",
    "...#oooooo####..",
    "....#oooooo#....",
    ".....##..##.....",
    "....###..###....",
]

HORSE_0 = [   # a grey horse led by the bridle (side view, facing right)
    "..........#.#...",
    ".........#o#o#..",
    "........#oooo#..",
    "........#o#ooo#.",
    ".......##oooooo#",
    "......#s#oo####.",
    ".....#ss#oo#....",
    ".###.#s#ooo#....",
    "#ooo##ooooo#....",
    "#oooooooooo#....",
    ".#oooooooo#.....",
    "..#o#..#o#......",
    "..#o#..#o#......",
    "..#o#..#o#......",
    "..#s#..#s#......",
    "..###..###......",
]
HORSE_1 = list(HORSE_0)
HORSE_1[11] = "..#o#...#o#....."
HORSE_1[12] = ".#o#.....#o#...."
HORSE_1[13] = ".#o#.....#o#...."
HORSE_1[14] = ".#s#.....#s#...."
HORSE_1[15] = ".###.....###...."
assert all(len(r) == 16 for r in HORSE_0 + HORSE_1)

CAT_SIT = ["................"] * 5 + [
    "..........#..#..",
    "..........####..",
    "..........#s#s..",
    ".........#####..",
    "...#.....####...",
    "..#.....#####...",
    "..#....######...",
    "...#..#######...",
    "....#########...",
    ".....##.##.##...",
    "................",
]
CAT_RUN = ["................"] * 6 + [
    "............#.#.",
    "............###.",
    "#...........#s#s",
    ".#..##########..",
    "..############..",
    "...##########...",
    "...#.#....#.#...",
    "..#...#..#...#..",
    "................",
    "................",
]

# --------------------------------------------------- one-frame (VRAM bank 1)
CONCIERGE = [   # Mme Pichon: hair in a bun, shawl, a broom
    "......###.......",
    ".....#####......",
    "....#######...#.",
    "....#ssssss#..#.",
    "....s#ss#ss...#.",
    ".....ssssss...#.",
    ".....#s##s#...#.",
    "...##oooooo##.#.",
    "..#oooooooooo##.",
    "..#o#oooooo#os#.",
    "..s#oooooooo#.#.",
    "...#oooooooo#.#.",
    "...#oooooooo#.#.",
    "..#oooooooooo###",
    "...##########.##",
    "....##....##....",
]
FLOWERS = [   # the flower seller: headscarf, shawl, a basket of mimosa
    "................",
    ".....######.....",
    "....#oooooo#....",
    "...#oo####oo#...",
    "...#o#ssss#o#...",
    "....#s#ss#s#....",
    ".....#ssss#.....",
    "....##oooo##....",
    "...#oooooooo#...",
    "..s#oooooooo#.##",
    "...#oooooooo#sss",
    "...#ooooooo#s#s#",
    "...#oooooooo####",
    "...##########...",
    "....##....##....",
    "...###....###...",
]
LADY = [   # a lady in a huge feathered hat, fur stole, a muff
    "..........s.....",
    ".........s......",
    "...########s....",
    ".############...",
    "..##oooooooo##..",
    ".....#ssss#.....",
    ".....s#ss#s.....",
    ".....#ssss#.....",
    "....########....",
    "...#oo####oo#...",
    "...#oo#ss#oo#...",
    "...#ooossooo#...",
    "...#oooooooo#...",
    "....#oooooo#....",
    ".....#oooo#.....",
    ".....##..##.....",
]
GIRL = [   # Lili, a little girl with a bonnet and a bunch of violets
    "................",
    "................",
    "................",
    ".....######.....",
    "....#oooooo#....",
    "....#ssssss#....",
    "....s#ss#ss.....",
    ".....ssssss.....",
    "......#ss#......",
    ".....#oooo#.....",
    "....#oooooo#.##.",
    "....so#oooo#s##.",
    "....#oooooo#....",
    ".....#oooo#.....",
    "......#..#......",
    ".....##..##.....",
]
POET2 = [   # the poet with the round face (motif): bowler, stout, a pipe
    "................",
    "......####......",
    ".....######.....",
    "...##########...",
    "...#ssssssss#...",
    "...s#sssss#s....",
    "...#ssssssss###.",
    "....#ss##sss.#..",
    "...#oooooooo#...",
    "..#oooooooooo#..",
    "..#ooooooooos#..",
    "..#oooooooooo#..",
    "..#oooooooooo#..",
    "...#oooooooo#...",
    "....##....##....",
    "...###....###...",
]
PAINTER = [   # the painter from boulevard Raspail (motif): black fringe, blue work jacket
    "................",
    "................",
    ".....######.....",
    "....########....",
    "....##ss#s##....",
    "....s#ss#ss.....",
    ".....ssssss.....",
    ".....#s##s#.....",
    "...#oooooooo#...",
    "..#oooooooooo#..",
    "..s#oooooooo#s..",
    "...#oooooooo#...",
    "....#oooooo#....",
    "....#oo##oo#....",
    ".....##..##.....",
    "....###..###....",
]
PASSENGER = [   # a stout gentleman in a top hat, on the deck
    ".....######.....",
    ".....######.....",
    ".....######.....",
    "...##########...",
    "....#ssssss#....",
    "....s#ss#ss.....",
    "....#ss##ss#....",
    "...#oooooooo#...",
    "..#oooooooooo#..",
    ".#oooooo#ooooo#.",
    ".#ooooo#s#oooo#.",
    ".s#oooooooooo#s.",
    "..#oooooooooo#..",
    "...#oooooooo#...",
    "....##....##....",
    "...###....###...",
]
BOOKSELLER = [   # the bookseller on the parapet: cap, muffler, a book
    "................",
    "................",
    ".....######.....",
    "....#oooooo##...",
    "....#ssssss#....",
    "....s#ss#ss.....",
    ".....ssssss.....",
    "....########....",
    "...#oooooooo#...",
    "..#oooooo####...",
    "..s#ooooo#ss#s..",
    "...#ooooo####...",
    "...#oooooooo#...",
    "....#oooooo#....",
    ".....##..##.....",
    "....###..###....",
]
POLICE = [   # a Paris policeman (agent): kepi, short cape (pelerine), white baton
    "................",
    ".....######.....",
    ".....#oooo#.....",
    "....########....",
    "....#ssssss#....",
    "....s#ss#ss.....",
    ".....ssssss.....",
    ".....#s##s#.....",
    "..##oooooooo##..",
    ".#oooooooooooo#.",
    ".#oooooooooooo#s",
    "..##oooooooo##s.",
    "....#oooooo#.s..",
    "....########....",
    ".....##..##.....",
    "....###..###....",
]
CARTER = [   # the carter: cap, a blue smock (blouse), a whip
    "..............#.",
    ".............#..",
    ".....######..#..",
    "....#oooooo##...",
    "....#ssssss#.#..",
    "....s#ss#ss..#..",
    ".....ssssss..#..",
    ".....#s##s#..#..",
    "...#oooooooo##..",
    "..#oooooooooos..",
    "..#oooooooooo#..",
    "..s#oooooooo#...",
    "...#oooooooo#...",
    "....########....",
    ".....##..##.....",
    "....###..###....",
]
TAXI = [   # a motor-cab driver: cap, goggles up, leather coat
    "................",
    "................",
    ".....######.....",
    "....#ssssss#....",
    "....##o##o##....",
    "....s#ss#ss.....",
    ".....ssssss.....",
    ".....#s##s#.....",
    "...#oooooooo#...",
    "..#oo#oooo#oo#..",
    "..s#oooooooo#s..",
    "...#oooooooo#...",
    "...#oooooooo#...",
    "....#oooooo#....",
    ".....##..##.....",
    "....###..###....",
]
PATRON = [   # the bistro owner: bald, a big moustache, a white apron
    "................",
    "................",
    "......####......",
    ".....#ssss#.....",
    "....#ssssss#....",
    "....s#ss#ss.....",
    "....########....",
    ".....#ssss#.....",
    "...##oooooo##...",
    "..#s#oooooo#s#..",
    "..#s#oooooo#s#..",
    "...##oooooo##...",
    "....#oooooo#....",
    "....#oooooo#....",
    ".....##..##.....",
    "....###..###....",
]
PIANIST = [   # the pianist (motif): bowler, goatee, pince-nez, an umbrella
    ".............#..",
    "......####..###.",
    ".....######..#..",
    "....########.#..",
    "....#ssssss#.#..",
    "....##s##s##.#..",
    ".....ssssss..#..",
    ".....#s##s#..#..",
    "......####...#..",
    "...#oooooooo##..",
    "..#oooooooooos..",
    "..s#oooooooo#...",
    "...#oooooooo#...",
    "....#oooooo#....",
    ".....##..##.....",
    "....###..###....",
]
BAKER = [   # the baker: white bonnet, white apron, a basket of bread
    "................",
    ".....######.....",
    "....#oooooo#....",
    "....#ssssss#....",
    "....s#ss#ss.....",
    ".....ssssss.....",
    ".....#s##s#.....",
    "....##oooo##....",
    "...#oooooooo#...",
    "..s#oooooooo####",
    "...#ooooooo#ssss",
    "...#oooooooo####",
    "...#oooooooo#...",
    "....#oooooo#....",
    ".....##..##.....",
    "....###..###....",
]
JOURNALIST = [   # the writer from the newspaper (motif): a cloud of curls, a little hat
    "................",
    ".....######.....",
    "...##oooooo##...",
    "..############..",
    "..##ssssssss##..",
    "..#ss#ssss#ss#..",
    "..##ssssssss##..",
    "...#.#s##s#.#...",
    "....#oooooo#....",
    "...#oooooooo#...",
    "...so#oooo#os...",
    "...#oooooooo#...",
    "...#oooooooo#...",
    "....#oooooo#....",
    ".....#oooo#.....",
    ".....##..##.....",
]
DOG = [   # a little street dog
    "................",
    "................",
    "................",
    "................",
    "................",
    "..........##....",
    ".........#oo#...",
    "#........#os#ss.",
    ".#.......#oooo#.",
    "..#######ooo##..",
    "..#ooooooooo#...",
    "..#ooooooooo#...",
    "...#ooooooo#....",
    "...#o#...#o#....",
    "...#o#...#o#....",
    "...##....##.....",
]
THIEF_0 = [   # a pickpocket in the crowd: cap pulled low, hands in pockets
    "................",
    "................",
    ".....######.....",
    "....########....",
    "....#s#ss#s#....",
    ".....ssssss.....",
    "......#ss#......",
    "....#oooooo#....",
    "...#oooooooo#...",
    "...#oo#oo#oo#...",
    "...#oooooooo#...",
    "....#oooooo#....",
    "....#oo##oo#....",
    ".....##..##.....",
    ".....##...##....",
    "....###...###...",
]
THIEF_1 = list(THIEF_0)
THIEF_1[13] = ".....##..##....."
THIEF_1[14] = "....##....##...."
THIEF_1[15] = "...###....###..."


def _sparkle():
    g = [["."] * 16 for _ in range(16)]
    for i in range(3, 13):
        g[8][i] = "s"
        g[i][8] = "s"
    for d in (4, 5, 11, 12):
        g[d][d] = "o"
        g[d][16 - d] = "o"
    g[8][8] = "#"
    return ["".join(r) for r in g]


SPARKLE = _sparkle()

NOTE = [   # a music note for the polka (palette 7)
    "................",
    "........###.....",
    "........#oo##...",
    "........#o#oo#..",
    "........#o#.##..",
    "........#o#.....",
    "........#o#.....",
    "........#o#.....",
    "........#o#.....",
    "....#####o#.....",
    "...#ooooo##.....",
    "...#ooooo#......",
    "....#####.......",
    "................",
    "................",
    "................",
]
CROISSANT = ["................"] * 4 + [   # a crescent, horns down
    "......####......",
    "....##oooo##....",
    "...#o#oooo#o#...",
    "..#oo#oooo#oo#..",
    ".#so#.####.#os#.",
    ".#s#........#s#.",
    "..#..........#..",
] + ["................"] * 5
BRIOCHE = ["................"] * 2 + [   # a brioche with its little head
    "......####......",
    ".....#oooo#.....",
    ".....#osoo#.....",
    "......####......",
    "....##oooo##....",
    "...#oooooooo#...",
    "..#oooooooooo#..",
    "..#s#s#s#s#s##..",
    "...#s#s#s#s#s#..",
    "....##########..",
] + ["................"] * 4
CARROT = ["................"] * 3 + [   # a carrot, leaves up (palette 7; '#' leaves)
    "..........#.#...",
    ".........#.#....",
    "........###.....",
    ".......#ss#.....",
    "......#sos#.....",
    ".....#sss#......",
    "....#sos#.......",
    "...#sss#........",
    "..#ss#..........",
    "..##............",
] + ["................"] * 3
SUGAR = ["................"] * 5 + [   # two sugar lumps (palette 3, white)
    "....######......",
    "...#oooo##......",
    "...#oooo#o######",
    "...#oooo##ooooo#",
    "...######ooooo##",
    ".........#ooooo#",
    ".........#######",
] + ["................"] * 4
HAT = [   # the poet's hat, blown off (palette 0)
    "................",
    "................",
    "................",
    "................",
    "................",
    ".....######.....",
    "....########....",
    "....########....",
    "..############..",
    ".##############.",
    "..############..",
    "................",
    "................",
    "................",
    "................",
    "................",
]

# A motor-cab of 1913 (32x16, driving left): a long bonnet, the driver in
# the open front seat, a closed cab body behind, big spoked wheels.
CAB = [
    "................................",
    ".............###############....",
    ".............#ooooooooooooo#....",
    ".............#o#....##....o#....",
    "..........##.#o#....##....o#....",
    ".........#ss##o#....##....o#....",
    ".........#ss#.#o###########o#...",
    "...######.##..#oooooooooooo#....",
    "..#oooooo#####ooooooooooooo#....",
    ".#ss#ooooooooooooooooooooooo#...",
    "#ssoooooooooooooooooooooooooo#..",
    "#oooooo###oooooooooooo###oooo#..",
    ".#ooo##sss##oooooooo##sss##o#...",
    "..###.#s#s#.########.#s#s#.#....",
    "......#sss#..........#sss#......",
    ".......###............###.......",
]
assert all(len(r) == 32 for r in CAB) and len(CAB) == 16
CAB_F = [r[:16] for r in CAB]
CAB_B = [r[16:] for r in CAB]

SPRITE_FRAMES = [
    ("PLAYER_DOWN_0", P_DOWN + LEGS_FRONT_STAND),
    ("PLAYER_DOWN_1", P_DOWN + LEGS_FRONT_STEP),
    ("PLAYER_DOWN_2", P_DOWN + mirror(LEGS_FRONT_STEP)),
    ("PLAYER_UP_0", P_UP + LEGS_FRONT_STAND),
    ("PLAYER_UP_1", P_UP + LEGS_FRONT_STEP),
    ("PLAYER_UP_2", P_UP + mirror(LEGS_FRONT_STEP)),
    ("PLAYER_SIDE_0", P_SIDE + LEGS_SIDE_STAND),
    ("PLAYER_SIDE_1", P_SIDE + LEGS_SIDE_STEP),
    ("PLAYER_SIDE_2", P_SIDE + LEGS_SIDE_STEP),
    ("DRIVER_0", DRIVER),
    ("DRIVER_1", DRIVER_1),
    ("SINGER_0", SINGER),
    ("SINGER_1", SINGER_1),
    ("CONDUCTOR_0", CONDUCTOR),
    ("CONDUCTOR_1", bob(CONDUCTOR)),
    ("CRIER_0", CRIER),
    ("CRIER_1", bob(CRIER)),
    ("HORSE_0", HORSE_0),
    ("HORSE_1", HORSE_1),
    ("CAT_SIT", CAT_SIT),
    ("CAT_RUN", CAT_RUN),
    ("NOTE", NOTE),
    ("CROISSANT", CROISSANT),
    ("BRIOCHE", BRIOCHE),
    ("CARROT", CARROT),
    ("SUGAR", SUGAR),
    ("HAT", HAT),
    ("CAB_F", CAB_F),
    ("CAB_B", CAB_B),
]


BANK1_SPRITES = []
BANK1_LOW_SPRITES = [      # the first LOW_FIXED (3) stay loaded; the rest are
    ("THIEF_0", THIEF_0),  # copied per room into a pool (pool_load, notebook.c)
    ("THIEF_1", THIEF_1),
    ("SPARKLE", SPARKLE),
    ("CONCIERGE", CONCIERGE), ("FLOWERS", FLOWERS), ("LADY", LADY), ("GIRL", GIRL),
    ("POET2", POET2), ("PAINTER", PAINTER), ("PASSENGER", PASSENGER),
    ("BOOKSELLER", BOOKSELLER), ("CARTER", CARTER), ("TAXI", TAXI),
    ("PATRON", PATRON), ("PIANIST", PIANIST), ("BAKER", BAKER),
    ("JOURNALIST", JOURNALIST), ("DOG", DOG), ("POLICE", POLICE),
]
