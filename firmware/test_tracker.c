#include "tracker.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
    struct tracker s;
    tracker_reset(&s);
    struct observation o = {.pv_mv_div10=4500,.pack_mv_div10=7200,.bus_mv_div10=7200,
        .pv_ma=5500,.contact_confirmed=true,.samples_valid=true,.thermal_ok=true,.permission=true,.allocation_ma=4000};
    assert(tracker_step(&s,&o).arm_edge);
    assert(!tracker_step(&s,&o).arm_edge);
    o.now_ms=o.sample_ms=o.grant_ms=250;
    tracker_step(&s,&o); assert(s.target_mv_div10==4525);
    o.pv_ma=5200; o.now_ms=o.sample_ms=o.grant_ms=500;
    tracker_step(&s,&o); assert(s.target_mv_div10==4500);
    o.branch_ma=3800; tracker_step(&s,&o); assert(s.mode==LIMITED);
    o.bus_mv_div10=8190; tracker_step(&s,&o); assert(s.mode==VOLTAGE_LIMITED);
    o.allocation_ma=3000; assert(!tracker_step(&s,&o).request);
    o.allocation_ma=4000; o.grant_ms=299; assert(!tracker_step(&s,&o).request);
    o.grant_ms=500; o.sample_ms=424; assert(!tracker_step(&s,&o).request);
    o.sample_ms=500; o.permission=false; assert(!tracker_step(&s,&o).request);
    o.permission=true; o.pv_mv_div10=6100; o.pack_mv_div10=6100;
    assert(!tracker_step(&s,&o).request);
    o.pv_mv_div10=4500; o.branch_ma=4001; assert(!tracker_step(&s,&o).request);
    o.branch_ma=0; assert(!tracker_step(&s,&o).request && s.mode==FAULT);
    tracker_reset(&s);o.local_trip=true;assert(!tracker_step(&s,&o).request);
    puts("Tracker state transitions passed");
}
