/* Build alongside the production control core. Times straddle uint32_t wrap. */
#include "../../firmware/tracker.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
    unsigned cases = 0;
    for (unsigned mask = 0; mask < 64; ++mask) {
        for (unsigned age = 0; age <= 201; ++age) {
            unsigned granted = 0;
            for (unsigned board = 0; board < 6; ++board) {
                struct tracker s;
                tracker_reset(&s);
                struct observation o = { .now_ms = 25, .grant_ms = 25u-age,
                    .sample_ms = 25, .pv_mv_div10 = 4500, .bus_mv_div10 = 7200,
                    .pack_mv_div10 = 7200, .pv_ma = 6000, .allocation_ma = 4000,
                    .contact_confirmed=true,.samples_valid = true, .thermal_ok = true, .permission = true };
                o.grant_ms = o.now_ms;
                assert(tracker_step(&s, &o).arm_edge);
                o.grant_ms = o.now_ms-age;
                o.permission = (mask & (1u<<board)) != 0;
                struct command c = tracker_step(&s,&o);
                assert(c.request == (o.permission && age <= 100));
                granted += c.request * 4000u;
            }
            assert(granted <= 24000u);
            ++cases;
        }
    }
    printf("%u six-board permission combinations passed\n",cases);
    struct tracker s;
    tracker_reset(&s);
    struct observation o = { .pv_mv_div10=4500, .bus_mv_div10=7200,
        .pack_mv_div10=7200, .pv_ma=6000, .allocation_ma=4000, .contact_confirmed=true,.samples_valid=true,
        .permission=true, .thermal_ok=true };
    assert(tracker_step(&s,&o).request);
    o.now_ms=o.sample_ms=100;
    /* Open contactor, bus still energized and old grant still fresh. */
    o.contact_confirmed=false;
    assert(!tracker_step(&s,&o).request);
    puts("Explicit contact loss inhibits despite cached grant and live bus.");
}
