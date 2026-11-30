#ifndef NOTEBOOK_H
#define NOTEBOOK_H

#include <gb/gb.h>   /* BANKED: notebook.c lives in ROM bank 7 */
#include <stdint.h>

/* Full-screen pages on the window layer. */
void notebook_show(void) BANKED;   /* START: chapter, goal, quests, coins */
void nb_open(void) BANKED;             /* START: the notebook's first page */
void nb_turn(uint8_t right) BANKED;    /* left/right: notebook, poem, extras, album */
void extras_show(void) BANKED;
void album_show(void) BANKED;
void goal_print(uint8_t y) BANKED;     /* current goal, two rows, in the open box */
uint8_t goal_npc(void) BANKED;         /* NPC_* to talk to next, or 0xFF */
uint8_t howto_has(uint8_t ev) BANKED;  /* a rules card exists for EV_* */
void howto_show(uint8_t ev) BANKED;    /* rules card before a mini-game (EV_*) */

/* End of a chapter and the ending (blocking screens unless noted). */
void line_choose(uint8_t c) BANKED;    /* chapter c (1-5): choose its line */
void route_show(uint8_t c) BANKED;     /* the route map, the omnibus at stop c */
void chapter_caption(void) BANKED;     /* caption: chapter title and goal (not blocking) */
void poem_final(void) BANKED;          /* the finished poem (not blocking) */
void ending_show(void) BANKED;         /* the depot hears it: one of three endings */
void epilogue_show(void) BANKED;       /* Sunday 12 January 1913 */
void fact_show(void) BANKED;           /* the real horses' croissants, with the source */
void end_show(void) BANKED;            /* the score */
void teaser_show(void) BANKED;         /* the next episode */
void intro_show(uint8_t page) BANKED;  /* explanation after the title, pages 0-2 */

uint16_t ambience_play(uint8_t r) BANKED;   /* a room sound; frames to the next */
void coin_note(void) BANKED;           /* caption: a coin picked up */
void bubble_update(uint8_t npc) BANKED; /* speech bubble over NPC npc (NO_BARK: none) */
extern uint8_t npc_tile[8];            /* VRAM bank-1 tile of each NPC of this room */
uint8_t pool_tile(uint8_t f) BANKED;   /* VRAM bank-1 tile of sprite f, loaded if needed */
void pool_load(void) BANKED;           /* copy this room's bank-1 sprites into VRAM */

#define MENU_BACK 0xFF
uint8_t menu_pick(const uint8_t *title, const uint8_t *sub,
                  const uint8_t * const *opt, uint8_t n, uint8_t sel) BANKED;
uint8_t nb_menu(void) BANKED;   /* SELECT in the notebook; 1 = save and quit */

#endif
