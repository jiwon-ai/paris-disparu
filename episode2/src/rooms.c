/* Episode 2 rooms (11 January 1913): NPCs, things to examine, doors and
   exits. All rooms are painted scenes (tools/scenes_1913.py). Coordinates:
   NPCs in pixels (top-left of the 16x16 sprite), hotspots and doors in
   tiles. A hotspot is looked at from the tile next to it. */
#include "assets.h"
#include "game.h"
#include "world.h"

/* --- the attic ----------------------------------------------------------- */
static const npc_def_t grenier_npcs[] = {
    { 88, 94, SPR_CAT_SIT, 1, NPC_CAT },
};
static const hotspot_t grenier_hotspots[] = {
    {  0, 10, 7, 2, DLG_GR_BED },
    {  7, 10, 1, 2, DLG_GR_BOOKS },
    {  8, 10, 2, 2, DLG_GR_STOVE },
    { 10, 10, 2, 2, DLG_SECRET_RAIN },
    { 12, 10, 7, 2, DLG_GR_DESK },
};
static const door_t grenier_doors[] = {
    { 8, 17, 4, 1, ROOM_RUE, 24, 98, DIR_DOWN },
};

/* --- the street --------------------------------------------------------- */
static const npc_def_t rue_npcs[] = {
    { 44, 98, SPR1_CONCIERGE, 4 | S_BANK1, NPC_PICHON },
    { 96, 108, SPR_CRIER_0, 4, NPC_CRIER },
    { 118, 126, SPR1_PAINTER, 5 | S_BANK1, NPC_PAINTER },
};
static const hotspot_t rue_hotspots[] = {
    { 11, 11, 8, 1, DLG_RU_BAKERY },
    {  7, 12, 1, 2, DLG_RU_LAMP },
    { 16, 12, 3, 3, DLG_RU_COLUMN },
    {  0, 11, 2, 1, DLG_GR_DOOR },
};
static const door_t rue_doors[] = {
    { 2, 11, 3, 1, ROOM_GRENIER, 72, 112, DIR_UP },
};

/* --- place Saint-Sulpice ------------------------------------------------ */
static const npc_def_t place_npcs[] = {
    { 36, 106, SPR1_FLOWERS, 2 | S_BANK1, NPC_FLOWERS },
    { 128, 100, SPR1_LADY, 2 | S_BANK1, NPC_LADY },
    { 96, 124, SPR1_GIRL, 5 | S_BANK1, NPC_LILI },
    { 56, 128, SPR1_POET2, 1 | S_BANK1, NPC_PIPE },
};
static const hotspot_t place_hotspots[] = {
    { 11, 12, 2, 2, DLG_SECRET_LIONS },
    {  4, 11, 11, 3, DLG_PL_FOUNTAIN },
    {  0, 12, 4, 3, DLG_PL_STALL },
    { 15, 10, 5, 1, DLG_PL_TOWER },
};

/* --- before the church: the omnibus waits ------------------------------- */
static const npc_def_t eglise_npcs[] = {
    { 140, 104, SPR_DRIVER_0, 1, NPC_HESSE },
    { 96, 124, SPR1_TAXI, 4 | S_BANK1, NPC_AUTO },
    { 124, 128, SPR1_POLICE, 5 | S_BANK1, NPC_POLICE },
};
static const npc_def_t eglise2_npcs[] = {
    { 140, 104, SPR_DRIVER_0, 1, NPC_HESSE },
    { 96, 124, SPR1_TAXI, 4 | S_BANK1, NPC_AUTO },
    { 22, 124, SPR_CONDUCTOR_0, 5, NPC_CONDUCTOR },
    { 124, 128, SPR1_POLICE, 5 | S_BANK1, NPC_POLICE },
};
static const hotspot_t eglise_hotspots[] = {
    {  1, 14, 10, 1, DLG_EG_BUS },
    { 11, 14, 6, 1, TALK(NPC_HORSES) },
    { 17, 10, 3, 1, DLG_EG_CHURCH },
};
static const hotspot_t eglise2_hotspots[] = {
    {  0, 15, 1, 2, DLG_SECRET_PIGEON },
    {  1, 14, 10, 1, DLG_EG_BUS2 },
    { 11, 14, 6, 1, TALK(NPC_HORSES) },
    { 17, 10, 3, 1, DLG_EG_CHURCH },
};

/* --- the upper deck ------------------------------------------------------ */
static const npc_def_t imperiale_npcs[] = {
    { 40, 100, SPR_SINGER_0, 1, NPC_SINGER },
    { 64, 102, SPR_SINGER_0, 4, NPC_SINGER },
    { 116, 112, SPR1_PASSENGER, 1 | S_BANK1, NPC_FATMAN },
    { 140, 98, SPR_CONDUCTOR_0, 5, NPC_CONDUCTOR },
};
static const hotspot_t imperiale_hotspots[] = {
    {  3, 11, 3, 1, DLG_IM_WREATH },
    { 13, 11, 3, 1, DLG_IM_WREATH2 },
    {  0, 11, 20, 1, DLG_IM_ROOFS },
};
static const door_t imperiale_doors[] = {
    { 6, 17, 8, 1, ROOM_QUAI, 72, 100, DIR_DOWN },
};

/* --- the riverside ------------------------------------------------------- */
static const npc_def_t quai_npcs[] = {
    { 52, 98, SPR1_BOOKSELLER, 4 | S_BANK1, NPC_BOOKS },
};
static const hotspot_t quai_hotspots[] = {
    { 16, 11, 4, 1, DLG_SECRET_RIVER },
    {  9, 13, 1, 2, DLG_RU_LAMP },
    { 14, 12, 6, 3, DLG_QU_BUS },   /* the omnibus waiting on the right */
    {  5, 11, 6, 1, DLG_QU_BOXES },
    {  0, 11, 5, 1, DLG_QU_PARAPET },
    { 11, 11, 5, 1, DLG_QU_RIVER },
};

/* --- faubourg Saint-Martin ---------------------------------------------- */
static const npc_def_t faubourg_npcs[] = {
    { 144, 112, SPR_DRIVER_0, 1, NPC_HESSE },
    { 140, 132, SPR1_TAXI, 1 | S_BANK1, NPC_CABBIE },
    { 24, 134, SPR1_DOG, 4 | S_BANK1, NPC_DOG },
};
static const npc_def_t faubourg2_npcs[] = {
    { 144, 112, SPR_DRIVER_0, 1, NPC_HESSE },
    { 140, 132, SPR1_TAXI, 1 | S_BANK1, NPC_CABBIE },
};
static const hotspot_t faubourg_hotspots[] = {
    {  0, 11, 4, 1, DLG_FB_GATE },
    {  4, 15, 10, 1, DLG_FB_BUS },
    { 14, 15, 4, 1, TALK(NPC_HORSES) },
    { 18, 14, 2, 1, DLG_SECRET_POSTER },
};
static const hotspot_t faubourg2_hotspots[] = {
    {  0, 11, 4, 1, DLG_FB_GATE },
    {  4, 15, 14, 1, DLG_FB_BUS2 },
    { 18, 14, 2, 1, DLG_SECRET_POSTER },
};
static const door_t faubourg_doors[] = {
    { 0, 11, 3, 1, ROOM_COUR, 72, 116, DIR_UP },
};

/* --- the carter's yard --------------------------------------------------- */
static const npc_def_t cour_npcs[] = {
    { 76, 84, SPR1_CARTER, 5 | S_BANK1, NPC_CARTER },
};
static const hotspot_t cour_hotspots[] = {
    { 13, 12, 6, 1, DLG_CO_HAY },
    {  1, 13, 6, 1, DLG_SECRET_TROUGH },
    {  0, 9, 20, 1, DLG_CO_STABLE },
};
static const door_t cour_doors[] = {
    { 6, 17, 8, 1, ROOM_FAUBOURG, 6, 100, DIR_DOWN },
};

/* --- rue d'Allemagne ----------------------------------------------------- */
static const npc_def_t allemagne_npcs[] = {
    { 0, 0, 0, 0, 0 },     /* unused (the baker is inside his shop) */
};
static const hotspot_t allemagne_hotspots[] = {
    {  9, 12, 1, 2, DLG_SECRET_LADDER },
    { 11, 11, 3, 1, DLG_AL_BAKERY },
    { 16, 11, 3, 1, DLG_AL_BAKERY },
    {  0, 11, 4, 1, DLG_AL_BISTRO },
    {  6, 11, 3, 1, DLG_AL_BISTRO },
};
static const door_t allemagne_doors[] = {
    { 4, 11, 2, 1, ROOM_BISTRO, 72, 116, DIR_UP },
    { 14, 11, 2, 1, ROOM_BOULANGERIE, 72, 116, DIR_UP },
};

/* --- the bakery ---------------------------------------------------------- */
static const npc_def_t boulangerie_npcs[] = {
    { 72, 88, SPR1_BAKER, 3 | S_BANK1, NPC_BAKER },
};
static const hotspot_t boulangerie_hotspots[] = {
    {  0, 10, 8, 1, DLG_BK_SHELVES },
    { 13, 10, 7, 1, DLG_BK_SHELVES },
    { 11, 10, 2, 1, DLG_BK_SCALE },     /* the brass scale, beside the baker */
    {  1, 12, 5, 3, DLG_BK_FLOUR },
};
static const door_t boulangerie_doors[] = {
    { 8, 17, 4, 1, ROOM_ALLEMAGNE, 112, 100, DIR_DOWN },
};

/* --- the bistro ---------------------------------------------------------- */
static const npc_def_t bistro_npcs[] = {
    { 52, 80, SPR1_PATRON, 3 | S_BANK1, NPC_PATRON },
    { 124, 80, SPR1_PIANIST, 1 | S_BANK1, NPC_VELVET },
    { 100, 116, SPR_DRIVER_0, 1, NPC_HESSE },
};
static const hotspot_t bistro_hotspots[] = {
    {  2, 12, 3, 2, DLG_SECRET_SLEEPER },
    {  0, 9, 3, 1, DLG_BI_COUNTER },
    {  3, 9, 3, 1, DLG_BI_SIPHON },
    {  9, 9, 2, 1, DLG_BI_ABSINTHE },   /* beside the patron */
    { 11, 9, 2, 1, DLG_SECRET_MIRROR },
    { 13, 9, 7, 1, DLG_BI_PIANO },
};
static const door_t bistro_doors[] = {
    { 8, 17, 4, 1, ROOM_ALLEMAGNE, 36, 100, DIR_DOWN },
};

/* --- the depot ----------------------------------------------------------- */
static const npc_def_t depot_npcs[] = {
    { 104, 118, SPR_DRIVER_0, 1, NPC_HESSE },
    { 16, 134, SPR1_JOURNALIST, 2 | S_BANK1, NPC_COLUMNIST },
    { 136, 134, SPR1_TAXI, 4 | S_BANK1, NPC_AUTO },
};
static const hotspot_t depot_hotspots[] = {
    { 12, 14, 6, 1, DLG_DE_HORSES },
    {  0, 12, 2, 1, DLG_SECRET_STAR },
    {  2, 12, 9, 1, DLG_DE_BUS },
    {  1, 14, 11, 1, DLG_DE_TABLE },
    { 11, 12, 1, 1, DLG_DE_SHED },
    { 12, 12, 8, 1, DLG_DE_SHED },
};

#define N(a) (sizeof(a) / sizeof(a[0]))
/* exits: { down, up, left, right } */
const room_def_t rooms[ROOM_COUNT] = {
    /* ROOM_GRENIER */
    { grenier_npcs, N(grenier_npcs), grenier_hotspots, N(grenier_hotspots), grenier_doors, N(grenier_doors),
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_RAIN },
    /* ROOM_RUE */
    { rue_npcs, N(rue_npcs), rue_hotspots, N(rue_hotspots), rue_doors, N(rue_doors),
      { NO_EXIT, NO_EXIT, NO_EXIT, ROOM_PLACE }, AMBIENCE_STREET },
    /* ROOM_PLACE */
    { place_npcs, N(place_npcs), place_hotspots, N(place_hotspots), 0, 0,
      { NO_EXIT, NO_EXIT, ROOM_RUE, ROOM_EGLISE }, AMBIENCE_FOUNTAIN },
    /* ROOM_EGLISE */
    { eglise_npcs, N(eglise_npcs), eglise_hotspots, N(eglise_hotspots), 0, 0,
      { NO_EXIT, NO_EXIT, ROOM_PLACE, NO_EXIT }, AMBIENCE_CROWD },
    /* ROOM_EGLISE2 */
    { eglise2_npcs, N(eglise2_npcs), eglise2_hotspots, N(eglise2_hotspots), 0, 0,
      { NO_EXIT, NO_EXIT, ROOM_PLACE, NO_EXIT }, AMBIENCE_CROWD },
    /* ROOM_IMPERIALE */
    { imperiale_npcs, N(imperiale_npcs), imperiale_hotspots, N(imperiale_hotspots), imperiale_doors, N(imperiale_doors),
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_HOOVES },
    /* ROOM_QUAI */
    { quai_npcs, N(quai_npcs), quai_hotspots, N(quai_hotspots), 0, 0,
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_RIVER },
    /* ROOM_FAUBOURG */
    { faubourg_npcs, N(faubourg_npcs), faubourg_hotspots, N(faubourg_hotspots), faubourg_doors, N(faubourg_doors),
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_CROWD },
    /* ROOM_FAUBOURG2 */
    { faubourg2_npcs, N(faubourg2_npcs), faubourg2_hotspots, N(faubourg2_hotspots), faubourg_doors, N(faubourg_doors),
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_CROWD },
    /* ROOM_COUR */
    { cour_npcs, N(cour_npcs), cour_hotspots, N(cour_hotspots), cour_doors, N(cour_doors),
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_HOOVES },
    /* ROOM_ALLEMAGNE */
    { allemagne_npcs, 0, allemagne_hotspots, N(allemagne_hotspots), allemagne_doors, N(allemagne_doors),
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_STREET },
    /* ROOM_BISTRO */
    { bistro_npcs, N(bistro_npcs), bistro_hotspots, N(bistro_hotspots), bistro_doors, N(bistro_doors),
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_CAFE },
    /* ROOM_DEPOT */
    { depot_npcs, N(depot_npcs), depot_hotspots, N(depot_hotspots), 0, 0,
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_HOOVES },
    /* ROOM_BOULANGERIE */
    { boulangerie_npcs, N(boulangerie_npcs), boulangerie_hotspots, N(boulangerie_hotspots), boulangerie_doors, N(boulangerie_doors),
      { NO_EXIT, NO_EXIT, NO_EXIT, NO_EXIT }, AMBIENCE_CAFE },
};
