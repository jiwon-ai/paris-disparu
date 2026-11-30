/* The poet's notebook (START), the chapter ends (a line for the poem, the
   route), the poem, the endings. ROM bank 7: strings go through box_print
   (it maps bank 1); digits through digit_glyph. */
#pragma bank 7
#include <gb/gb.h>
#include "assets.h"
#include "dialogue.h"
#include "game.h"
#include "notebook.h"
#include "events.h"
#include "world.h"
#include "music.h"
#include "ko.h"
#include "actor.h"
#include "items.h"
#include "sound.h"
#include "input.h"

static const uint8_t * const quest_txt[QUEST_COUNT] = {
    txt_q_0, txt_q_1, txt_q_2, txt_q_3, txt_q_4, txt_q_5
};

static uint8_t quests_total(void) {
    uint8_t i, n = 0;
    for (i = 0; i < QUEST_COUNT; i++) n += quest_done(i);
    return n;
}

#define GOALS 17
static const uint8_t * const goal_txt[GOALS * 2] = {
    txt_goal_0a, txt_goal_0b, txt_goal_1a, txt_goal_1b,
    txt_goal_2a, txt_goal_2b, txt_goal_3a, txt_goal_3b,
    txt_goal_4a, txt_goal_4b, txt_goal_5a, txt_goal_5b,
    txt_goal_6a, txt_goal_6b, txt_goal_7a, txt_goal_7b,
    txt_goal_8a, txt_goal_8b, txt_goal_9a, txt_goal_9b,
    txt_goal_10a, txt_goal_10b, txt_goal_11a, txt_goal_11b,
    txt_goal_12a, txt_goal_12b, txt_goal_13a, txt_goal_13b,
    txt_goal_14a, txt_goal_14b, txt_goal_15a, txt_goal_15b,
    txt_goal_16a, txt_goal_16b
};
/* Who to talk to for each goal (a "!" is drawn over them); 0xFF: nobody. */
static const uint8_t goal_who[GOALS] = {
    0xFF, NPC_PICHON, NPC_HESSE, 0xFF, NPC_HESSE, NPC_HESSE,
    NPC_SINGER, 0xFF, 0xFF, NPC_HESSE, NPC_CARTER, 0xFF, NPC_HESSE,
    NPC_PATRON, NPC_BAKER, NPC_HESSE, NPC_HESSE
};

#define HAS(f) (game_flags & (f))

static uint8_t goal(void) {
    switch (chapter) {
    case 0:
        if (cur_room == ROOM_GRENIER) return 0;
        return (cameo_met & ((uint32_t)1 << NPC_PICHON)) ? 2 : 1;
    case 1:
        if (HAS(F_DRESSED)) return 5;
        if ((game_flags & (F_MIMOSA | F_ROSES | F_VIOLETS)) == (F_MIMOSA | F_ROSES | F_VIOLETS)) return 4;
        return 3;
    case 2:
        if (!HAS(F_SANG)) return 6;
        return cur_room == ROOM_QUAI ? 8 : 7;
    case 3:
        if (HAS(F_FOUR)) return 12;
        if (HAS(F_LEADING)) return 11;
        return HAS(F_HORSES_ASK) ? 10 : 9;
    case 4:
        if (HAS(F_BREAD)) return 15;
        return HAS(F_ORDER) ? 14 : 13;
    }
    return 16;
}

uint8_t goal_npc(void) BANKED {
    uint8_t g = goal();
    if (g == 3) {          /* the next flower still missing */
        if (!HAS(F_MIMOSA)) return NPC_FLOWERS;
        if (!HAS(F_ROSES)) return NPC_LADY;
        return NPC_LILI;
    }
    if (g == 16 && HAS(F_FED)) return 0xFF;
    return goal_who[g];
}

/* Rules card: EV_* - EV_FIRST indexes the rows (0: none). */
static const uint8_t * const howto_txt[10][5] = {
    { txt_how_k0, txt_how_k1, txt_how_k2, txt_how_k3, txt_how_k4 },   /* EV_BAKERY */
    { 0, 0, 0, 0, 0 },                                                 /* EV_ORDER */
    { txt_how_e0, txt_how_e1, txt_how_e2, txt_how_e3, txt_how_e4 },   /* EV_FEED */
    { txt_how_h0, txt_how_h1, txt_how_h2, txt_how_h3, txt_how_h4 },   /* EV_HAT */
    { txt_how_p0, txt_how_p1, txt_how_p2, txt_how_p3, txt_how_p4 },   /* EV_POLKA */
    { txt_how_g0, txt_how_g1, txt_how_g2, txt_how_g3, txt_how_g4 },   /* EV_GARLAND */
    { txt_how_t0, txt_how_t1, txt_how_t2, txt_how_t3, txt_how_t4 },   /* EV_CHASE */
    { txt_how_c0, txt_how_c1, txt_how_c2, txt_how_c3, txt_how_c4 },   /* EV_CUPS */
    { 0, 0, 0, 0, 0 },                                                 /* EV_CHAPTER */
    { 0, 0, 0, 0, 0 },                                                 /* EV_END */
};

uint8_t howto_has(uint8_t ev) BANKED {
    return howto_txt[ev - EV_FIRST][0] != 0;
}

void howto_show(uint8_t ev) BANKED {
    uint8_t i;
    const uint8_t * const *t = howto_txt[ev - EV_FIRST];
    box_open(10);
    box_print(1, 1, txt_howto);
    for (i = 0; i < 5; i++) box_print(1, 3 + i, t[i]);
    box_print(1, 8, txt_howto_go);
}

/* The current goal on two rows of the open box. */
void goal_print(uint8_t y) BANKED {
    uint8_t g = goal() * 2;
    box_print(1, y, goal_txt[g]);
    box_print(1, y + 1, goal_txt[g + 1]);
}

static const uint8_t * const ch_txt[CHAPTER_COUNT] = {
    txt_ch_0, txt_ch_1, txt_ch_2, txt_ch_3, txt_ch_4, txt_ch_5
};

void notebook_show(void) BANKED {
    uint8_t i, g = goal() * 2;
    box_open(SCREEN_H / 8);
    box_print(1, 1, txt_nb_title);
    box_print(1, 3, ch_txt[chapter]);
    box_print(1, 4, goal_txt[g]);
    box_print(1, 5, goal_txt[g + 1]);
    box_print(1, 7, txt_nb_quests);
    box_tile(15, 7, digit_glyph(quests_total()));
    box_print(16, 7, txt_of_6);
    for (i = 0; i < QUEST_COUNT; i++) {
        box_print(1, 8 + i, quest_done(i) ? txt_x_done : txt_x_todo);
        box_print(4, 8 + i, quest_txt[i]);
    }
    box_print(1, 15, txt_nb_coins);
    box_tile(10, 15, digit_glyph(money));
    box_print(1, 16, txt_nb_menu);     /* sound and quit: nb_menu() */
    box_print(1, 17, txt_nb_map);
    box_print(14, 17, txt_nb_close);
    box_flush();
}

/* The route map (tools/map_art.py) on the top MAP_ROWS rows, the current goal
   under it. Its tiles borrow VRAM bank 1 (the scenery comes back when the
   box closes) and its palettes replace the room's until then. */
static void map_show(void) {
    uint8_t x, y;
    uint8_t g = goal() * 2;
    box_open(SCREEN_H / 8);
    if (lang) {                    /* Korean: tall lines, each with a free row under it */
        box_print(1, 11, goal_txt[g]);
        box_print(1, 13, goal_txt[g + 1]);
        box_print(1, 15, txt_nb_next);
    } else {
        box_print(1, 12, goal_txt[g]);
        box_print(1, 14, goal_txt[g + 1]);
        box_print(1, 17, txt_nb_next);
        box_print(14, 17, txt_nb_close);
    }
    box_flush();
    wait_vbl_done();
    VBK_REG = 1;
    set_bkg_data(0, MAP_TILE_COUNT, map_tiles);
    set_win_tiles(0, 0, MAP_W, MAP_ROWS, map_attr);
    VBK_REG = 0;
    set_win_tiles(0, 0, MAP_W, MAP_ROWS, map_tmap);
    x = map_spot[cur_room * 2];
    y = map_spot[cur_room * 2 + 1];
    VBK_REG = 1;
    set_win_tile_xy(x, y, 0x88);
    VBK_REG = 0;
    set_win_tile_xy(x, y, MAP_MARK);
    ko_borrowed = 1;
    map_pal_on = 1;
    set_bkg_palette(0, 8, map_pal);
    HIDE_SPRITES;                  /* the paper is colour 0: sprites would show through */
}

/* The poem: one line per chapter, two text rows each (tools: ui.txt
   pl_<chapter>_<line>a/b). In Korean the whole line is in "a". */
static const uint8_t * const poem_txt[STANZAS * 3 * 2] = {
    txt_pl_1_1a, txt_pl_1_1b, txt_pl_1_2a, txt_pl_1_2b, txt_pl_1_3a, txt_pl_1_3b,
    txt_pl_2_1a, txt_pl_2_1b, txt_pl_2_2a, txt_pl_2_2b, txt_pl_2_3a, txt_pl_2_3b,
    txt_pl_3_1a, txt_pl_3_1b, txt_pl_3_2a, txt_pl_3_2b, txt_pl_3_3a, txt_pl_3_3b,
    txt_pl_4_1a, txt_pl_4_1b, txt_pl_4_2a, txt_pl_4_2b, txt_pl_4_3a, txt_pl_4_3b,
    txt_pl_5_1a, txt_pl_5_1b, txt_pl_5_2a, txt_pl_5_2b, txt_pl_5_3a, txt_pl_5_3b,
};
static const uint8_t stanza_extra[STANZAS] = { X_PIPE, X_HAT, X_THIEF, X_VELVET, X_COLUMN };

static uint8_t poem_print(uint8_t y) {
    uint8_t i, k;
    for (i = 0; i < STANZAS; i++) {
        if (!poem_pick[i]) continue;
        k = (i * 3 + poem_pick[i] - 1) * 2;
        box_print(1, y++, poem_txt[k]);
        box_print(1, y++, poem_txt[k + 1]);
    }
    return y;
}

static void poem_show(void) {
    box_open(SCREEN_H / 8);
    box_print(1, 1, txt_poem_title);
    if (poem_print(3) == 3) box_print(1, 3, txt_poem_none);
    box_print(1, 17, txt_nb_extras);
    box_print(14, 17, txt_nb_close);
    box_flush();
}

/* End of chapter c (1-5): choose its line. The third needs the chapter's
   side goal; until then it shows what to do instead. */
static void line_draw(uint8_t sel) {
    uint8_t i;
    for (i = 0; i < 3; i++) box_tile(0, 4 + i * 4, sel == i ? GLYPH_ARROW_RIGHT : GLYPH_BOX_L);
}

static const uint8_t * const x_hint[STANZAS] = { txt_x_0, txt_x_1, txt_x_2, txt_x_3, txt_x_4 };

void line_choose(uint8_t c) BANKED {
    uint8_t i, k, sel = 0, open3 = (extra_flags & stanza_extra[c - 1]) != 0;
    box_open(SCREEN_H / 8);
    box_print(1, 1, txt_line_title);
    for (i = 0; i < 3; i++) {
        k = ((c - 1) * 3 + i) * 2;
        if (i == 2 && !open3) {
            box_print(1, 12, txt_line_locked);
            box_print(1, 13, x_hint[c - 1]);
        } else {
            box_print(1, 4 + i * 4, poem_txt[k]);
            box_print(1, 5 + i * 4, poem_txt[k + 1]);
        }
    }
    box_print(1, 16, txt_line_keys);
    box_flush();
    line_draw(sel);
    while (1) {
        wait_vbl_done();
        input_update();
        if (joy_pressed & (J_DOWN | J_SELECT)) { sel = sel == (open3 ? 2 : 1) ? 0 : sel + 1; sound_blip(); line_draw(sel); }
        if (joy_pressed & J_UP) { sel = sel ? sel - 1 : (open3 ? 2 : 1); sound_blip(); line_draw(sel); }
        if (joy_pressed & J_A) break;
    }
    poem_pick[c - 1] = sel + 1;
    sound_confirm();
    box_close();
}

/* The route of the procession: five stops, the omnibus moving from stop
   c-1 to stop c. A goes on. */
static const uint8_t * const stop_txt[STOP_COUNT] = {
    txt_rt_0, txt_rt_1, txt_rt_2, txt_rt_3, txt_rt_4
};
void route_show(uint8_t c) BANKED {
    uint8_t i, t = 0, y;
    box_open(SCREEN_H / 8);
    box_print(1, 1, txt_rt_title);
    for (i = 0; i < STOP_COUNT; i++) {
        box_tile(2, 3 + i * 3, i <= c ? GLYPH_COIN : GLYPH_DOT);
        if (i < STOP_COUNT - 1) {
            box_tile(2, 4 + i * 3, GLYPH_PIPE);
            box_tile(2, 5 + i * 3, GLYPH_PIPE);
        }
        box_print(4, 3 + i * 3, stop_txt[i]);
    }
    box_print(1, 17, txt_rt_go);
    box_flush();
    while (1) {                     /* the poet's marker blinks at the new stop */
        wait_vbl_done();
        input_update();
        t++;
        y = 3 + (c > 4 ? 4 : c) * 3;
        box_tile(1, y, (t & 16) ? GLYPH_ARROW_RIGHT : GLYPH_SPACE);
        if ((joy_pressed & (J_A | J_START)) && t > 20) break;
        if (joy_pressed & (J_UP | J_DOWN)) box_more();
    }
    sound_confirm();
    box_close();
}

/* The caption at the start of a chapter: its title and the goal. */
void chapter_caption(void) BANKED {
    box_open(5);
    box_print(1, 1, ch_txt[chapter]);
    goal_print(2);
}

static uint8_t nb_page;

void nb_open(void) BANKED {
    nb_page = 0;
    notebook_show();
}

void nb_turn(uint8_t right) BANKED {
    nb_page = right ? (nb_page == 5 ? 0 : nb_page + 1) : (nb_page ? nb_page - 1 : 5);
    switch (nb_page) {
    case 1:  map_show(); break;
    case 2:  poem_show(); break;
    case 3:  extras_show(); break;
    case 4:  album_show(); break;
    case 5:  finds_show(); break;
    default: notebook_show();
    }
}

/* Side goals: each opens the third line of a stanza. */
static const uint8_t * const extra_txt[X_COUNT] = { txt_x_0, txt_x_1, txt_x_2, txt_x_3, txt_x_4 };

void extras_show(void) BANKED {
    uint8_t i;
    box_open(SCREEN_H / 8);
    box_print(1, 1, txt_x_title);
    box_tile(15, 1, digit_glyph(extra_total()));
    box_print(16, 1, txt_extra_of);
    box_print(1, 2, txt_x_sub);
    for (i = 0; i < X_COUNT; i++) {
        box_print(1, 4 + i * 2, (extra_flags & stanza_extra[i]) ? txt_x_done : txt_x_todo);
        box_print(4, 4 + i * 2, extra_txt[i]);
    }
    box_print(1, 15, txt_secrets);
    box_tile(14, 15, digit_glyph(secret_total() / 10));
    box_tile(15, 15, digit_glyph(secret_total() % 10));
    box_print(16, 15, txt_secret_of);
    box_print(1, 17, txt_nb_album);
    box_print(14, 17, txt_nb_close);
    box_flush();
}

/* The album of things kept from the day. */
static const uint8_t * const album_txt[ALBUM_COUNT * 2] = {
    txt_al_0, txt_al_0f, txt_al_1, txt_al_1f, txt_al_2, txt_al_2f, txt_al_3, txt_al_3f,
    txt_al_4, txt_al_4f, txt_al_5, txt_al_5f, txt_al_6, txt_al_6f, txt_al_7, txt_al_7f
};

void album_show(void) BANKED {
    uint8_t i;
    box_open(SCREEN_H / 8);
    box_print(1, 1, txt_al_title);
    for (i = 0; i < ALBUM_COUNT; i++) {
        if (album_flags & (1 << i)) {
            box_print(1, 3 + i * 2, album_txt[i * 2]);
            box_print(2, 4 + i * 2, album_txt[i * 2 + 1]);
        } else {
            box_print(1, 3 + i * 2, txt_al_none);
        }
    }
    box_tile(16, 1, digit_glyph(album_total()));
    box_print(17, 1, txt_al_of);
    box_print(1, 17, txt_nb_finds);
    box_print(14, 17, txt_nb_close);
    box_flush();
}

/* After the end screen: a look at the next episode. */
static const uint8_t * const teaser_txt[13] = {
    txt_next_0, 0, txt_next_1, txt_next_2, txt_next_3, txt_next_4, 0,
    txt_next_5, txt_next_6, txt_next_7, 0, txt_next_8, txt_next_9
};

void teaser_show(void) BANKED {
    uint8_t i;
    box_open(SCREEN_H / 8);
    for (i = 0; i < 13; i++)
        if (teaser_txt[i]) box_print(1, 2 + i, teaser_txt[i]);
    box_print(1, 16, txt_teaser_go);   /* START: back to the title */
    box_flush();
}

/* A random background sound for this room; returns frames to the next. */
uint16_t ambience_play(uint8_t r) BANKED {
    switch (rooms[cur_room].ambience) {
    case AMBIENCE_STREET:
        sound_market(1);
        break;
    case AMBIENCE_CROWD:
        sound_market(2 + (r & 1));
        return 60 + (r & 127);
    case AMBIENCE_HOOVES:
        sound_clop();
        return 40 + (r & 31);
    case AMBIENCE_RIVER:
    case AMBIENCE_FOUNTAIN:
        sound_water();
        return 70 + (r & 63);
    case AMBIENCE_RAIN:
        sound_rain();
        return 20 + (r & 31);
    case AMBIENCE_CAFE:
        sound_clink();
        return 180 + r;
    default:
        return 255;
    }
    return 90 + (r & 127);
}

/* Bank-1 sprites are kept in ROM and copied, per room, into VRAM bank 1
   tiles LOW_FIXED.. (POOL_SLOTS of them). */
uint8_t npc_tile[8];

void pool_load(void) BANKED {
    static uint8_t buf[64];
    uint8_t i, j, used = 0, slot_frame[POOL_SLOTS];
    const room_def_t *r = &rooms[cur_room];
    for (i = 0; i < r->npc_count && i < 8; i++) {
        uint8_t f = r->npcs[i].frame;
        if (!(r->npcs[i].palette & S_BANK1) || f < LOW_FIXED) { npc_tile[i] = f; continue; }
        for (j = 0; j < used && slot_frame[j] != f; j++) ;
        if (j == used) {
            if (used == POOL_SLOTS) { npc_tile[i] = 0; continue; }
            slot_frame[used++] = f;
            far_read(PORTRAIT_BANK, low_tiles + (uint16_t)f * 16, buf, 64);
            VBK_REG = 1;
            set_sprite_data(LOW_FIXED + j * 4, 4, buf);
            VBK_REG = 0;
        }
        npc_tile[i] = LOW_FIXED + j * 4;
    }
}

/* The VRAM tile of bank-1 sprite f for a mini-game: the room's copy if an
   NPC here uses it, else copied into the last pool slot. */
uint8_t pool_tile(uint8_t f) BANKED {
    static uint8_t buf[64];
    const room_def_t *r = &rooms[cur_room];
    uint8_t i;
    if (f < LOW_FIXED) return f;
    for (i = 0; i < r->npc_count && i < 8; i++)
        if (r->npcs[i].frame == f && (r->npcs[i].palette & S_BANK1)) return npc_tile[i];
    far_read(PORTRAIT_BANK, low_tiles + (uint16_t)f * 16, buf, 64);
    VBK_REG = 1;
    set_sprite_data(LOW_FIXED + (POOL_SLOTS - 1) * 4, 4, buf);
    VBK_REG = 0;
    return LOW_FIXED + (POOL_SLOTS - 1) * 4;
}

/* A speech bubble over the NPC who calls out (index in this room, or
   NO_BARK): it bobs until the player walks away; A opens the talk. */
#define BUBBLE_OAM 35
void bubble_update(uint8_t npc) BANKED {
    const npc_def_t *n;
    if (npc >= rooms[cur_room].npc_count) {
        move_sprite(BUBBLE_OAM, 0, 0);
        return;
    }
    n = &rooms[cur_room].npcs[npc];
    set_sprite_tile(BUBBLE_OAM, 254);
    set_sprite_prop(BUBBLE_OAM, 3);
    move_sprite(BUBBLE_OAM, (uint8_t)(n->x + 18), (uint8_t)(n->y + 7 - ((sys_time >> 4) & 1)));
}

/* The caption when a coin is picked up. */
/* The 1913 finds: name, a note once found, a hint where to look before. */
static const uint8_t * const find_txt[FIND_COUNT * 3] = {
    txt_fd_0, txt_fd_0f, txt_fd_h0, txt_fd_1, txt_fd_1f, txt_fd_h1,
    txt_fd_2, txt_fd_2f, txt_fd_h2, txt_fd_3, txt_fd_3f, txt_fd_h3,
    txt_fd_4, txt_fd_4f, txt_fd_h4, txt_fd_5, txt_fd_5f, txt_fd_h5
};

void coin_note(void) BANKED {      /* a coin, or a find with its picture */
    uint8_t k;
    box_open(5);
    if (last_find) {
        k = (last_find - ITEM_COLLAR) * 3;
        box_print(1, 1, txt_fd_got);
        box_print(1, 2, find_txt[k]);
        box_print(1, 3, find_txt[k + 1]);
        item_show(last_find, 136, (uint8_t)(WY_REG - 16));
        last_find = 0;
        return;
    }
    box_print(1, 1, txt_coin_0);
    box_print(1, 2, txt_coin_1);
    box_print(1, 3, txt_coin_2);
}

void finds_show(void) BANKED {
    uint8_t i;
    box_open(SCREEN_H / 8);
    box_print(1, 1, txt_fd_title);
    for (i = 0; i < FIND_COUNT; i++) {
        if (find_flags & (1 << i)) {
            box_print(1, 3 + i * 2, find_txt[i * 3]);
            box_print(2, 4 + i * 2, find_txt[i * 3 + 1]);
        } else {
            box_print(1, 3 + i * 2, find_txt[i * 3 + 2]);
        }
    }
    box_tile(16, 1, digit_glyph(find_total()));
    box_print(17, 1, txt_fd_of);
    box_print(1, 17, txt_nb_prev);
    box_print(14, 17, txt_nb_close);
    box_flush();
}

/* The finished poem, full screen: title, the five chosen lines, and the
   closing that the poem's tone decides. */
void poem_final(void) BANKED {
    int8_t t = poem_tone();
    uint8_t y;
    box_open(SCREEN_H / 8);
    box_print(1, 1, txt_poem_end_title);
    y = poem_print(3);
    box_print(1, y, t > 0 ? txt_pc_la : t < 0 ? txt_pc_ta : txt_pc_ma);
    box_print(1, y + 1, t > 0 ? txt_pc_lb : t < 0 ? txt_pc_tb : txt_pc_mb);
    box_print(1, 17, txt_poem_end);
    box_flush();
}

/* What the people at the depot do when they hear it (three endings). */
void ending_show(void) BANKED {
    int8_t t = poem_tone();
    uint8_t i;
    static const uint8_t * const end_l[6] = { txt_el_0, txt_el_1, txt_el_2, txt_el_3, txt_el_4, txt_el_5 };
    static const uint8_t * const end_t[6] = { txt_et_0, txt_et_1, txt_et_2, txt_et_3, txt_et_4, txt_et_5 };
    static const uint8_t * const end_m[6] = { txt_em_0, txt_em_1, txt_em_2, txt_em_3, txt_em_4, txt_em_5 };
    const uint8_t * const *e = t > 0 ? end_l : t < 0 ? end_t : end_m;
    box_open(SCREEN_H / 8);
    box_print(1, 2, t > 0 ? txt_end_l : t < 0 ? txt_end_t : txt_end_m);
    for (i = 0; i < 6; i++) box_print(1, 4 + i * 2, e[i]);
    box_print(1, 17, txt_poem_end);
    box_flush();
}

void end_show(void) BANKED {
    static const uint8_t * const rank_txt[5] = {
        txt_rank_0, txt_rank_1, txt_rank_2, txt_rank_3, txt_rank_4
    };
    uint8_t s = quests_total() + extra_total() + secret_total() + album_total();   /* of 29 */
    HIDE_SPRITES;
    box_open(SCREEN_H / 8);
    box_print(6, 1, txt_end_1);
    box_print(1, 3, txt_end_2);
    box_tile(14, 3, digit_glyph(quests_total()));
    box_print(15, 3, txt_of_6);
    box_print(1, 4, txt_end_x);
    box_tile(14, 4, digit_glyph(extra_total()));
    box_print(15, 4, txt_extra_of);
    box_print(1, 5, txt_secrets);
    box_tile(13, 5, digit_glyph(secret_total() / 10));
    box_tile(14, 5, digit_glyph(secret_total() % 10));
    box_print(15, 5, txt_secret_of);
    box_print(1, 6, txt_end_al);
    box_tile(14, 6, digit_glyph(album_total()));
    box_print(15, 6, txt_al_of);
    box_print(1, 8, txt_end_3);
    box_print(1, 9, txt_end_4);
    box_print(1, 10, txt_end_5);
    box_print(1, 11, txt_end_6);
    box_print(1, 12, txt_end_7);
    box_print(1, 14, txt_rank);
    box_print(7, 14, rank_txt[s < 8 ? 0 : s < 15 ? 1 : s < 22 ? 2 : s < 28 ? 3 : 4]);
    box_print(1, 16, txt_end_11);
    box_flush();
}

/* Epilogue: Sunday 12 January 1913, the motor bus on the old route. */
static const uint8_t * const epi_txt[12] = {
    txt_ep_0, 0, txt_ep_1, txt_ep_2, txt_ep_3, txt_ep_4, txt_ep_5, 0,
    txt_ep_6, txt_ep_7, txt_ep_8, txt_ep_9
};
void epilogue_show(void) BANKED {
    uint8_t i;
    box_open(SCREEN_H / 8);
    for (i = 0; i < 12; i++)
        if (epi_txt[i]) box_print(1, 2 + i, epi_txt[i]);
    if ((extra_flags & X_ALL) == X_ALL) box_print(1, 15, txt_ep_bonus);
    box_print(1, 17, txt_ep_next);
    box_flush();
}

/* The short explanation after the title: three pages, A = next, B = skip.
   Each page: rows of text, 0 = blank row. */
static const uint8_t * const intro_pages[3][11] = {
    { txt_intro_a0, 0, txt_intro_a1, txt_intro_a2, txt_intro_a3, 0, txt_intro_a4, txt_intro_a8,
      txt_intro_a5, txt_intro_a6, txt_intro_a7 },
    { txt_intro_b0, 0, txt_intro_b1, txt_intro_b2, txt_intro_b3, txt_intro_b4, 0,
      txt_intro_b5, txt_intro_b6, txt_intro_b7, txt_intro_b8 },
    { txt_intro_c0, 0, txt_intro_c1, txt_intro_c2, txt_intro_c3, txt_intro_c4, txt_intro_c7,
      0, txt_intro_c5, txt_intro_c6, 0 },
};

void intro_show(uint8_t page) BANKED {
    uint8_t i;
    box_open(SCREEN_H / 8);
    for (i = 0; i < 11; i++)
        if (intro_pages[page][i]) box_print(2, 3 + i, intro_pages[page][i]);
    box_print(2, 16, txt_intro_more);
    box_flush();
}

/* A full-screen menu (pause, quit): a title, an optional line under it, up
   to four options two rows apart and the controls. Returns the option
   picked with A, or MENU_BACK for B / START. */
uint8_t menu_pick(const uint8_t *title, const uint8_t *sub,
                  const uint8_t * const *opt, uint8_t n, uint8_t sel) BANKED {
    uint8_t i;
    box_open(SCREEN_H / 8);
    box_print(1, 2, title);
    if (sub) box_print(1, 4, sub);
    for (i = 0; i < n; i++) box_print(2, 7 + i * 2, opt[i]);   /* 17 columns */
    box_print(1, 15, txt_menu_go);
    box_flush();
    while (1) {
        for (i = 0; i < n; i++) box_tile(1, 7 + i * 2, sel == i ? GLYPH_ARROW_RIGHT : GLYPH_SPACE);
        wait_vbl_done();
        input_update();
        if (joy_pressed & (J_DOWN | J_SELECT)) { sel = sel + 1 == n ? 0 : sel + 1; sound_blip(); }
        if (joy_pressed & J_UP) { sel = sel ? sel - 1 : n - 1; sound_blip(); }
        if (joy_pressed & J_A) { sound_confirm(); return sel; }
        if (joy_pressed & (J_B | J_START)) { sound_blip(); return MENU_BACK; }
    }
}

/* SELECT in the notebook: sound on/off, save and quit to the title, back.
   1 = quit (the caller saves and resets). */
static const uint8_t * const menu_on[3] = { txt_menu_snd_on, txt_menu_quit, txt_menu_back };
static const uint8_t * const menu_off[3] = { txt_menu_snd_off, txt_menu_quit, txt_menu_back };
static const uint8_t * const quit_opt[2] = { txt_quit_yes, txt_quit_no };

uint8_t nb_menu(void) BANKED {
    uint8_t sel = 0;
    while (1) {
        sel = menu_pick(txt_menu_title, 0, music_muted ? menu_off : menu_on, 3, sel);
        if (sel == 0) music_set_muted(!music_muted);
        else if (sel == 1) {
            if (menu_pick(txt_quit_q, txt_quit_saved, quit_opt, 2, 1) == 0) return 1;
        } else return 0;
    }
}
