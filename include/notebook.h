#ifndef NOTEBOOK_H
#define NOTEBOOK_H

#include <gb/gb.h>   /* BANKED: notebook.c lives in ROM bank 7 */
#include <stdint.h>

/* Full-screen pages on the window layer. */
void notebook_show(void) BANKED;   /* START: goal, clues found, phone numbers known */
uint16_t ambience_play(uint8_t r) BANKED;   /* a room sound; frames to the next */
void coin_note(void) BANKED;
void rat_update(uint8_t walking) BANKED;
uint8_t frag_note(void) BANKED;
uint8_t poem_note(void) BANKED;    /* the poem just written: its page (1 = opened) */
uint8_t extra_note(void) BANKED;    /* side goal / secret note (1 = a secret) */    /* caption after a dialogue that gave a word; 1 if shown */
void bubble_update(uint8_t npc) BANKED;
extern uint8_t npc_tile[8];                /* VRAM bank-1 tile of each NPC of this room */
void pool_load(void) BANKED;               /* copy this room's bank-1 sprites into VRAM */    /* speech bubble over NPC npc (NO_BARK: none) */   /* the rat by the Bourse (OAM 18-19) */            /* caption: a coin picked up */
void day_start(void) BANKED;        /* ending: daybreak on the quai */
uint8_t day_update(uint8_t pressed) BANKED;   /* 1 when the player goes on */
void end_show(void) BANKED;        /* the mystery is solved */
void goal_print(uint8_t y) BANKED; /* current goal, two rows, in the open box */
void intro_show(uint8_t page) BANKED;
void env_load(uint8_t room) BANKED;   /* a room's scenery tiles into VRAM bank 1 */
void nb_open(void) BANKED;             /* START: the notebook's first page */
void nb_turn(uint8_t right) BANKED;    /* left/right: notebook, poem, extras, album, mysteries */
void secret_count(uint8_t y) BANKED;
uint8_t goal_arrow(uint8_t show) BANKED;   /* arrow towards a goal in another room; returns goal_npc() */   /* "nn/15" on a note's row */
void album_show(void) BANKED;   /* the vanished-Paris objects found */
uint16_t notebook_number(void) BANKED;  /* the next phone number known, cycling (0 if none) */
extern uint8_t notebook_exch;          /* ... and its exchange */
uint8_t goal_npc(void) BANKED;          /* NPC_* to talk to next, or 0xFF */
void howto_show(uint8_t ev) BANKED;     /* rules card before a mini-game (EV_*) */
void teaser_show(void) BANKED;  /* explanation after the title, pages 0-2 */

#define MENU_BACK 0xFF
uint8_t menu_pick(const uint8_t *title, const uint8_t *sub,
                  const uint8_t * const *opt, uint8_t n, uint8_t sel) BANKED;
/* "Continue to Episode 2": 4 bytes "EP2!" in cartridge RAM, after the save.
   The browser player (web/player.js) loads Episode 2 when it sees them. */
#define EP2_MARK_AT 0xA080
void ep2_show(void) BANKED;
void ep2_mark_clear(void) BANKED;
uint8_t nb_menu(void) BANKED;   /* SELECT in the notebook; 1 = save and quit */
void end_menu(void) BANKED;     /* after the teaser: Episode 2 or the title */

#endif
