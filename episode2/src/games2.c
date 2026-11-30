/* Episode 2 mini-games: the garland (hand Hesse the flower he calls), the
   funeral polka (keep the beat), the bread order (the patron shows it, the
   baker wants it back), the horses' lunch (throw carrots and sugar), and leading
   two horses past the motor-cabs. Each *_update returns MG_RUNNING until
   MG_SUCCESS / MG_FAIL; every retry is a little easier. */
#pragma bank 24
#include <gb/gb.h>
#include "actor.h"
#include "assets.h"
#include "dialogue.h"
#include "game.h"
#include "input.h"
#include "items.h"
#include "minigame.h"
#include "notebook.h"
#include "sound.h"
#include "world.h"

static uint8_t seed2;
static uint8_t rnd2(void) {
    seed2 = (seed2 >> 1) ^ (-(seed2 & 1) & 0xB8);
    return seed2 ^ DIV_REG;
}

#define G_SPACE GLYPH_SPACE

static void digits2(uint8_t x, uint8_t y, uint8_t n) {
    box_tile(x, y, (uint8_t)(GLYPH_DIGIT0 + n / 10));
    box_tile(x + 1, y, (uint8_t)(GLYPH_DIGIT0 + n % 10));
}

static void hide_oam(uint8_t first, uint8_t last) {
    for (; first <= last; first++) move_sprite(first, 0, 0);
}

/* ------------------------------------------------------------ garland
   The three flowers are shown around the omnibus: mimosa on the left,
   roses on top, violets on the right. Hesse calls one (its picture in the
   middle); press that direction before he loses patience. 10 calls, 7 to
   win. Icons on OAM 22, 23, 32; the picture on OAM 24-29. */
#define GL_CALLS 10
#define GL_NEED 7
static uint8_t gl_tries, gl_n, gl_hits, gl_pause;
uint8_t gl_want, gl_timer;          /* read by the tests */
static const uint8_t gl_item[3] = { ITEM_MIMOSA, ITEM_ROSE, ITEM_VIOLETS };
static const uint8_t gl_key[3] = { J_LEFT, J_UP, J_RIGHT };

static void gl_hud(void) {
    box_tile(15, 1, (uint8_t)(GLYPH_DIGIT0 + (gl_hits < GL_NEED ? gl_hits : GL_NEED)));
    box_tile(16, 1, GLYPH_SLASH);
    box_tile(17, 1, (uint8_t)(GLYPH_DIGIT0 + GL_NEED));
}

void garland_start(void) BANKED {
    seed2 = DIV_REG | 1;
    box_open(6);
    box_print(1, 1, txt_gl_title);
    box_print(1, 4, txt_gl_keys);
    gl_n = gl_hits = 0;
    gl_want = 0xFF;
    gl_timer = 0;
    gl_pause = 60;
    gl_hud();
    icon_show(0, ITEM_MIMOSA, 8 + 44, 16 + 52);     /* left */
    icon_show(1, ITEM_ROSE, 8 + 76, 16 + 18);       /* top */
    icon_show(2, ITEM_VIOLETS, 8 + 108, 16 + 52);   /* right */
}

uint8_t garland_update(void) BANKED {
    uint8_t k, w;
    if (gl_pause) {
        if (--gl_pause) return MG_RUNNING;
        if (gl_n == GL_CALLS) {
            hide_oam(22, 33);
            box_close();
            if (gl_hits >= GL_NEED) return MG_SUCCESS;
            if (gl_tries < 4) gl_tries++;
            return MG_FAIL;
        }
        w = rnd2() % 3;
        if (w == gl_want && (rnd2() & 1)) w = (w + 1) % 3;   /* fewer repeats */
        gl_want = w;
        item_show(gl_item[w], 8 + 68, 16 + 40);
        box_clear(2);
        box_clear(3);
        box_print(1, 2, w == 0 ? txt_gl_mimosa : w == 1 ? txt_gl_rose : txt_gl_violet);
        gl_timer = 70 - gl_n * 3 + gl_tries * 12;
        sound_blip();
        return MG_RUNNING;
    }
    k = joy_pressed & (J_LEFT | J_UP | J_RIGHT);
    if (!k && --gl_timer) return MG_RUNNING;
    hide_oam(24, 29);
    if (k == gl_key[gl_want]) {
        gl_hits++;
        box_print(1, 3, txt_gl_yes);
        sound_confirm();
    } else {
        box_print(1, 3, k ? txt_gl_no : txt_gl_slow);
        sound_clink();
    }
    gl_hud();
    gl_n++;
    gl_pause = 30;
    return MG_RUNNING;
}

/* ------------------------------------------------------------ polka
   Notes come from the right along row 3 towards the line at column 3.
   A when a note is on the line or next to it. 8 notes, 5 to win. The
   first two notes are a demo. Each lost game slows the notes. */
#define PK_LINE 3
#define PK_NOTES 8
#define PK_NEED 5
static uint8_t pk_tries;
uint8_t pk_col[3];               /* up to three notes on screen; 0 = none (tests read it) */
static uint8_t pk_sent, pk_hits, pk_done, pk_tick, pk_gap, pk_demo, pk_flash, pk_lock;
static const uint16_t pk_tune[8] = { 1546, 1602, 1650, 1602, 1546, 1650, 1714, 1750 };   /* G4 A4 B4 A4 G4 B4 D5 E5 */

static void pk_hud(void) {
    box_tile(15, 1, GLYPH_DIGIT0 + (pk_hits < PK_NEED ? pk_hits : PK_NEED));
    box_tile(17, 1, (uint8_t)(GLYPH_DIGIT0 + PK_NEED));
}

void polka_start(void) BANKED {
    uint8_t i;
    seed2 = DIV_REG | 1;
    box_open(8);
    box_print(1, 1, txt_pk_title);
    box_tile(16, 1, GLYPH_SLASH);
    box_tile(PK_LINE, 2, GLYPH_ARROW_DOWN);
    box_tile(PK_LINE, 3, GLYPH_PIPE);
    box_tile(PK_LINE, 4, GLYPH_PIPE);
    box_print(1, 6, txt_g_watch);
    for (i = 0; i < 3; i++) pk_col[i] = 0;
    pk_sent = pk_hits = pk_done = pk_tick = pk_flash = pk_lock = 0;
    pk_gap = 1;
    pk_demo = 2;
    pk_hud();
}

static void pk_judge(uint8_t ok, uint8_t i) {
    box_tile(pk_col[i], 3, pk_col[i] == PK_LINE ? GLYPH_PIPE : G_SPACE);
    pk_col[i] = 0;
    if (pk_demo) {
        pk_demo--;
        sound_note(pk_tune[pk_done & 7], 0x62);
        pk_done++;
        if (!pk_demo) { box_clear(6); box_print(1, 6, txt_pk_hint); pk_done = 0; }
        return;
    }
    if (ok) { pk_hits++; sound_note(pk_tune[pk_done & 7], 0x72); pk_flash = 12; }
    else sound_clink();
    pk_done++;
    pk_hud();
}

uint8_t polka_update(void) BANKED {
    uint8_t i, speed = 7 + (pk_tries > 3 ? 6 : pk_tries * 2);
    if (pk_flash) {
        pk_flash--;
        box_tile(PK_LINE, 4, (pk_flash & 4) ? GLYPH_NOTE : GLYPH_PIPE);
    }
    if (!pk_demo && pk_done >= PK_NOTES) {
        box_close();
        if (pk_hits >= PK_NEED) return MG_SUCCESS;
        pk_tries++;
        return MG_FAIL;
    }
    if (++pk_tick >= speed) {
        pk_tick = 0;
        /* a new note every 4 or 6 steps: oom-pah, oom-pah-pah */
        if (--pk_gap == 0 && pk_sent < PK_NOTES + 2) {
            for (i = 0; i < 3 && pk_col[i]; i++) ;
            if (i < 3) { pk_col[i] = 18; pk_sent++; }
            pk_gap = (rnd2() & 1) ? 4 : 6;
        }
        for (i = 0; i < 3; i++) {
            if (!pk_col[i]) continue;
            box_tile(pk_col[i], 3, G_SPACE);
            if (pk_col[i] == PK_LINE - 1) { pk_judge(0, i); continue; }   /* missed */
            pk_col[i]--;
            box_tile(pk_col[i], 3, GLYPH_NOTE);
        }
    }
    if (pk_lock) { pk_lock--; return MG_RUNNING; }
    for (i = 0; i < 3; i++) {
        uint8_t c = pk_col[i];
        if (!c) continue;
        if (pk_demo) {
            if (c == PK_LINE) pk_judge(1, i);
        } else if ((joy_pressed & J_A) && c <= PK_LINE + 1) {
            pk_judge(1, i);
            return MG_RUNNING;
        }
    }
    if (!pk_demo && (joy_pressed & J_A)) {   /* a note sung with no note: a croak */
        sound_blip();
        pk_lock = 20;
    }
    return MG_RUNNING;
}

/* ------------------------------------------------------------ the order
   The patron shows four things, one at a time: croissant or brioche
   (their picture above the box, their name in it). */
uint8_t order_seq[4];
static uint8_t od_t, od_k;

void order_start(void) BANKED {
    uint8_t i;
    seed2 = DIV_REG | 1;
    for (i = 0; i < 4; i++) order_seq[i] = rnd2() & 1;
    if (order_seq[0] == order_seq[1] && order_seq[1] == order_seq[2] && order_seq[2] == order_seq[3])
        order_seq[3] ^= 1;
    box_open(5);
    box_print(1, 1, txt_od_title);
    od_t = 0;
    od_k = 0;
}

uint8_t order_update(void) BANKED {
    od_t++;
    if (od_k == 4) {
        if (od_t < 40) return MG_RUNNING;
        box_close();
        return MG_SUCCESS;
    }
    if (od_t == 1) {
        sprite16(16, 72, 60, order_seq[od_k] ? SPR_BRIOCHE : SPR_CROISSANT, 7);
        box_clear(2);
        box_tile(1, 2, (uint8_t)(GLYPH_DIGIT0 + od_k + 1));
        box_print(3, 2, order_seq[od_k] ? txt_od_brioche : txt_od_croissant);
        sound_note(order_seq[od_k] ? 1650 : 1750, 0x52);
    } else if (od_t == 50) {
        hide_oam(16, 17);
        box_clear(2);
    } else if (od_t == 65) {
        od_k++;
        od_t = 0;
    }
    return MG_RUNNING;
}

/* ------------------------------------------------------------ the baker
   Left: croissant, Right: brioche, four times. The choices line up above
   the box (OAM 24-31). */
static uint8_t bk_k, bk_ok, bk_pause;

void bakery_start(void) BANKED {
    box_open(6);
    box_print(1, 1, txt_bk_title);
    box_print(1, 3, txt_bk_left);
    box_print(1, 4, txt_bk_right);
    bk_k = 0;
    bk_ok = 1;
    bk_pause = 0;
}

uint8_t bakery_update(void) BANKED {
    uint8_t b;
    if (bk_pause) {
        if (--bk_pause) return MG_RUNNING;
        hide_oam(24, 31);
        box_close();
        return bk_ok ? MG_SUCCESS : MG_FAIL;
    }
    if (!(joy_pressed & (J_LEFT | J_RIGHT))) return MG_RUNNING;
    b = (joy_pressed & J_RIGHT) ? 1 : 0;
    if (b != order_seq[bk_k]) bk_ok = 0;
    sprite16(24 + bk_k * 2, 32 + bk_k * 26, 56, b ? SPR_BRIOCHE : SPR_CROISSANT, 7);
    sound_blip();
    if (++bk_k == 4) {
        box_clear(2);
        box_print(1, 2, bk_ok ? txt_bk_ok : txt_bk_wrong);
        if (bk_ok) sound_confirm(); else sound_clink();
        bk_pause = 70;
    }
    return MG_RUNNING;
}

/* ------------------------------------------------------------ the lunch
   Bijou and Pompon walk to and fro; Left/Right moves the poet, A throws a
   carrot or a sugar lump up; a horse under it when it comes down eats it.
   Eight throws, nobody loses. Treat on OAM 16-17, horses on 24-27. */
#define FE_Y 70
static int16_t fe_fx, fe_fy;
static int8_t fe_vy;
static uint8_t fe_left, fe_eaten, fe_end;
static int16_t fe_hx[2];
static int8_t fe_hv[2];

void feed_start(void) BANKED {
    seed2 = DIV_REG | 1;
    fe_hx[0] = 24;  fe_hv[0] = 1;
    fe_hx[1] = 112; fe_hv[1] = -1;
    fe_fy = -1;
    fe_left = 8;
    fe_eaten = 0;
    fe_end = 0;
    player_place(72, 108, DIR_UP);
    box_open(3);
    box_print(1, 1, txt_fe_title);
    box_tile(16, 1, GLYPH_DIGIT0);
}

uint8_t feed_update(void) BANKED {
    uint8_t i;
    if (fe_end) {
        if (--fe_end == 0) {
            hide_oam(16, 17);
            hide_oam(24, 27);
            box_close();
            return MG_SUCCESS;
        }
        return MG_RUNNING;
    }
    if ((joy_held & J_LEFT) && player.x > 8) { player.x -= 2; player.dir = DIR_LEFT; player.anim++; }
    else if ((joy_held & J_RIGHT) && player.x < 136) { player.x += 2; player.dir = DIR_RIGHT; player.anim++; }
    else player.dir = DIR_UP;
    if (fe_fy < 0 && fe_left && (joy_pressed & J_A)) {
        fe_fx = player.x;
        fe_fy = player.y - 8;
        fe_vy = -5;
        fe_left--;
        sound_blip();
    }
    for (i = 0; i < 2; i++) {          /* to and fro, now and then turning */
        if ((sys_time & 1) == 0) fe_hx[i] += fe_hv[i];
        if (fe_hx[i] < 4 || fe_hx[i] > 140 || (rnd2() == 7)) fe_hv[i] = -fe_hv[i];
        sprite16(24 + i * 2, fe_hx[i], FE_Y, ((sys_time >> 3) & 1) ? SPR_HORSE_1 : SPR_HORSE_0,
                 6 | (fe_hv[i] < 0 ? S_FLIPX : 0));
    }
    if (fe_fy >= 0) {
        if ((sys_time & 3) == 0) fe_vy++;
        fe_fy += fe_vy;
        if (fe_vy > 0 && fe_fy >= FE_Y) {          /* down by the horses' noses */
            for (i = 0; i < 2; i++)
                if (fe_fx - fe_hx[i] < 14 && fe_hx[i] - fe_fx < 14) break;
            if (i < 2) {
                fe_eaten++;
                sound_confirm();
                box_tile(16, 1, (uint8_t)(GLYPH_DIGIT0 + fe_eaten));
            } else sound_clink();
            fe_fy = -1;
            hide_oam(16, 17);
            if (!fe_left) fe_end = 90;
        } else {
            if (fe_left & 1) sprite16(16, fe_fx, fe_fy, SPR_SUGAR, 3);
            else sprite16(16, fe_fx, fe_fy, SPR_CARROT, 7);
        }
    }
    return MG_RUNNING;
}

/* ------------------------------------------------------------ the escort
   The two horses walk behind the poet, on his footsteps (a ring of his
   last positions). In faubourg Saint-Martin a motor-cab comes down the
   road every few seconds (a horn first, and a "!" at the right edge); if
   it touches the poet or a horse, they bolt back to the gate. Reaching the
   omnibus delivers them. Horses on OAM 0-1 and 12-13, the cab on 36-39. */
#define ESC_HIST 32
#define CAB_Y 124
static int16_t eh_x[ESC_HIST], eh_y[ESC_HIST];
static uint8_t eh_i;
uint8_t cab_on, cab_t;           /* read by the tests */
int16_t cab_x;

void escort_reset(void) BANKED {
    uint8_t i;
    for (i = 0; i < ESC_HIST; i++) { eh_x[i] = player.x; eh_y[i] = player.y; }
    eh_i = 0;
    cab_on = 0;
    cab_t = 0;
    seed2 = DIV_REG | 1;
}

void escort_hide(void) BANKED {
    hide_oam(0, 1);
    hide_oam(12, 13);
    hide_oam(34, 34);
    hide_oam(36, 39);
    cab_on = 0;
}

static uint8_t hit_cab(int16_t x, int16_t y) {
    return x + 8 > cab_x + 2 && x + 8 < cab_x + 30 && y + 12 > CAB_Y + 4 && y + 12 < CAB_Y + 18;
}

uint8_t escort_update(void) BANKED {
    uint8_t a, b, f;
    if (player.moving && (eh_x[eh_i] != player.x || eh_y[eh_i] != player.y)) {
        eh_i = (eh_i + 1) & (ESC_HIST - 1);
        eh_x[eh_i] = player.x;
        eh_y[eh_i] = player.y;
    }
    a = (eh_i - 12) & (ESC_HIST - 1);
    b = (eh_i - 24) & (ESC_HIST - 1);
    f = player.moving ? ((player.anim >> 3) & 1) : 0;
    sprite16(0, eh_x[a], eh_y[a], f ? SPR_HORSE_1 : SPR_HORSE_0,
             6 | (eh_x[(a + 1) & (ESC_HIST - 1)] < eh_x[a] ? S_FLIPX : 0));
    sprite16(12, eh_x[b], eh_y[b], f ? SPR_HORSE_0 : SPR_HORSE_1,
             6 | (eh_x[(b + 1) & (ESC_HIST - 1)] < eh_x[b] ? S_FLIPX : 0));
    if (cur_room != ROOM_FAUBOURG) return 0;

    if (!cab_on) {
        cab_t++;
        if (cab_t == 150) sound_horn();
        if (cab_t >= 150 && (cab_t & 8)) {       /* "!" at the right edge */
            set_sprite_tile(34, SPR1_MARK);
            set_sprite_prop(34, 3 | S_BANK1);
            move_sprite(34, 156, (uint8_t)(16 + CAB_Y + 2));
        } else hide_oam(34, 34);
        if (cab_t == 190) { cab_on = 1; cab_x = 168; hide_oam(34, 34); sound_horn(); }
    } else {
        cab_x -= 3;
        sprite16(36, cab_x, CAB_Y, SPR_CAB_F, 2);
        sprite16(38, cab_x + 16, CAB_Y, SPR_CAB_B, 2);
        if (hit_cab(player.x, player.y) || hit_cab(eh_x[a], eh_y[a]) || hit_cab(eh_x[b], eh_y[b])) {
            hide_oam(36, 39);
            cab_on = 0;
            cab_t = 0;
            return ESC_SPOOKED;
        }
        if (cab_x < -40) {
            hide_oam(36, 39);
            cab_on = 0;
            cab_t = rnd2() & 63;               /* the next one, 2-3 s later */
        }
    }
    if (player.x >= 96 && player.y >= 110) {
        escort_hide();
        return ESC_DELIVERED;
    }
    return 0;
}
