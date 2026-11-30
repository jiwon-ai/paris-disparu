#ifndef MENUS_H
#define MENUS_H
#include <gb/gb.h>
#include <stdint.h>

void lang_menu(void) BANKED;          /* English / French / Korean */
void intro(void) BANKED;              /* setting, goal, controls */
uint8_t continue_menu(void) BANKED;   /* 1 = continue the saved game */

#endif
