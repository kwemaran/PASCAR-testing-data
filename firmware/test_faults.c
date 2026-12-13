#include "tracker.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
    struct observation good={.pv_mv_div10=4500,.pv_ma=6100,.bus_mv_div10=7200,
        .pack_mv_div10=7200,.allocation_ma=4000,.permission=true,.samples_valid=true,
        .thermal_ok=true,.contact_confirmed=true};
    for(int i=0;i<11;i++){
        struct tracker s;
        tracker_reset(&s);
        assert(tracker_step(&s,&good).request);
        struct observation x=good;
        switch(i){
        case 0:x.bus_mv_div10=0;break;
        case 1:x.pv_ma=65535;break;
        case 2:x.branch_ma=4001;break;
        case 3:x.bus_mv_div10=8240;break;
        case 4:x.pack_mv_div10=8240;break;
        case 5:x.local_trip=true;break;
        case 6:x.thermal_ok=false;break;
        case 7:x.contact_confirmed=false;break;
        case 8:x.samples_valid=false;break;
        case 9:x.now_ms=x.grant_ms=76;break;
        case 10:x.now_ms=x.sample_ms=101;break;
        }
        struct command cmd=tracker_step(&s,&x);
        assert(!cmd.request && !cmd.arm_edge && !cmd.dac_code);
        assert(!tracker_step(&s,&good).request);
        tracker_reset(&s);assert(tracker_step(&s,&good).request);
    }
    puts("11 fault and rearm cases passed");
}
