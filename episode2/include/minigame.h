#ifndef MINIGAME_H
#define MINIGAME_H

#include <gb/gb.h>
#include <stdint.h>

#define MG_RUNNING 0
#define MG_SUCCESS 1
#define MG_FAIL    2

/* games.c: Lili's cups; the chase (the pickpocket, or the hat). */
void cups_start(void) BANKED;
uint8_t cups_update(void) BANKED;
uint8_t cups_answer(void) BANKED;
extern int16_t thief_x, thief_y;
extern uint8_t chase_hat;      /* set before chase_start: 1 = the hat */
void chase_start(void) BANKED;
uint8_t chase_update(void) BANKED;

/* games2.c: the garland, the polka, the bread order, the horses' lunch,
   and leading the two horses past the motor-cabs. */
void garland_start(void) BANKED;
uint8_t garland_update(void) BANKED;
void polka_start(void) BANKED;
uint8_t polka_update(void) BANKED;
void order_start(void) BANKED;      /* the patron shows it: always MG_SUCCESS */
uint8_t order_update(void) BANKED;
void bakery_start(void) BANKED;
uint8_t bakery_update(void) BANKED;
extern uint8_t order_seq[4];        /* 0 croissant, 1 brioche (for the tests) */
void feed_start(void) BANKED;
uint8_t feed_update(void) BANKED;

void escort_reset(void) BANKED;     /* the horses stand where the poet is */
void escort_hide(void) BANKED;
uint8_t escort_update(void) BANKED; /* 0, ESC_SPOOKED or ESC_DELIVERED */
#define ESC_SPOOKED   1
#define ESC_DELIVERED 2

#endif
