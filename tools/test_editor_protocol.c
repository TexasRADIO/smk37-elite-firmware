/* SPDX-License-Identifier: GPL-3.0-only */
#define main navigation_test_main
#include "test_navigation.c"
#undef main
#define ELITE_BUILD 857
#ifdef ELITE_PERCUSSION_727
#define ELITE_MODEL_NUMBER 0
#else
#define ELITE_MODEL_NUMBER 1
#endif
static uint8_t request[64], reply[160];
static uint32_t request_length, reply_length;
static unsigned request_ready;
static int ota_frame_get(const uint8_t **p, uint32_t *n)
{ *p = request; *n = request_length; return request_ready; }
static void ota_frame_done(void) { request_ready = 0; }
static int ota_wire_send(const uint8_t *p, unsigned n)
{ assert(n <= sizeof reply); memcpy(reply, p, n); reply_length = n; return 1; }
#include "../board/editor_protocol.inc"

static void send(struct panel *p, unsigned type, const uint8_t *data, unsigned n)
{
    const uint8_t prefix[] = {0, 0x22, 0x24, 0x35, 5};
    memcpy(request, prefix, 5); request[5] = (uint8_t)type; request[6] = 0; request[7] = 1;
    if (n) memcpy(request + 8, data, n);
    request_length = n + 8; request_ready = 1; reply_length = 0;
    assert(editor_message(p)); assert(reply_length && !request_ready);
}
static void begin(struct panel *p)
{
    uint32_t r = editor_state.revision;
    uint8_t data[] = {(uint8_t)(r >> 21 & 127), (uint8_t)(r >> 14 & 127),
                      (uint8_t)(r >> 7 & 127), (uint8_t)(r & 127), ED_GLOBAL, 0, 7};
    send(p, ED_TX_BEGIN, data, sizeof data);
    assert(reply[6] == ED_ACK && editor_state.tx_open);
}
static void stage(struct panel *p)
{
    const uint8_t data[] = {ED_GLOBAL, 0, 0x60, 3, 0, 75}; /* master */
    send(p, ED_SET, data, sizeof data);
    assert(reply[6] == ED_APPLIED && editor_state.staged_valid);
}
int main(int argc, char **argv)
{
    struct panel p = {.sound = {.tempo = 118, .master = 64}};
    init_map(&p); select_preset(&p, 0);
    const uint8_t hello[] = {ED_PROTOCOL}, commit[] = {0, 7};
    send(&p, ED_PLAY, NULL, 0); assert(reply[6] == ED_REJECT && !p.sound.running);
    send(&p, ED_HELLO, hello, sizeof hello); assert(editor_state.connected);
    begin(&p); stage(&p);
    p.sound.master = 42; /* The musician wins a local edit made after BEGIN. */
    send(&p, ED_TX_COMMIT, commit, sizeof commit);
    assert(reply[6] == ED_CONFLICT && !editor_state.tx_open && p.sound.master == 42);
    begin(&p); stage(&p); send(&p, ED_TX_COMMIT, commit, sizeof commit);
    assert(reply[6] == ED_ACK && p.sound.master == 75 && !editor_state.tx_open);
    begin(&p); stage(&p); fm1_in.frames += 3125;
    send(&p, ED_TX_COMMIT, commit, sizeof commit);
    assert(reply[6] == ED_REJECT && !editor_state.tx_open);
    begin(&p); send(&p, ED_HELLO, hello, sizeof hello); assert(!editor_state.tx_open);
    fm1_in.frames = UINT32_MAX - 1000u;
    begin(&p); stage(&p); fm1_in.frames += 3125;
    send(&p, ED_TX_COMMIT, commit, sizeof commit); assert(reply[6] == ED_REJECT);
    assert(!editor_set_valid(ED_GLOBAL, 0, 0x3003, 128));
    assert(!editor_set_valid(ED_MIX, 4, 0x3420, 1));
    send(&p, ED_STATUS, NULL, 0);
    assert(reply[6] == ED_STATUS_REPLY && reply[9] == 1 && reply[10] == ELITE_MODEL_NUMBER);
    assert(reply_length == 44);
    send(&p, ED_STATUS, NULL, 0); assert(reply[6] == ED_REJECT && reply[9] == ED_BUSY);
    fm1_in.frames += 125;
    send(&p, ED_STATUS, NULL, 0); assert(reply[6] == ED_STATUS_REPLY);
#ifdef ELITE_PERCUSSION_727
    assert(editor_set_valid(ED_BAND_727, 7, 0x3507, 100));
    p.layer_available = p.drums_b_initialized = p.drums_b.enabled = 1;
    p.band_layer = 1;
    fm1_in.frames += 125;
    send(&p, ED_STATUS, NULL, 0); assert(reply[22] == 4); /* Ready */
    p.drums_b.cue = 1; /* A rhythm may still be queued for the bar. */
    band_layer_turn(&p, -1);
    assert(!p.drums_b.enabled && !p.drums_b.muted && !p.band_layer);
    fm1_in.frames += 125;
    send(&p, ED_STATUS, NULL, 0); assert(reply[22] == 2); /* Off, even with a pending cue */
#else
    assert(!editor_set_valid(ED_BAND_727, 7, 0x3507, 100));
    assert(!editor_set_valid(ED_MIX, 3, 0x3418, 1));
#endif
    /* Exercise truncated and unknown requests through the real adapter. */
    uint32_t random = 0x857;
    for(unsigned i=0;i<10000;i++) {
        uint8_t payload[48];
        for(unsigned j=0;j<sizeof payload;j++) { random=random*1664525u+1013904223u; payload[j]=(uint8_t)(random>>25); }
        fm1_in.frames+=125;
        send(&p, i%128, payload, i%sizeof payload);
    }
    fm1_in.frames+=125;
    send(&p, ED_STATUS, NULL, 0);
    if(argc==2) { FILE *f=fopen(argv[1],"wb"); assert(f); assert(fwrite(reply,1,reply_length,f)==reply_length); assert(!fclose(f)); }
    puts("PASS: editor local-edit conflicts, commit, lease expiry, reconnect, wrap and model bounds");
    puts("PASS: 10000 bounded malformed/unknown editor requests under sanitizers");
}
