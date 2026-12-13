#ifndef PASCAR_TRACKER_H
#define PASCAR_TRACKER_H
#include <stdint.h>
#include <stdbool.h>

enum tracker_mode { INHIBITED, TRACKING, LIMITED, VOLTAGE_LIMITED, FAULT };
struct observation {
    uint32_t now_ms, sample_ms, grant_ms;
    uint16_t pv_mv_div10, bus_mv_div10, pack_mv_div10;
    uint16_t pv_ma, branch_ma, allocation_ma;
    bool contact_confirmed, samples_valid, permission, thermal_ok, local_trip;
};
struct tracker {
    enum tracker_mode mode;
    uint16_t target_mv_div10;
    int8_t direction;
    uint32_t previous_mw, last_step_ms;
    bool has_previous, fault_latched;
};
struct command {
    bool request, arm_edge;
    uint16_t dac_code;
};
void tracker_reset(struct tracker *state);
struct command tracker_step(struct tracker *state, const struct observation *in);
#endif
