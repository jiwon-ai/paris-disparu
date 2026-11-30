/* Start-up menus (language, continue, the short intro). In ROM bank 1
   with the text they show, to keep bank 0 free for the main loop. */
#pragma bank 1
#include <gb/gb.h>
#include <stdint.h>
#include "assets.h"
#include "dialogue.h"
#include "game.h"
#include "input.h"
#include "notebook.h"
#include "sound.h"
#include "ko.h"
#include "menus.h"

/* English, French or Korean, chosen once after the title. */
void lang_menu(void) BANKED {
    uint8_t sel = 0, i;
    box_open(SCREEN_H / 8);
    box_print(6, 5, txt_lang_title);
    box_print(7, 8, txt_lang_en);
    box_print(7, 10, txt_lang_fr);
    ko_draw_name(7, 12);
    box_print(6, 15, txt_lang_go);
    while (1) {
        for (i = 0; i < 3; i++) box_tile(5, 8 + i * 2, sel == i ? GLYPH_ARROW_RIGHT : GLYPH_SPACE);
        wait_vbl_done();
        input_update();
        if (joy_pressed & (J_DOWN | J_SELECT)) { sel = sel == 2 ? 0 : sel + 1; sound_blip(); }
        if (joy_pressed & J_UP) { sel = sel ? sel - 1 : 2; sound_blip(); }
        if (joy_pressed & (J_A | J_START)) break;
    }
    sound_confirm();
    lang = sel == 2;        /* Korean: its own text engine (src/ko.c) */
    lang_fr = sel == 1;
}

/* Setting, goal and controls on three short pages. A: next, B/START: skip. */
void intro(void) BANKED {
    uint8_t page = 0;
    intro_show(0);
    while (1) {
        wait_vbl_done();
        input_update();
        if (joy_pressed & (J_B | J_START)) break;
        if (joy_pressed & J_A) {
            sound_blip();
            if (box_has_next()) { box_more(); continue; }   /* Korean: rest of the page */
            if (++page == 3) break;
            intro_show(page);
        }
    }
    box_close();
}

/* Continue or new game, shown only when a save exists. 1 = continue. */
uint8_t continue_menu(void) BANKED {
    uint8_t sel = 0;
    box_open(SCREEN_H / 8);
    box_print(7, 7, txt_save_cont);
    box_print(7, 9, txt_save_new);
    box_print(6, 14, txt_lang_go);
    box_flush();
    while (1) {
        box_tile(5, 7, sel ? GLYPH_SPACE : GLYPH_ARROW_RIGHT);
        box_tile(5, 9, sel ? GLYPH_ARROW_RIGHT : GLYPH_SPACE);
        wait_vbl_done();
        input_update();
        if (joy_pressed & (J_UP | J_DOWN | J_SELECT)) {
            sel ^= 1;
            sound_blip();
        }
        if (joy_pressed & (J_A | J_START)) break;
    }
    sound_confirm();
    box_close();
    return sel == 0;
}

