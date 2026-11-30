#!/usr/bin/env python3
"""Episode 2 (1913) play-through in PyBoy: title, all five chapters, every
mini-game played with the joypad (the test reads where the sou is, which
flower Hesse calls, where the notes are...), the line choices, the poem and
the ending. The poet is moved between talks by writing his position (the
walking itself is checked separately in places_test.py), except for the
escort past the motor-cabs, which is walked.

Usage: python3 tests/story_test.py ROM [SCREENSHOT_DIR] [LINES]
LINES: five digits 1-3, the line chosen at each chapter end (default 12312).
"""
import io
import os
import re
import sys

from pyboy import PyBoy

ROM = sys.argv[1] if len(sys.argv) > 1 else "build/paris-disparu.gbc"
SHOTS = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != "-" else None
LINES = sys.argv[3] if len(sys.argv) > 3 else "12312"
LANG = int(os.environ.get("LANG_IDX", "0"))   # 0 English, 1 French, 2 Korean
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import font  # noqa: E402

FONT_BASE = 128
CHARS = list(font.GLYPHS.keys())
failures = []


def check(cond, msg):
    print(("  ok    " if cond else "  FAIL  ") + msg)
    if not cond:
        failures.append(msg)


sym = {}
for line in open(os.path.splitext(ROM)[0] + ".noi"):
    m = re.match(r"DEF (\S+) 0x([0-9A-Fa-f]+)", line)
    if m:
        sym[m.group(1)] = int(m.group(2), 16)
H = {}
for line in open(os.path.join(HERE, "..", "include", "assets.h")):
    m = re.match(r"#define (\w+) (\d+)", line.strip())
    if m:
        H[m.group(1)] = int(m.group(2))
G = {}
for line in open(os.path.join(HERE, "..", "include", "game.h")):
    m = re.match(r"#define (\w+)\s+(0x[0-9A-Fa-f]+|\d+)", line.strip())
    if m:
        G[m.group(1)] = int(m.group(2), 0)

pb = PyBoy(ROM, window="null", cgb=True, sound_emulated=False, ram_file=io.BytesIO(bytes(8192)))
mem = pb.memory
ST_WALK, ST_DIALOGUE, ST_NOTEBOOK, ST_POEM, ST_ENDING, ST_END, ST_GAME, ST_HOWTO, ST_EPILOGUE = range(9)


def s16(a):
    v = mem[a] | (mem[a + 1] << 8)
    return v - 0x10000 if v & 0x8000 else v


def u8(name):
    return mem[sym["_" + name]]


def state():
    return u8("state")


def room():
    return u8("cur_room")


def flags():
    a = sym["_game_flags"]
    return mem[a] | (mem[a + 1] << 8)


def has(f):
    return bool(flags() & G["F_" + f])


def player():
    a = sym["_player"]
    return s16(a), s16(a + 2)


def place(x, y, d):
    """Put the poet at (x, y) facing d (0 down, 1 up, 2 left, 3 right)."""
    a = sym["_player"]
    mem[a], mem[a + 1] = x & 0xFF, (x >> 8) & 0xFF
    mem[a + 2], mem[a + 3] = y & 0xFF, (y >> 8) & 0xFF
    mem[a + 4] = d
    tick(2)


def tick(n=1):
    pb.tick(n, True)


def tap(b, wait=8):
    pb.button_press(b)
    tick(2)
    pb.button_release(b)
    tick(wait)


def window_on():
    return bool(mem[0xFF40] & 0x20)


def wrow(r):
    base = 0x9C00 if mem[0xFF40] & 0x40 else 0x9800
    t = ""
    for x in range(20):
        i = mem[base + r * 32 + x] - FONT_BASE
        t += CHARS[i] if 0 <= i < len(CHARS) else "|"
    return t.strip("|").strip()


def screen_text():
    return " / ".join(wrow(r) for r in range(18) if wrow(r))


n_shot = [0]


def wtile(x, y):
    base = 0x9C00 if mem[0xFF40] & 0x40 else 0x9800
    return mem[base + y * 32 + x]


def full_box():         # a full-screen box: no bottom corner on the left border above row 17
    return all(wtile(0, y) != H["GLYPH_BOX_BL"] for y in range(1, 17)) and wtile(0, 0) == H["GLYPH_BOX_TL"]


def at_line_choice():   # any language: the selection arrow on the left border
    return full_box() and any(wtile(0, y) == H["GLYPH_ARROW_RIGHT"] for y in range(3, 15))


def at_route():         # any language: the route line of dots and pipes
    return full_box() and sum(wtile(2, y) == H["GLYPH_PIPE"] for y in range(3, 17)) >= 2


def shot(name):
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
        n_shot[0] += 1
        pb.screen.image.resize((480, 432)).save(os.path.join(SHOTS, "%02d_%s.png" % (n_shot[0], name)))


def name_of(dlg):
    return dlg


def read_dialogue(choice=0, shot_name=None, max_pages=40):
    """Page through the open dialogue (and the ones that follow it).
    choice: the option taken at every choice. Returns the text seen."""
    seen = []
    shot_done = False
    for _ in range(max_pages):
        tick(50)
        st = state()
        if st == ST_HOWTO:
            seen.append("<howto %s>" % wrow(3))
            shot("howto_" + wrow(3).replace(" ", "_")[:12])
            tap("a", 10)
            return seen
        if st != ST_DIALOGUE or at_line_choice() or at_route():
            return seen
        if shot_name and not shot_done:
            shot(shot_name)
            shot_done = True
        if any("▶" in wrow(r) for r in range(1, 5)):
            seen.append("<choice %d>" % choice)
            if choice:
                tap("right", 4)
            tap("a", 10)
            continue
        seen.append(wrow(1) + " " + wrow(3))
        tap("a", 4)
    return seen


def talk(x, y, choice=0, shot_name=None):
    """Stand above the NPC at (x, y), face down, press A, read it all."""
    place(x, y - 12, 0)
    tap("a", 4)
    return read_dialogue(choice, shot_name)


def look(tx, ty, d=1, choice=0, shot_name=None):
    """Stand below tile (tx, ty) facing up (d=1) and press A."""
    if d == 1:
        place(tx * 8 - 4, ty * 8 - 1, 1)
    tap("a", 4)
    return read_dialogue(choice, shot_name)


def wait_walk(limit=900):
    for _ in range(limit):
        if state() == ST_WALK:
            return True
        tick(1)
    return False


def close_caption():
    tick(4)
    if state() == ST_WALK and window_on():
        tap("b", 6)


# ------------------------------------------------------------ mini-games
def play_cups():
    for _ in range(1200):
        tick(1)
        if wrow(1).startswith("Which cup"):
            break
    tick(4)
    shot("game_cups")
    want = u8("cup_where")
    if want == 0:
        tap("left", 6)
    elif want == 2:
        tap("right", 6)
    tap("a", 10)


def play_garland(miss=0):
    for f in range(3000):
        tick(1)
        if f == 150:
            shot("game_garland")
        if state() != ST_GAME:
            return
        if u8("gl_timer") > 2 and u8("gl_timer") < 60:
            k = ["left", "up", "right"][u8("gl_want")]
            if miss:
                k = ["right", "left", "up"][u8("gl_want")]
            tap(k, 2)


def play_polka():
    a = sym["_pk_col"]
    for f in range(4000):
        tick(1)
        if f == 400:
            shot("game_polka")
        if state() != ST_GAME:
            return
        if any(mem[a + i] == 3 for i in range(3)):
            tap("a", 1)
            tick(3)


def play_chase():
    stuck = 0
    for f in range(40 * 60):
        if f == 60:
            shot("game_chase")
        if state() != ST_GAME:
            return
        tx, ty = s16(sym["_thief_x"]), s16(sym["_thief_y"])
        px, py = player()
        horiz = abs(tx - px) > abs(ty - py)
        if stuck > 2:                 # blocked (a lamp, the omnibus): go round
            horiz = not horiz
        if horiz:
            b = "right" if tx > px else "left"
        else:
            b = "down" if ty > py else "up"
        if stuck > 2 and not horiz and abs(ty - py) < 4:
            b = "down"
        pb.button_press(b)
        tick(3)
        pb.button_release(b)
        if os.environ.get("CHASE_LOG") and f % 20 == 0:
            print("chase", f, (px, py), (tx, ty), b, stuck)
        nx, ny = player()             # no progress on the pressed axis = blocked
        moved = (nx != px) if b in ("left", "right") else (ny != py)
        stuck = stuck + 1 if not moved else max(0, stuck - 1)
        if stuck > 8:                 # boxed in (a post and a person): back out
            back = {"left": "right", "right": "left", "up": "down", "down": "up"}
            for bb in (back[b], "left" if tx > px else "right"):
                pb.button_press(bb)
                tick(24)
                pb.button_release(bb)
            stuck = 0


def play_bakery():
    seq = [mem[sym["_order_seq"] + i] for i in range(4)]
    tick(30)
    for b in seq:
        tap("right" if b else "left", 10)
    shot("game_bakery")
    tick(100)


def play_feed():
    for i in range(8):
        tap("a", 20)
        if i == 3:
            shot("game_feed")
        tick(50)
    tick(200)


def play_order():
    tick(30)
    shot("game_order")
    tick(370)


def finish_game(kind):
    """After a rules card or a talk that starts a game, play it."""
    tick(20)
    if state() == ST_HOWTO:
        tap("a", 10)
    if state() != ST_GAME:
        print("  (no game for %s: state %d)" % (kind, state()))
        return False
    {"cups": play_cups, "garland": play_garland, "polka": play_polka, "chase": play_chase,
     "bakery": play_bakery, "feed": play_feed, "order": play_order}[kind]()
    return True


def choose_line(k):
    """The line-choice screen: Down k-1 times, A."""
    for _ in range(300):
        tick(1)
        if at_line_choice():
            break
    if not at_line_choice():
        print("  col0:", [wtile(0, y) for y in range(18)], "state", state())
    check(at_line_choice(), "line choice screen")
    shot("line_choice")
    for _ in range(k - 1):
        tap("down", 6)
    tap("a", 20)


def route():
    for _ in range(300):
        tick(1)
        if at_route():
            break
    check(at_route(), "route map")
    tick(30)
    shot("route")
    tap("a", 20)
    wait_walk()
    tick(60)


# ------------------------------------------------------------ boot
tick(240)
shot("title")
tap("start", 30)
check(wrow(5) == "LANGUAGE" or LANG, "language menu")
for _ in range(LANG):
    tap("down", 10)
tap("a", 30)
shot("intro")
for _ in range(12):             # intro pages (more pages in Korean)
    tick(20)
    if not full_box():
        break
    tap("a", 20)
wait_walk()
tick(60)
check(room() == H["ROOM_GRENIER"], "starts in the attic")
check(u8("money") == 2, "two sous")
shot("attic")
close_caption()

# chapter 0
print(read_dialogue() or "", end="")
talk(88, 94)                                  # the cat
look(13, 10)                                  # the desk
look(11, 10)                                  # secret: rain
check(mem[sym["_secret_flags"]] & 1, "secret: rain on the skylight")
place(72, 120, 0)
pb.button_press("down"); tick(40); pb.button_release("down"); tick(60)
check(room() == H["ROOM_RUE"], "down to the street")
shot("rue")
t = talk(44, 98, shot_name="pichon")
check(any("PICHON" in s for s in t) or LANG == 2, "Mme Pichon talks")   # Korean text is not in the 8x8 font
t = talk(96, 108, choice=0)                   # buy L'Auto
check(has("PAPER") and u8("money") == 1, "bought L'Auto (one sou)")
close_caption()
tick(10)
shot("rue_after_paper")
talk(118, 126)                                # the painter
place(150, 120, 3)
pb.button_press("right"); tick(30); pb.button_release("right"); tick(60)
check(room() == H["ROOM_PLACE"], "right: place Saint-Sulpice")
shot("place")
place(150, 120, 3)
pb.button_press("right"); tick(30); pb.button_release("right"); tick(60)
check(room() == H["ROOM_EGLISE"], "right: the omnibus")
shot("eglise")

# chapter 1
t = talk(140, 104, shot_name="hesse")
check(has("ASKED") and u8("chapter") == 1, "Hesse asks for flowers: chapter 1")
place(4, 128, 2)
pb.button_press("left"); tick(20); pb.button_release("left"); tick(60)
check(room() == H["ROOM_PLACE"], "back to the square")
talk(36, 106)                                 # mimosa
check(has("MIMOSA"), "mimosa")
close_caption()
talk(128, 100, choice=1)                      # "Large"
check(has("ROSES"), "roses")
close_caption()
talk(96, 124, choice=0)                       # Lili: cups
finish_game("cups")
read_dialogue()
check(has("VIOLETS"), "violets (cups won)")
close_caption()
talk(56, 128)                                 # the man with a pipe
check(u8("extra_flags") & G["X_PIPE"], "extra: the man with a pipe")
close_caption()
look(12, 12)                                  # secret: lions
place(150, 120, 3)
pb.button_press("right"); tick(30); pb.button_release("right"); tick(60)
t = talk(140, 104, choice=0)                  # Hesse: ready
finish_game("garland")
read_dialogue()
wait_walk()
tick(60)
check(has("DRESSED") and room() == H["ROOM_EGLISE2"], "garland: the omnibus is dressed")
shot("eglise2")
close_caption()
talk(124, 128)                                # the policeman in his cape
c = sym["_cameo_met"]
check(mem[c + 3] & 0x02, "talked to the policeman")
look(0, 15, d=1)
t = talk(140, 104, choice=0)                  # Go: noon bell
choose_line(int(LINES[0]))
route()
check(u8("chapter") == 2 and room() == H["ROOM_IMPERIALE"], "chapter 2 on the upper deck")
shot("imperiale")
close_caption()

# chapter 2
talk(140, 98)                                 # conductor: ticket
check(mem[sym["_album_flags"]] & 0x20, "album: ticket")
close_caption()
look(14, 11)                                  # wreath 2: ribbon
close_caption()
place(72, 130, 0)
pb.button_press("down"); tick(30); pb.button_release("down"); tick(40)
check(room() == H["ROOM_IMPERIALE"], "stairs closed before the song")
read_dialogue()
talk(40, 100, choice=0)
finish_game("polka")
t = read_dialogue()
check(has("SANG"), "polka sung")
place(72, 124, 0)
pb.button_press("down"); tick(40); pb.button_release("down"); tick(60)
check(room() == H["ROOM_QUAI"], "down to the quai")
shot("quai")
m0 = u8("money")
talk(52, 98, choice=0)                        # postcard
check(has("CARD") and u8("money") == m0 - 1, "postcard (one sou: %d -> %d)" % (m0, u8("money")))
close_caption()
tick(10)
shot("quai_after_postcard")
tap("start", 60)                              # notebook, then the map page
tap("right", 60)
mx, my = 9, 8                                 # map_art.SPOTS["quai"]
check(state() == ST_NOTEBOOK and wtile(mx, my) == H["MAP_MARK"], "map: you are at the river")
shot("map")
tap("start", 60)
check(state() == ST_WALK and not window_on(), "map closed")
shot("quai_after_map")
place(81, 116, 0)                             # the glint on the quai: a 1913 find
tick(20)
check(u8("find_flags") & 0x04, "1913 find: the transfer ticket")
shot("find_ticket")
close_caption()
tap("start", 60)                              # notebook: right x5 = the finds page
for _ in range(5):
    tap("right", 60)
shot("finds_page")
check(state() == ST_NOTEBOOK and window_on(), "finds page open")
tap("start", 60)
look(2, 11, choice=0)                         # parapet: the wind
finish_game("chase")
read_dialogue()
check(u8("extra_flags") & G["X_HAT"], "extra: caught the hat")
close_caption()
place(96, 100, 3)                             # the omnibus waits on the right
tap("a", 4)
read_dialogue(choice=0)
choose_line(int(LINES[1]))
route()
check(u8("chapter") == 3 and room() == H["ROOM_FAUBOURG"], "chapter 3, faubourg Saint-Martin")
shot("faubourg")
close_caption()

# chapter 3
talk(144, 112)
check(has("HORSES_ASK"), "Hesse needs horses")
place(10, 100, 1)
pb.button_press("up"); tick(30); pb.button_release("up"); tick(60)
check(room() == H["ROOM_COUR"], "through the gate: the yard")
shot("cour")
talk(76, 84)
check(has("LEADING"), "leading the horses")
for _ in range(60):
    tick(1)
place(72, 120, 0)
pb.button_press("down"); tick(60); pb.button_release("down"); tick(60)
check(room() == H["ROOM_FAUBOURG"], "back in the faubourg with the horses")
# walk: wait in the alcove, let a cab pass, then go along the road
place(8, 120, 0)
tick(10)
n_shot_cab = [0]
spooked = 0
for attempt in range(6):
    while u8("cab_on"):
        tick(1)
    tick(5)
    for _ in range(300):
        px, py = player()
        if py < 120:
            b = "down"
        else:
            b = "right"
        pb.button_press(b); tick(1); pb.button_release(b)
        if u8("cab_on") and abs(s16(sym["_cab_x"]) - player()[0]) < 60 and not n_shot_cab[0]:
            shot("escort_cab")
            n_shot_cab[0] = 1
        if state() != ST_WALK or room() != H["ROOM_FAUBOURG"]:
            break
    if room() == H["ROOM_FAUBOURG2"] or has("FOUR"):
        break
    if state() == ST_DIALOGUE:
        spooked += 1
        shot("spooked")
        read_dialogue()
        place(8, 120, 0)
check(has("FOUR"), "four horses (spooked %d times)" % spooked)
shot("faubourg2")
read_dialogue(choice=1)                       # Wait: look around first
wait_walk()
close_caption()
talk(144, 112, choice=0)                      # Board
choose_line(int(LINES[2]))
route()
check(u8("chapter") == 4 and room() == H["ROOM_ALLEMAGNE"], "chapter 4, rue d'Allemagne")
shot("allemagne")
close_caption()

# chapter 4
place(36, 100, 1)
pb.button_press("up"); tick(30); pb.button_release("up"); tick(60)
check(room() == H["ROOM_BISTRO"], "into the bistro")
shot("bistro")
talk(52, 80)
finish_game("order")
read_dialogue()
check(has("ORDER"), "the patron's order")
talk(124, 80)                                 # the man in velvet
check(u8("extra_flags") & G["X_VELVET"], "extra: the man in velvet")
close_caption()
place(72, 118, 0)
pb.button_press("down"); tick(40); pb.button_release("down"); tick(60)
check(room() == H["ROOM_ALLEMAGNE"], "out of the bistro")
place(114, 100, 1)
pb.button_press("up"); tick(30); pb.button_release("up"); tick(60)
check(room() == H["ROOM_BOULANGERIE"], "into the bakery")
shot("boulangerie")
look(3, 10)                                   # the shelves
talk(72, 88)
finish_game("bakery")
read_dialogue()
check(has("BREAD"), "croissants from the baker")
close_caption()
place(40, 112, 3)                             # open floor: walk, then run (hold B)
x0 = player()[0]
pb.button_press("right"); tick(10); pb.button_release("right"); tick(2)
walk = player()[0] - x0
place(40, 112, 3)
pb.button_press("b"); pb.button_press("right"); tick(10)
pb.button_release("right"); pb.button_release("b"); tick(2)
run = player()[0] - 40
check(walk > 0 and run > walk, "hold B runs (walk %d px, run %d px in 10 frames)" % (walk, run))
place(72, 124, 0)
pb.button_press("down"); tick(40); pb.button_release("down"); tick(60)
check(room() == H["ROOM_ALLEMAGNE"], "out of the bakery")
place(36, 100, 1)
pb.button_press("up"); tick(30); pb.button_release("up"); tick(60)
talk(100, 116, choice=0)
choose_line(int(LINES[3]))
route()
check(u8("chapter") == 5 and room() == H["ROOM_DEPOT"], "chapter 5, the depot")
shot("depot")
close_caption()

# chapter 5
talk(16, 134)                                 # columnist
check(u8("extra_flags") & G["X_COLUMN"], "extra: the columnist")
close_caption()
talk(104, 118, choice=0)
finish_game("feed")
read_dialogue()
check(has("FED"), "the horses' lunch")
choose_line(int(LINES[4]))
for _ in range(200):
    tick(1)
    if state() == ST_POEM:
        break
check(state() == ST_POEM, "the poem")
tick(30)
shot("poem")
print("  poem: " + screen_text())


def next_state():               # A until the screen changes (Korean boxes can have 2 pages)
    st = state()
    for _ in range(4):
        tap("a", 30)
        if state() != st:
            return


next_state()
check(state() == ST_ENDING, "ending")
shot("ending")
print("  ending: " + screen_text())
next_state()
check(state() == ST_EPILOGUE, "epilogue")
shot("epilogue")
next_state()
check(state() == ST_END, "end screen")
shot("end")
print("  end: " + screen_text())
tap("start", 30)
shot("teaser")

print("\n%d failure(s)" % len(failures))
sys.exit(1 if failures else 0)
