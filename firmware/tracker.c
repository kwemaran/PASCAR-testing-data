#include "tracker.h"
static uint16_t clamp_target(int value) {
    if (value < 3000) return 3000;
    if (value > 5800) return 5800;
    return (uint16_t)value;
}
void tracker_reset(struct tracker *s) {
    *s = (struct tracker){ .target_mv_div10 = 4500, .direction = 1 };
}
struct command tracker_step(struct tracker *s, const struct observation *o) {
    struct command cmd = {0};
    /* A severe input failure while armed requires an explicit supervised reset.
       Off-state bus is allowed below battery but must follow the PV diode path. */
    bool invalid = !o->thermal_ok || !o->samples_valid || !o->contact_confirmed ||
        o->now_ms-o->sample_ms>75 || o->now_ms-o->grant_ms>100;
    if (o->local_trip || (s->mode != INHIBITED && invalid) || (o->samples_valid &&
        (o->pv_ma > 8000 || o->bus_mv_div10 + 500 < o->pv_mv_div10 ||
         o->branch_ma > 4000 || o->pack_mv_div10 >= 8240 || o->bus_mv_div10 >= 8240)))
        s->fault_latched = true;
    if (s->fault_latched) { s->mode = FAULT; return cmd; }

    /* A reduced grant below the fixed analog branch limit requires disconnect.
       This deliberately curtails collection until a validated variable CC loop exists. */
    if (!o->contact_confirmed || !o->permission || !o->samples_valid || !o->thermal_ok ||
        o->now_ms - o->grant_ms > 100 || o->now_ms - o->sample_ms > 75 ||
        o->allocation_ma < 4000 || o->pack_mv_div10 < 6000 ||
        o->pv_mv_div10 < 2800 || o->pv_mv_div10 > 6200 ||
        o->pv_mv_div10 + 150 >= o->pack_mv_div10) {
        tracker_reset(s);
        return cmd;
    }
    bool starting = s->mode == INHIBITED;
    if (starting) {
        s->target_mv_div10 = clamp_target(o->pv_mv_div10);
        s->last_step_ms = o->now_ms;
    }
    if (o->bus_mv_div10 >= 8050 || o->pack_mv_div10 >= 8050) {
        s->mode = VOLTAGE_LIMITED;
        s->has_previous = false;
    } else if (o->branch_ma >= 3500) {
        s->mode = LIMITED;
        s->has_previous = false;
    } else {
        s->mode = TRACKING;
        if (o->now_ms - s->last_step_ms >= 250) {
            uint32_t mw = (uint32_t)o->pv_mv_div10 * o->pv_ma / 100;
            if (s->has_previous && mw + 150 < s->previous_mw)
                s->direction = -s->direction;
            uint16_t next = clamp_target(s->target_mv_div10 + 25 * s->direction);
            if (next == s->target_mv_div10) s->direction = -s->direction;
            s->target_mv_div10 = next;
            s->previous_mw = mw;
            s->has_previous = true;
            s->last_step_ms = o->now_ms;
        }
    }
    cmd.request = true;
    cmd.arm_edge = starting;
    /* 41:1 PV divider, DAC full scale 3.3 V. */
    cmd.dac_code = ((uint32_t)s->target_mv_div10 * 4095 + 6765) / 13530;
    return cmd;
}
