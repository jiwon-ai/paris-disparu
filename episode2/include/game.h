#ifndef GAME_H
#define GAME_H

#include <stdint.h>
#include <gb/gb.h>

/* Screen and sprite geometry */
#define SCREEN_W 160
#define SCREEN_H 144
#define ACTOR_WIDTH 16
#define ACTOR_HEIGHT 16

/* Facing directions */
#define DIR_DOWN  0
#define DIR_UP    1
#define DIR_LEFT  2
#define DIR_RIGHT 3

/* Characters (Episode 2, Saturday 11 January 1913). Ids below 32 may use
   cameo_met (talked to once). */
#define NPC_PICHON      0   /* the concierge, at the house door */
#define NPC_CRIER       1   /* the paper boy: L'Auto */
#define NPC_PAINTER     2   /* the painter from boulevard Raspail (motif) */
#define NPC_FLOWERS     3   /* the flower seller: mimosa */
#define NPC_LADY        4   /* the lady in the huge hat: roses */
#define NPC_LILI        5   /* the little girl: violets */
#define NPC_PIPE        6   /* the man with a pipe (poet motif) */
#define NPC_HESSE       7   /* Louis Hesse, the driver */
#define NPC_AUTO        8   /* the man from L'Auto, who organises it all */
#define NPC_CONDUCTOR   9
#define NPC_SINGER      10  /* the chorus on the upper deck */
#define NPC_FATMAN      11  /* the gentleman in the top hat, upper deck */
#define NPC_BOOKS       12  /* the bookseller on the parapet */
#define NPC_CARTER      13  /* the carter with the spare horses */
#define NPC_CABBIE      14  /* the motor-cab driver who laughs at horses */
#define NPC_PATRON      15  /* the bistro owner */
#define NPC_VELVET      16  /* the man in velvet at the piano (motif) */
#define NPC_BAKER       17
#define NPC_COLUMNIST   18  /* the writer from the newspaper (motif) */
#define NPC_CAT         19  /* the poet's cat */
#define NPC_DOG         20
#define NPC_HORSES      21  /* (hotspot) the grey horses */
#define NPC_HORSE_A     22  /* the two horses being led (walk behind) */
#define NPC_HORSE_B     23
#define NPC_TRAMP       24  /* random encounter (unused) */
#define NPC_POLICE      25  /* a policeman in kepi and cape (Rol photos, 11-1-13) */

/* Chapters: 0 the attic and the street, 1 Saint-Sulpice, 2 the upper deck
   and the river, 3 faubourg Saint-Martin, 4 rue d'Allemagne, 5 the depot. */
#define CHAPTER_COUNT 6
extern uint8_t chapter;

/* Story flags (game_flags) */
#define F_MIMOSA      0x0001   /* got the mimosa */
#define F_ROSES       0x0002   /* got the roses */
#define F_VIOLETS     0x0004   /* got the violets */
#define F_ASKED       0x0008   /* Hesse asked for flowers */
#define F_DRESSED     0x0010   /* the omnibus is dressed (eglise2) */
#define F_SANG        0x0020   /* sang the polka on the deck */
#define F_HORSES_ASK  0x0040   /* Hesse needs two more horses */
#define F_LEADING     0x0080   /* leading the two horses */
#define F_FOUR        0x0100   /* four horses: faubourg2 */
#define F_ORDER       0x0200   /* the patron gave the bread order */
#define F_BREAD       0x0400   /* the baker filled it */
#define F_FED         0x0800   /* the horses had their croissants */
#define F_LINE        0x1000   /* this chapter's poem line is chosen */
#define F_HAT         0x2000   /* the hat flew off at the river (game offered) */
#define F_PAPER       0x4000   /* bought L'Auto */
#define F_CARD        0x8000   /* bought the postcard */
extern uint16_t game_flags;

/* Side goals (extra_flags): each opens the third line of a stanza. */
#define X_PIPE      0x01   /* ch1: listened to the man with a pipe */
#define X_HAT       0x02   /* ch2: caught the hat by the river */
#define X_THIEF     0x04   /* ch3: caught the pickpocket */
#define X_VELVET    0x08   /* ch4: listened to the man in velvet */
#define X_COLUMN    0x10   /* ch5: spoke to the columnist */
#define X_COUNT     5
#define X_ALL       0x1F
extern uint8_t extra_flags;
extern uint32_t cameo_met;   /* bit k: NPC k talked to once */
extern uint8_t new_extra;
uint8_t extra_total(void) BANKED;

#define SECRET_COUNT 10
extern uint16_t secret_flags;
extern uint8_t new_secret;
uint8_t secret_total(void) BANKED;

/* Coins (sous) in the poet's pocket. */
#define MONEY_MAX 9
extern uint8_t money;
extern uint8_t new_money;      /* +1 just earned: show it */

/* Album: bit i = found (see notebook.c). Order = ITEM_* order. */
#define ALBUM_COUNT 8
#define AL_PAPER     0x01
#define AL_MIMOSA    0x02
#define AL_ROSE      0x04
#define AL_VIOLETS   0x08
#define AL_RIBBON    0x10
#define AL_TICKET    0x20
#define AL_POSTCARD  0x40
#define AL_HORSESHOE 0x80
extern uint8_t album_flags;
extern uint8_t new_album;
uint8_t album_total(void) BANKED;

/* The poem: one line per chapter 1-5, chosen from three (the third needs
   that chapter's side goal). poem_pick[c] = 0 none, 1-3 the line. */
#define STANZAS 5
extern uint8_t poem_pick[STANZAS];
int8_t poem_tone(void) BANKED;   /* >0 laughter, <0 tears */
extern uint8_t new_chapter;      /* 1: a chapter just ended (choose a line) */

/* Quests shown in the notebook: one per chapter. */
#define QUEST_COUNT 6
uint8_t quest_done(uint8_t q) BANKED;

/* Route of the procession (the map between chapters). */
#define STOP_SULPICE  0
#define STOP_SEINE    1
#define STOP_FAUBOURG 2
#define STOP_ALLEMAGNE 3
#define STOP_VILLETTE 4
#define STOP_COUNT    5

#endif
