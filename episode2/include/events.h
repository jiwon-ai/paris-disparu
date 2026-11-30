#ifndef EVENTS_H
#define EVENTS_H

#include <stdint.h>
#include <gb/gb.h>      /* BANKED: events.c lives in ROM bank EVENTS_BANK */

#define NO_CRATE 0xFF
extern uint8_t carrying;   /* kept for actor.c (half speed); always NO_CRATE */

/* Special results: start an interactive sequence instead of text. */
#define EV_END      0xFD   /* the last line, the poem, the ending */
#define EV_CHAPTER  0xFC   /* end of a chapter: a line for the poem, the route */
#define EV_CUPS     0xFB   /* Lili's cups, for the violets */
#define EV_CHASE    0xFA   /* catch the pickpocket */
#define EV_GARLAND  0xF9   /* hand Hesse the flowers he calls */
#define EV_POLKA    0xF8   /* sing the funeral polka */
#define EV_HAT      0xF7   /* catch the hat on the quai */
#define EV_FEED     0xF6   /* croissants for the horses */
#define EV_ORDER    0xF5   /* the patron shows the bread order */
#define EV_BAKERY   0xF4   /* repeat the order to the baker */
#define EV_FIRST    EV_BAKERY   /* lowest EV_*: dialogue ids stay below it */

#define EVENT_SAVE_SIZE 19
#define COIN_COUNT 5
#define FIND_COUNT 6             /* 1913 finds: small things that glint (spots after the coins) */
extern uint8_t coin_flags;
extern uint8_t find_flags;       /* bit i = find i picked up */
extern uint8_t last_find;        /* ITEM_* of the find just picked up, 0 = a coin */
uint8_t find_total(void) BANKED;
uint8_t coin_here(void) BANKED;
uint8_t coin_x(uint8_t i) BANKED;
uint8_t coin_y(uint8_t i) BANKED;
uint8_t coin_take(int16_t px, int16_t py) BANKED;
void event_pack(uint8_t *b) BANKED;
void event_unpack(const uint8_t *b) BANKED;
uint8_t event_talk(uint8_t npc) BANKED;
uint8_t event_bark(uint8_t npc) BANKED;
uint8_t event_examine(uint8_t id) BANKED;
uint8_t event_after(uint8_t dlg, uint8_t choice) BANKED;
uint8_t event_enter_room(uint8_t room) BANKED;   /* a random encounter (sets encounter) */
uint8_t event_game_result(uint8_t ev, uint8_t success) BANKED;
uint8_t event_room(uint8_t room) BANKED;         /* the room as it looks now (dressed bus, four horses) */
void event_chapter_start(void) BANKED;           /* next chapter: sets chapter_room/x/y */
uint8_t event_delivered(void) BANKED;            /* the horses reached the omnibus: dialogue */
extern uint8_t chapter_room, chapter_x, chapter_y;
extern uint8_t encounter;                        /* 0 none, 2 pickpocket (walking up) */

#endif
