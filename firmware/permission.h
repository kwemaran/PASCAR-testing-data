#ifndef PASCAR_PERMISSION_H
#define PASCAR_PERMISSION_H
#include <stdint.h>
#include <stdbool.h>
struct pack_report {
    uint32_t sample_ms;
    int32_t net_ma; /* positive into pack */
    uint32_t allowed_ma;
    bool valid, explicit_allow, contact_closed, cells_ok, temperatures_ok, regen_off;
};
/* Normalized gateway model. The real transport remains inhibited. */
static inline unsigned grant_mask(uint32_t now, const struct pack_report *r) {
    if (!r || !r->valid || !r->explicit_allow || !r->contact_closed ||
        !r->cells_ok || !r->temperatures_ok || !r->regen_off ||
        now-r->sample_ms > 100 || r->net_ma < -100000 ||
        r->net_ma >= 24000 || (r->net_ma >= 0 && (uint32_t)r->net_ma + 1000 >= r->allowed_ma))
        return 0;
    /* Reserve 1 A for modeling uncertainty. No credit for motor load. */
    unsigned budget = r->allowed_ma < 25000 ? r->allowed_ma : 25000;
    unsigned count = budget > 1000 ? (budget-1000)/4000 : 0;
    return (1u << count)-1;
}
static inline unsigned daly_live_mask(void) { return 0; }
#endif
