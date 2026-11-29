#!/usr/bin/env python3
"""Original music for PARIS DISPARU (composed for this game, 2026-11-24).

Writes src/music_data.c (ROM bank MUSIC_BANK) and include/music_songs.h.

Each song is a melody (wave channel 3) over an accompaniment (pulse
channel 1) generated from a chord list:
  waltz (3/4, 6 eighths a bar): bass, chord, chord  - the musette "oom-pah-pah"
  polka (2/4, 4 eighths a bar): bass, chord, fifth, chord
Melody tokens: NOTE:EIGHTHS, e.g. "A5:2", "C#6:1", "r:2" (rest).

Stream format (per channel): pairs (note, length in steps); note 0 = rest,
1..72 = C2..B7 (index into music_freq); 0xFF = loop to the start.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def note(tok):
    """'C#5' -> index 1..72 (C2 = 1)."""
    n = NAMES[tok[0]]
    rest = tok[1:]
    while rest and rest[0] in "#b":
        n += 1 if rest[0] == "#" else -1
        rest = rest[1:]
    octave = int(rest)
    idx = (octave - 2) * 12 + n + 1
    assert 1 <= idx <= 72, tok
    return idx


CHORDS = {   # root, third, fifth (pitch classes as note names, octave added below)
    "C": ("C", "E", "G"), "Dm": ("D", "F", "A"), "D": ("D", "F#", "A"),
    "E7": ("E", "G#", "D"), "Em": ("E", "G", "B"), "F": ("F", "A", "C"),
    "G": ("G", "B", "D"), "Am": ("A", "C", "E"), "A": ("A", "C#", "E"),
    "Bb": ("Bb", "D", "F"), "Gm": ("G", "Bb", "D"), "C7": ("C", "E", "Bb"),
    "B": ("B", "D#", "F#"),
    "Bbm": ("Bb", "Db", "F"), "F7": ("F", "A", "Eb"), "Db": ("Db", "F", "Ab"),
    "Ebm": ("Eb", "Gb", "Bb"), "G7": ("G", "B", "F"), "D7": ("D", "F#", "C"),
    "A7": ("A", "C#", "G"), "Bm": ("B", "D", "F#"),
}


def accomp(chords, style, bass_oct=3):
    out = []
    for c in chords:
        r, t, f = CHORDS[c]
        lo = note(r + str(bass_oct))
        mid_t = note(t + str(bass_oct + 1))
        mid_f = note(f + str(bass_oct + 1))
        if style == "waltz":
            out += [(lo, 2), (mid_t, 2), (mid_f, 2)]
        else:
            lo_f = note(f + str(bass_oct))
            out += [(lo, 1), (mid_t, 1), (lo_f, 1), (mid_f, 1)]
    return out


def melody(text, bar):
    out, total = [], 0
    for tok in text.split():
        n, d = tok.split(":")
        d = int(d)
        out.append((0 if n == "r" else note(n), d))
        total += d
    assert total % bar == 0, (text[:30], total, bar)
    return out, total // bar


# name, frames per eighth, style, chords, melody (bars separated by |)
SONGS = [
    ("TITLE", 8, "waltz",
     "Am Am Dm Dm E7 E7 Am Am F F Dm Dm Am E7 Am Am",
     "E5:2 A5:2 C6:2 | B5:4 A5:2 | F5:2 A5:2 D6:2 | C6:4 B5:2 |"
     "G#5:2 B5:2 E6:2 | D6:3 C6:1 B5:2 | C6:2 A5:2 E5:2 | A5:6 |"
     "A5:2 C6:2 F6:2 | E6:4 C6:2 | D6:2 F5:2 A5:2 | C6:4 A5:2 |"
     "E5:2 A5:2 C6:2 | B5:2 G#5:2 E5:2 | A5:6 | A4:2 C5:2 E5:2"),
    # the attic: slow, sparse, rain on the skylight
    ("ATTIC", 14, "waltz",
     "D Bm G A D Bm Em A",
     "F#5:6 | D5:4 E5:2 | B4:6 | A4:4 r:2 |"
     "F#5:4 A5:2 | B5:4 F#5:2 | G5:2 E5:2 B4:2 | C#5:6"),
    # the street on a Saturday morning
    ("STREET", 9, "waltz",
     "C C G G7 G7 G7 C C F F C A7 Dm G7 C C",
     "G5:2 E5:2 C5:2 | E5:3 D5:1 C5:2 | B4:2 D5:2 G5:2 | F5:6 |"
     "F5:2 D5:2 B4:2 | D5:3 C5:1 B4:2 | C5:2 E5:2 G5:2 | C6:6 |"
     "A5:2 C6:2 A5:2 | F5:3 E5:1 F5:2 | G5:2 E5:2 C5:2 | C#5:2 E5:2 A5:2 |"
     "F5:2 A5:2 D6:2 | B5:3 A5:1 G5:2 | C6:2 G5:2 E5:2 | C5:6"),
    # before Saint-Sulpice: stately, like a hymn
    ("CHURCH", 12, "waltz",
     "G C G D G C D G",
     "B5:4 A5:2 | G5:4 E5:2 | D5:6 | F#5:4 A5:2 |"
     "G5:2 B5:2 D6:2 | E6:4 C6:2 | A5:2 F#5:2 A5:2 | G5:6"),
    # the funeral march sung as a polka (Chopin's march, public domain,
    # bars 1-8; the rest is original)
    ("POLKA", 6, "polka",
     "Bbm Bbm F7 Bbm Bbm Bbm F7 Bbm Bbm Bbm Ebm F7 Db F7 Bbm Bbm",
     "Bb4:2 Bb4:1 Bb4:1 | Bb4:2 Db5:1 C5:1 | C5:1 Bb4:1 Bb4:1 A4:1 | Bb4:4 |"
     "Bb4:2 Bb4:1 Bb4:1 | Bb4:2 Db5:1 C5:1 | C5:1 Bb4:1 Bb4:1 A4:1 | Bb4:2 r:2 |"
     "F5:1 Eb5:1 Db5:1 C5:1 | Db5:2 Bb4:2 | Eb5:1 Db5:1 C5:1 Bb4:1 | C5:2 F4:2 |"
     "Db5:1 F5:1 Ab5:1 F5:1 | Eb5:1 C5:1 A4:1 C5:1 | Bb4:1 Db5:1 F5:1 Db5:1 | Bb4:2 r:2"),
    # up on the deck, rolling
    ("RIDE", 8, "waltz",
     "D D A A A7 A7 D D G G D D A7 A7 D D",
     "A5:2 F#5:2 D5:2 | F#5:2 A5:2 D6:2 | C#6:3 B5:1 A5:2 | E5:6 |"
     "G5:2 E5:2 C#5:2 | E5:2 G5:2 A5:2 | F#5:2 A5:2 D6:2 | A5:6 |"
     "B5:2 D6:2 B5:2 | G5:3 F#5:1 G5:2 | A5:2 F#5:2 D5:2 | A5:6 |"
     "G5:2 E5:2 C#5:2 | E5:3 G5:1 B5:2 | D6:2 A5:2 F#5:2 | D5:6"),
    ("RIVER", 12, "waltz",
     "Dm Bb Gm A Dm Bb Gm A",
     "A5:6 | F5:4 D5:2 | G5:4 Bb5:2 | A5:6 |"
     "D6:4 C6:2 | Bb5:4 F5:2 | G5:2 Bb5:2 D6:2 | C#6:6"),
    # faubourg Saint-Martin: horses at a trot
    ("GALLOP", 5, "polka",
     "G G D7 D7 D7 D7 G G C C G G D7 D7 G G",
     "D5:1 G5:1 B5:1 G5:1 | D5:1 G5:1 B5:2 | C6:1 A5:1 F#5:1 A5:1 | D5:2 r:2 |"
     "C5:1 F#5:1 A5:1 F#5:1 | C5:1 F#5:1 A5:2 | B5:1 G5:1 D5:1 G5:1 | B5:2 r:2 |"
     "E5:1 G5:1 C6:1 G5:1 | E6:2 C6:2 | D6:1 B5:1 G5:1 B5:1 | D6:2 G5:2 |"
     "F#5:1 A5:1 C6:1 A5:1 | F#5:1 E5:1 D5:2 | G5:1 B5:1 D6:1 B5:1 | G5:2 r:2"),
    ("CAFE", 8, "waltz",
     "F F C7 C7 C7 C7 F F Bb Bb F F C7 C7 F F",
     "C5:2 F5:2 A5:2 | C6:3 A5:1 F5:2 | G5:2 Bb5:2 E5:2 | G5:6 |"
     "E5:2 G5:2 Bb5:2 | D6:3 C6:1 Bb5:2 | A5:2 C6:2 F5:2 | F5:6 |"
     "D6:2 Bb5:2 F5:2 | D6:4 C6:2 | C6:2 A5:2 F5:2 | A5:4 G5:2 |"
     "Bb5:2 G5:2 E5:2 | G5:2 Bb5:2 C6:2 | A5:2 G5:2 E5:2 | F5:6"),
    # the depot: home, warm and a little sad
    ("DEPOT", 10, "waltz",
     "F Dm Bb C7 F Dm Gm C7 F F7 Bb Bbm F C7 F F",
     "A5:4 C6:2 | D6:4 A5:2 | Bb5:2 D6:2 F6:2 | E6:6 |"
     "F6:2 C6:2 A5:2 | D6:4 F5:2 | G5:2 Bb5:2 D6:2 | C6:6 |"
     "A5:2 C6:2 F6:2 | Eb6:4 C6:2 | D6:2 Bb5:2 F5:2 | Db6:4 Bb5:2 |"
     "C6:2 A5:2 F5:2 | G5:2 Bb5:2 E5:2 | F5:6 | F5:4 r:2"),
    # the poem
    ("FINAL", 11, "waltz",
     "Am F C G Am F G C",
     "E5:4 A5:2 | C6:4 A5:2 | G5:2 E5:2 C5:2 | D5:6 |"
     "E5:2 A5:2 C6:2 | F6:4 E6:2 | D6:2 B5:2 G5:2 | C6:6"),
    ("GAME", 5, "polka",
     "C C G G F G C C",
     "C5:1 E5:1 G5:1 E5:1 | C6:2 G5:2 | B4:1 D5:1 G5:1 D5:1 | B5:2 G5:2 |"
     "A5:1 C6:1 A5:1 F5:1 | G5:1 B5:1 D6:1 B5:1 | C6:1 G5:1 E5:1 G5:1 | C6:2 r:2"),
]


def stream(pairs):
    b = []
    for n, d in pairs:
        assert 1 <= d <= 255
        b += [n, d]
    return b + [0xFF]


def main():
    c = ['/* Generated by tools/music.py - do not edit by hand. Original music. */',
         '#pragma bank 4   /* MUSIC_BANK */',
         '#include "music.h"', '']
    table = []
    h = ['/* Generated by tools/music.py - do not edit by hand. */',
         '#ifndef MUSIC_SONGS_H', '#define MUSIC_SONGS_H', '']
    for i, (name, tempo, style, chords, mel) in enumerate(SONGS):
        bar = 6 if style == "waltz" else 4
        ch = chords.split()
        m, bars = melody(mel.replace("|", " "), bar)
        assert bars == len(ch), (name, bars, len(ch))
        a = accomp(ch, style)
        for tag, data in (("mel", stream(m)), ("acc", stream(a))):
            c.append("static const uint8_t %s_%s[] = {%s};" % (name.lower(), tag, ",".join(str(x) for x in data)))
        table.append("    { %d, %s_mel, %s_acc }," % (tempo, name.lower(), name.lower()))
        h.append("#define SONG_%s %d" % (name, i + 1))
    c.append("")
    c.append("const song_t music_songs[%d] = {" % len(SONGS))
    c += table
    c.append("};")
    # Pulse register value x for each note: f = 131072 / (2048 - x).
    freqs = []
    for i in range(1, 73):
        hz = 440.0 * 2 ** ((i - 1 + 24 - 57) / 12.0)     # index 1 = C2
        freqs.append(max(0, min(2047, round(2048 - 131072 / hz))))
    c.append("const uint16_t music_freq[72] = {%s};" % ",".join(str(x) for x in freqs))
    h += ["#define SONG_COUNT %d" % len(SONGS), "", "#endif", ""]
    open(os.path.join(ROOT, "src", "music_data.c"), "w").write("\n".join(c) + "\n")
    open(os.path.join(ROOT, "include", "music_songs.h"), "w").write("\n".join(h))
    print("music: %d songs" % len(SONGS))


if __name__ == "__main__":
    sys.exit(main())
