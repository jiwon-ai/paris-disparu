# PARIS DISPARU 2: The Last Omnibus (Paris, 11 January 1913)

The second episode is a separate ROM, built from a copy of the Episode 1
engine in this folder, so that Episode 1 on `dev` stays untouched.

Saturday 11 January 1913: the last horse-drawn omnibus of Paris makes its
last run, Saint-Sulpice to La Villette, as a mock funeral. A young poet
follows it in five chapters (Saint-Sulpice, the upper deck and the Seine,
faubourg Saint-Martin, rue d'Allemagne, the La Villette depot), helps on
the way and picks one line for a poem at every stop. Funny or sad lines
decide one of three endings (they laugh, they weep, both). An epilogue shows
12 January 1913 and a teaser for Episode 3.

- Design: [docs/episode2-1913/DESIGN.md](../docs/episode2-1913/DESIGN.md)
- Sources and what is fiction: [docs/episode2-1913/RESEARCH.md](../docs/episode2-1913/RESEARCH.md)
- English, French and Korean (chosen after the title). A native speaker
  review of French and Korean is still advisable.

## Build and test

```sh
cd episode2
make assets   # text, maps, scenes, music -> src/*.c (python3 + Pillow)
make          # build/paris-disparu.gbc (GBDK-2020 4.3.0 in /opt/gbdk)
python3 tests/story_test.py build/paris-disparu.gbc [SHOT_DIR]      # attic to the teaser
LANG_IDX=1 python3 tests/story_test.py build/paris-disparu.gbc     # same in French (2 = Korean)
python3 web/pack.py EP1_WEB_ZIP build/paris-disparu-2-web.zip
```

`tests/story_test.py` plays the whole story in PyBoy: it talks to people,
plays every mini-game, walks the horses past the motor-cab and chooses the
poem lines, with 45 checks. It passes in all three languages. The other
tests in `tests/` are still Episode 1's and are not updated.

`make assets` also checks that every UI string fits the place where the game
prints it (`ROOM` in `tools/fr_gen.py`, used for English, French and, in
pixels, Korean).

## Contents

| Feature | State |
|---|---|
| 14 rooms with their own tile sets (attic to the depot) | done, all reached in the story test |
| Mini-games: Lili's cups, dressing the omnibus, the funeral polka (Chopin's march as a polka), catch your hat, stop thief, the order, the baker, the horses' lunch, plus walking two horses past a motor-cab. Rules card the first time; timing games play themselves once first. | done, all played in the story test |
| Poem: one line per chapter, the third line opened by a side goal (5 extras) | done |
| 10 secrets, 8 keepsakes, coins, a pickpocket encounter, a rank at the end | done |
| 12 new songs | done; the sound driver is Episode 1's |
| Save and quit (SELECT in the notebook), Continue on the title | done |
