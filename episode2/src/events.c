/* Episode 2 story logic: Saturday 11 January 1913, the last horse omnibus,
   Saint-Sulpice to La Villette. Five chapters follow the procession; each
   ends with a line chosen for the poem. All state is in the variables below
   (saved by event_pack). */
#pragma bank 5   /* EVENTS_BANK */
#include "assets.h"
#include "events.h"
#include "game.h"
#include "items.h"
#include "minigame.h"
#include "world.h"

uint16_t game_flags;
uint8_t extra_flags;
uint8_t new_extra;
uint16_t secret_flags;
uint8_t new_secret;
uint8_t album_flags;
uint8_t new_album;
uint8_t money;
uint8_t new_money;
uint8_t coin_flags;
uint8_t find_flags;
uint8_t last_find;
uint32_t cameo_met;
uint8_t chapter;
uint8_t new_chapter;
uint8_t poem_pick[STANZAS];
uint8_t carrying = NO_CRATE;
uint8_t encounter;
uint8_t chapter_room, chapter_x, chapter_y;
static uint8_t rooms_since, enc_seed;
static uint8_t last_look, look_count;

#define HAS(f) (game_flags & (f))
#define SET(f) (game_flags |= (f))

/* Notebook quests: one per chapter (0 = the morning). */
uint8_t quest_done(uint8_t q) BANKED {
    static const uint16_t qf[QUEST_COUNT - 1] = { F_DRESSED, F_SANG, F_FOUR, F_BREAD, F_FED };
    if (q == 0) return chapter >= 1;
    return (game_flags & qf[q - 1]) != 0;
}

void event_pack(uint8_t *b) BANKED {
    uint8_t i;
    b[0] = (uint8_t)game_flags;   b[1] = (uint8_t)(game_flags >> 8);
    b[2] = extra_flags;
    b[3] = (uint8_t)secret_flags; b[4] = (uint8_t)(secret_flags >> 8);
    b[5] = (uint8_t)cameo_met;    b[6] = (uint8_t)(cameo_met >> 8);
    b[7] = (uint8_t)(cameo_met >> 16); b[8] = (uint8_t)(cameo_met >> 24);
    b[9] = album_flags;  b[10] = money;  b[11] = coin_flags;  b[12] = chapter;
    for (i = 0; i < STANZAS; i++) b[13 + i] = poem_pick[i];
    b[18] = find_flags;
}

void event_unpack(const uint8_t *b) BANKED {
    uint8_t i;
    game_flags = b[0] | ((uint16_t)b[1] << 8);
    extra_flags = b[2];
    secret_flags = b[3] | ((uint16_t)b[4] << 8);
    cameo_met = b[5] | ((uint32_t)b[6] << 8) | ((uint32_t)b[7] << 16) | ((uint32_t)b[8] << 24);
    album_flags = b[9];  money = b[10];  coin_flags = b[11];  chapter = b[12];
    for (i = 0; i < STANZAS; i++) poem_pick[i] = b[13 + i];
    find_flags = b[18];
    new_extra = new_secret = new_album = new_money = new_chapter = 0;
    last_look = look_count = 0;
    encounter = 0;
    game_flags &= ~F_LEADING;     /* the horses wait in the yard again */
}

/* Sous lying about, then the 1913 finds: room, tile x, tile y. Walking
   over one picks it up; it glints now and then until then. */
static const uint8_t coin_spot[COIN_COUNT + FIND_COUNT][3] = {
    { ROOM_RUE, 3, 16 },
    { ROOM_PLACE, 18, 16 },
    { ROOM_QUAI, 2, 16 },
    { ROOM_COUR, 1, 16 },
    { ROOM_ALLEMAGNE, 17, 16 },
    { ROOM_GRENIER, 2, 14 },      /* a celluloid collar under the bed */
    { ROOM_PLACE, 6, 15 },        /* a lady's hatpin on the cobbles */
    { ROOM_QUAI, 11, 16 },        /* an omnibus transfer ticket */
    { ROOM_ALLEMAGNE, 5, 15 },    /* a paper cone of hot chestnuts */
    { ROOM_BISTRO, 7, 15 },       /* an absinthe spoon under a table */
    { ROOM_DEPOT, 14, 16 },       /* an oat nosebag */
};

static uint8_t spot_taken(uint8_t i) {
    return i < COIN_COUNT ? (coin_flags >> i) & 1 : (find_flags >> (i - COIN_COUNT)) & 1;
}

uint8_t coin_here(void) BANKED {
    uint8_t i;
    for (i = 0; i < COIN_COUNT + FIND_COUNT; i++)
        if (coin_spot[i][0] == cur_room && !spot_taken(i)) return i;
    return 0xFF;
}
uint8_t coin_x(uint8_t i) BANKED { return coin_spot[i][1]; }
uint8_t coin_y(uint8_t i) BANKED { return coin_spot[i][2]; }

static void earn(void) {
    if (money < MONEY_MAX) money++;
    new_money = 1;
}

uint8_t coin_take(int16_t px, int16_t py) BANKED {
    uint8_t i, tx, ty;
    if (px < 0 || py < 0) return 0;
    tx = (uint8_t)(px >> 3);
    ty = (uint8_t)(py >> 3);
    for (i = 0; i < COIN_COUNT + FIND_COUNT; i++) {
        if (coin_spot[i][0] != cur_room || spot_taken(i)
            || tx != coin_spot[i][1] || ty != coin_spot[i][2]) continue;
        if (i < COIN_COUNT) {
            coin_flags |= 1 << i;
            earn();
            new_money = 0;           /* main shows its own note */
            last_find = 0;
        } else {
            find_flags |= 1 << (i - COIN_COUNT);
            last_find = ITEM_COLLAR + (i - COIN_COUNT);
        }
        return 1;
    }
    return 0;
}

uint8_t find_total(void) BANKED {
    uint8_t n = 0, c;
    for (c = find_flags; c; c >>= 1) n += c & 1;
    return n;
}

static void extra(uint8_t x) {
    if (!(extra_flags & x)) {
        extra_flags |= x;
        new_extra = 1;
    }
}

uint8_t extra_total(void) BANKED {
    uint8_t n = 0, x;
    for (x = extra_flags & X_ALL; x; x >>= 1) n += x & 1;
    return n;
}

static uint8_t secret(uint8_t n, uint8_t dlg) {
    uint16_t bit = (uint16_t)1 << n;
    if (!(secret_flags & bit)) {
        secret_flags |= bit;
        new_secret = 1;
    }
    return dlg;
}

uint8_t secret_total(void) BANKED {
    uint8_t n = 0;
    uint16_t x;
    for (x = secret_flags; x; x >>= 1) n += x & 1;
    return n;
}

static void album(uint8_t a, uint8_t item) {
    if (!(album_flags & a)) {
        album_flags |= a;
        new_album = 1;
    }
    new_item = item;
}

uint8_t album_total(void) BANKED {
    uint8_t n = 0, c;
    for (c = album_flags; c; c >>= 1) n += c & 1;
    return n;
}

static uint8_t pay(void) {       /* 1 when a sou was spent */
    if (!money) return 0;
    money--;
    return 1;
}

/* The tone of the poem so far: laughing lines (1) count +1, crying lines
   (2) -1, the special third line 0. */
int8_t poem_tone(void) BANKED {
    int8_t t = 0;
    uint8_t i;
    for (i = 0; i < STANZAS; i++) {
        if (poem_pick[i] == 1) t++;
        else if (poem_pick[i] == 2) t--;
    }
    return t;
}

/* The same place, as it looks now. */
uint8_t event_room(uint8_t room) BANKED {
    if (room == ROOM_EGLISE && HAS(F_DRESSED)) return ROOM_EGLISE2;
    if (room == ROOM_FAUBOURG && HAS(F_FOUR)) return ROOM_FAUBOURG2;
    return room;
}

/* Where each chapter begins (after the route map). */
void event_chapter_start(void) BANKED {
    static const uint8_t start[CHAPTER_COUNT][3] = {
        { ROOM_GRENIER, 72, 112 },
        { ROOM_EGLISE, 120, 120 },
        { ROOM_IMPERIALE, 88, 116 },
        { ROOM_FAUBOURG, 80, 120 },
        { ROOM_ALLEMAGNE, 100, 112 },
        { ROOM_DEPOT, 40, 128 },
    };
    if (chapter < CHAPTER_COUNT - 1) chapter++;
    game_flags &= ~F_LINE;
    chapter_room = start[chapter][0];
    chapter_x = start[chapter][1];
    chapter_y = start[chapter][2];
}

/* Crowded streets, where a pickpocket may come up to you. */
static uint8_t crowded(uint8_t room) {
    return room == ROOM_PLACE || room == ROOM_EGLISE || room == ROOM_EGLISE2
        || room == ROOM_FAUBOURG || room == ROOM_FAUBOURG2 || room == ROOM_ALLEMAGNE;
}

uint8_t event_enter_room(uint8_t room) BANKED {
    encounter = 0;
    if (chapter == 0 || !money || HAS(F_LEADING) || !crowded(room)) return NO_DIALOGUE;
    if (++rooms_since < 3) return NO_DIALOGUE;
    enc_seed = (uint8_t)(enc_seed * 5 + 3) ^ DIV_REG;
    if ((enc_seed & 3) == 1) return NO_DIALOGUE;        /* three streets in four */
    if ((extra_flags & X_THIEF) && (enc_seed & 0x30)) return NO_DIALOGUE;   /* rarer once caught */
    rooms_since = 0;
    encounter = 2;
    return NO_DIALOGUE;
}

uint8_t event_game_result(uint8_t ev, uint8_t success) BANKED {
    switch (ev) {
    case EV_CUPS:
        if (!success) return DLG_CUPS_LOSE;
        SET(F_VIOLETS);
        album(AL_VIOLETS, ITEM_VIOLETS);
        return DLG_CUPS_WIN;
    case EV_GARLAND:
        if (!success) return DLG_GARLAND_LOSE;
        SET(F_DRESSED);
        return DLG_GARLAND_WIN;
    case EV_POLKA:
        if (!success) return DLG_POLKA_LOSE;
        SET(F_SANG);
        return DLG_POLKA_WIN;
    case EV_HAT:
        if (!success) return DLG_HAT_LOSE;
        extra(X_HAT);
        return DLG_HAT_WIN;
    case EV_CHASE:
        if (!success) return DLG_CHASE_LOSE;
        earn();                   /* your sou back */
        earn();                   /* and one of his */
        extra(X_THIEF);
        return DLG_CHASE_WIN;
    case EV_ORDER:
        SET(F_ORDER);
        return DLG_ORDER_DONE;
    case EV_BAKERY:
        if (!success) {
            game_flags &= ~F_ORDER;   /* ask the patron again: a new order */
            return DLG_BAKERY_LOSE;
        }
        SET(F_BREAD);
        new_item = ITEM_CROISSANT;
        return DLG_BAKERY_WIN;
    case EV_FEED:
        SET(F_FED);
        return DLG_FEED_DONE;
    }
    return NO_DIALOGUE;
}

/* Someone talked to for the first time: hello, then again. */
static uint8_t once(uint8_t npc, uint8_t hello, uint8_t again) {
    uint32_t bit = (uint32_t)1 << npc;
    if (cameo_met & bit) return again;
    cameo_met |= bit;
    return hello;
}

static uint8_t flowers_all(void) {
    return (game_flags & (F_MIMOSA | F_ROSES | F_VIOLETS)) == (F_MIMOSA | F_ROSES | F_VIOLETS);
}

/* The horses were led to the omnibus (faubourg Saint-Martin). */
uint8_t event_delivered(void) BANKED {
    game_flags &= ~F_LEADING;
    SET(F_FOUR);
    return DLG_HESSE_FOUR;
}

static uint8_t talk_hesse(void) {
    switch (chapter) {
    case 0:
    case 1:
        if (HAS(F_DRESSED)) return DLG_HESSE_DRESSED;
        if (!HAS(F_ASKED)) {
            SET(F_ASKED);
            if (chapter == 0) chapter = 1;   /* the morning is over */
            return DLG_HESSE_HELLO;
        }
        return flowers_all() ? DLG_HESSE_FLOWERS : DLG_HESSE_WAIT;
    case 3:
        if (HAS(F_FOUR)) return DLG_HESSE_FOUR;
        if (!HAS(F_HORSES_ASK)) { SET(F_HORSES_ASK); return DLG_HESSE_HEAVY; }
        return DLG_HESSE_HEAVY_AGAIN;
    case 4:
        if (!HAS(F_BREAD)) return DLG_HESSE_BISTRO;
        return once(NPC_HORSES, DLG_BREAD_BACK, DLG_HESSE_GO4);
    case 5:
        return once(NPC_HESSE, DLG_HESSE_DEPOT, DLG_HESSE_FEED);
    }
    return DLG_BARK_HESSE;
}

uint8_t event_talk(uint8_t npc) BANKED {
    switch (npc) {
    case NPC_CAT:
        return once(NPC_CAT, DLG_CAT_HELLO, DLG_CAT_AGAIN);
    case NPC_PICHON:
        if (chapter >= 1) return DLG_PICHON_LATE;
        return once(NPC_PICHON, DLG_PICHON_HELLO, DLG_PICHON_AGAIN);
    case NPC_CRIER:
        if (HAS(F_PAPER)) return DLG_CRIER_AGAIN;
        return DLG_CRIER_HELLO;
    case NPC_PAINTER:
        return once(NPC_PAINTER, DLG_PAINTER_HELLO, DLG_PAINTER_AGAIN);

    case NPC_HESSE:
        return talk_hesse();
    case NPC_HORSES:
        return HAS(F_DRESSED) ? DLG_EG_HORSES2 : DLG_EG_HORSES;
    case NPC_AUTO:
        if (cur_room == ROOM_DEPOT) return DLG_AUTO_DEPOT;
        if (HAS(F_DRESSED)) return DLG_AUTO_DRESSED;
        return once(NPC_AUTO, DLG_AUTO_HELLO, DLG_AUTO_AGAIN);
    case NPC_FLOWERS:
        if (HAS(F_MIMOSA) || !HAS(F_ASKED)) return HAS(F_MIMOSA) ? DLG_FLOWERS_AGAIN : DLG_BARK_FLOWERS;
        SET(F_MIMOSA);
        album(AL_MIMOSA, ITEM_MIMOSA);
        return DLG_FLOWERS_HELLO;
    case NPC_LADY:
        if (HAS(F_ROSES)) return DLG_LADY_AGAIN;
        return DLG_LADY_HELLO;
    case NPC_LILI:
        if (HAS(F_VIOLETS)) return DLG_LILI_AGAIN;
        return DLG_LILI_HELLO;
    case NPC_PIPE:
        if (extra_flags & X_PIPE) return DLG_PIPE_AGAIN;
        return DLG_PIPE_HELLO;

    case NPC_SINGER:
        if (HAS(F_SANG)) return DLG_SINGER_AGAIN;
        return DLG_SINGER_HELLO;
    case NPC_FATMAN:
        return DLG_FATMAN_HELLO;
    case NPC_CONDUCTOR:
        if (album_flags & AL_TICKET) return DLG_CONDUCTOR_AGAIN;
        album(AL_TICKET, ITEM_TICKET);
        return DLG_CONDUCTOR_HELLO;
    case NPC_BOOKS:
        if (HAS(F_CARD)) return DLG_BOOKS_AGAIN;
        return DLG_BOOKS_HELLO;

    case NPC_CARTER:
        if (HAS(F_FOUR)) {
            if (album_flags & AL_HORSESHOE) return DLG_CARTER_AGAIN;
            album(AL_HORSESHOE, ITEM_HORSESHOE);
            return DLG_CARTER_AFTER;
        }
        if (!HAS(F_HORSES_ASK)) return DLG_BARK_CARTER;
        if (HAS(F_LEADING)) return DLG_CARTER_AGAIN;
        SET(F_LEADING);
        return DLG_CARTER_HELLO;
    case NPC_CABBIE:
        return once(NPC_CABBIE, DLG_CABBIE_HELLO, DLG_CABBIE_AGAIN);
    case NPC_DOG:
        return DLG_DOG_HELLO;
    case NPC_POLICE:
        return once(NPC_POLICE, DLG_POLICE_HELLO, DLG_POLICE_AGAIN);

    case NPC_PATRON:
        if (HAS(F_BREAD)) return DLG_PATRON_AFTER;
        if (HAS(F_ORDER)) return DLG_PATRON_WAIT;
        if (!(cameo_met & ((uint32_t)1 << NPC_PATRON))) {
            cameo_met |= (uint32_t)1 << NPC_PATRON;
            return DLG_PATRON_HELLO;
        }
        return DLG_PATRON_ORDER;
    case NPC_BAKER:
        if (HAS(F_BREAD)) return DLG_BAKER_AFTER;
        if (!HAS(F_ORDER)) return DLG_BAKER_NOORDER;
        return DLG_BAKER_HELLO;
    case NPC_VELVET:
        if (extra_flags & X_VELVET) return DLG_VELVET_AGAIN;
        return DLG_VELVET_HELLO;

    case NPC_COLUMNIST:
        if (extra_flags & X_COLUMN) return DLG_COLUMNIST_AGAIN;
        return DLG_COLUMNIST_HELLO;
    }
    return NO_DIALOGUE;
}

uint8_t event_bark(uint8_t npc) BANKED {
    switch (npc) {
    case NPC_PICHON:  return (cameo_met & ((uint32_t)1 << NPC_PICHON)) ? NO_DIALOGUE : DLG_BARK_PICHON;
    case NPC_CRIER:   return HAS(F_PAPER) ? NO_DIALOGUE : DLG_BARK_CRIER;
    case NPC_HESSE:
        if (chapter == 5 && !HAS(F_FED)) return DLG_BARK_HESSE_FEED;
        return HAS(F_ASKED) ? NO_DIALOGUE : DLG_BARK_HESSE;
    case NPC_FLOWERS: return HAS(F_MIMOSA) ? NO_DIALOGUE : DLG_BARK_FLOWERS;
    case NPC_LADY:    return HAS(F_ROSES) ? NO_DIALOGUE : DLG_BARK_LADY;
    case NPC_LILI:    return HAS(F_VIOLETS) ? NO_DIALOGUE : DLG_BARK_LILI;
    case NPC_SINGER:  return HAS(F_SANG) ? NO_DIALOGUE : DLG_BARK_SINGER;
    case NPC_CARTER:  return (HAS(F_HORSES_ASK) && !HAS(F_LEADING | F_FOUR)) ? DLG_BARK_CARTER : NO_DIALOGUE;
    case NPC_PATRON:  return (cameo_met & ((uint32_t)1 << NPC_PATRON)) ? NO_DIALOGUE : DLG_BARK_PATRON;
    }
    return NO_DIALOGUE;
}

uint8_t event_examine(uint8_t id) BANKED {
    if (id == last_look) look_count++;
    else { last_look = id; look_count = 1; }
    if ((uint8_t)(id - DLG_SECRET_RAIN) < SECRET_COUNT)
        return secret(id - DLG_SECRET_RAIN, id);
    switch (id) {
    case DLG_GR_DOOR:            /* from the street: back up to the attic */
        return id;
    case DLG_IM_WREATH2:
        if (album_flags & AL_RIBBON) return DLG_IM_WREATH_AGAIN;
        album(AL_RIBBON, ITEM_RIBBON);
        return id;
    case DLG_QU_PARAPET:
        if (extra_flags & X_HAT) return id;
        if (HAS(F_HAT)) return DLG_QU_WIND_AGAIN;
        SET(F_HAT);
        return DLG_QU_WIND;
    case DLG_FB_BUS:
        return HAS(F_FOUR) ? DLG_FB_BUS2 : id;
    case DLG_DE_HORSES:
        return HAS(F_FED) ? id : event_talk(NPC_HESSE);
    }
    if (id & 0x80) return event_talk(id & 0x7F);
    return id;
}

uint8_t event_after(uint8_t dlg, uint8_t choice) BANKED {
    switch (dlg) {
    /* chapter 0 */
    case DLG_CRIER_HELLO:
        if (choice) return DLG_CRIER_NO;
        if (!pay()) return DLG_CRIER_POOR;
        SET(F_PAPER);
        album(AL_PAPER, ITEM_PAPER);
        return DLG_CRIER_BUY;

    /* chapter 1 */
    case DLG_HESSE_FLOWERS:
    case DLG_GARLAND_LOSE:
        if (choice == 0) return EV_GARLAND;
        return dlg == DLG_HESSE_FLOWERS ? DLG_HESSE_NOTYET : NO_DIALOGUE;
    case DLG_HESSE_DRESSED:
        if (choice == 0) return DLG_NOON_BELL;
        break;
    case DLG_NOON_BELL:
        return EV_CHAPTER;
    case DLG_LADY_HELLO:
        SET(F_ROSES);
        album(AL_ROSE, ITEM_ROSE);
        return choice ? DLG_LADY_LARGE : DLG_LADY_LOVELY;
    case DLG_LILI_HELLO:
    case DLG_CUPS_LOSE:
        if (choice == 0) return EV_CUPS;
        if (dlg == DLG_LILI_HELLO) return DLG_LILI_NO;
        break;
    case DLG_PIPE_HELLO:
        return DLG_PIPE_HELLO2;
    case DLG_PIPE_HELLO2:
        extra(X_PIPE);
        break;

    /* chapter 2 */
    case DLG_SINGER_HELLO:
    case DLG_POLKA_LOSE:
        if (choice == 0) return EV_POLKA;
        return dlg == DLG_SINGER_HELLO ? DLG_SINGER_LATER : NO_DIALOGUE;
    case DLG_POLKA_WIN:
        return DLG_RIVER_STOP;
    case DLG_QU_WIND:
    case DLG_QU_WIND_AGAIN:
        if (choice == 0) return EV_HAT;
        break;
    case DLG_BOOKS_HELLO:
        if (choice) return DLG_BOOKS_NO;
        if (!pay()) return DLG_BOOKS_POOR;
        SET(F_CARD);
        album(AL_POSTCARD, ITEM_POSTCARD);
        return DLG_BOOKS_BUY;
    case DLG_QU_BUS:
        if (choice == 0) return EV_CHAPTER;
        break;

    /* chapter 3 */
    case DLG_HESSE_FOUR:
    case DLG_FB_BUS2:
        if (choice == 0) return EV_CHAPTER;
        break;
    case DLG_PICKPOCKET:
        return EV_CHASE;

    /* chapter 4 */
    case DLG_PATRON_HELLO:
        return DLG_PATRON_ORDER;
    case DLG_PATRON_ORDER:
        return EV_ORDER;
    case DLG_BAKER_HELLO:
        return EV_BAKERY;
    case DLG_VELVET_HELLO:
        return DLG_VELVET_HELLO2;
    case DLG_VELVET_HELLO2:
        extra(X_VELVET);
        break;
    case DLG_BREAD_BACK:
    case DLG_HESSE_GO4:
        if (choice == 0) return EV_CHAPTER;
        break;

    /* chapter 5 */
    case DLG_HESSE_DEPOT:
    case DLG_HESSE_FEED:
        if (choice == 0) return EV_FEED;
        break;
    case DLG_FEED_DONE:
        return EV_END;
    case DLG_COLUMNIST_HELLO:
        return DLG_COLUMNIST_HELLO2;
    case DLG_COLUMNIST_HELLO2:
        extra(X_COLUMN);
        break;
    }
    return NO_DIALOGUE;
}
