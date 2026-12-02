/* SPDX-License-Identifier: GPL-3.0-only */
#define main navigation_test_main
#include "test_navigation.c"
#undef main
static uint32_t random_state = 0x8573737u;
static unsigned random_next(void) { random_state ^= random_state << 13; random_state ^= random_state >> 17; random_state ^= random_state << 5; return random_state; }
int main(void)
{
    struct panel p = {.sound = {.tempo = 118, .master = 64}};
    init_map(&p); select_preset(&p, 0);
#ifdef ELITE_PERCUSSION_727
    p.layer_available = 1;
#endif
    for (unsigned i = 0; i < 100000; i++) {
        unsigned choice = random_next() % 5;
        if (choice == 0) tap_bt(&p);
        else if (choice == 1) tap_pad(&p, random_next() % TG_PADS);
        else if (choice == 2) deltas[random_next() % 8] = (int)(random_next() % 7) - 3;
        else {
            unsigned button = random_next() % (BTN_REC + 1u);
            fm1_in.buttons = edges = 1u << button;
            if (random_next() & 1) fm1_in.buttons |= 1u << BTN_GLOBE;
        }
        fm1_in.frames += 1u + random_next() % 150;
        read_controls(&p, TG_STEPS);
        fm1_in.buttons = edges = 0;
        read_controls(&p, TG_STEPS);
        assert(p.page <= PAGE_SYNTH_PRESETS);
        assert(p.sound.tempo >= 30 && p.sound.tempo <= 300);
        assert(p.motion_state <= MOTION_PLAYING);
        for(unsigned pad=0;pad<TG_PADS;pad++) (void)pad_color(&p,pad,0);
        if ((i % 100) == 0) {
            uint16_t pixels[VIEW_W * VIEW_H];
            draw_instrument(pixels, &p, 0, -1, 0, 0, HEADER_STOPPED);
        }
    }
    puts("PASS: 100000 deterministic panel events with periodic display rendering and sanitizer checks");
}
