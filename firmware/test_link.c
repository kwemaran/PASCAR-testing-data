#include "link.h"
#include <assert.h>
#include <stdio.h>
int main(void){
 struct pack_report p={.valid=true,.explicit_allow=true,.contact_closed=true,
    .cells_ok=true,.temperatures_ok=true,.regen_off=true,.sample_ms=20};
 struct observation o={.contact_confirmed=true,.pv_mv_div10=4500,.bus_mv_div10=7200,
    .pack_mv_div10=7200,.samples_valid=true,.thermal_ok=true,.now_ms=40,.sample_ms=40};
 struct listener r={0};uint8_t b[8];struct tracker t;
 encode_grant(b,65535,20,&p); receive_grant(&r,20,8,b);
 p.allowed_ma=25000;encode_grant(b,0,40,&p);
 for(int j=0;j<64;j++){
    struct listener f=r;b[j/8]^=1<<(j%8);receive_grant(&f,40,8,b);
    assert(f.blocked);b[j/8]^=1<<(j%8);
 }
 receive_grant(&r,40,8,b);assert(!r.blocked);
 for(int i=0;i<=7;i++){
    tracker_reset(&t);bool req=linked_step(&r,i,&t,o).request;
#ifdef PASCAR_EMULATOR_ONLY
    assert(req==(i>=1 && i<=6));
#else
    assert(!req);
#endif
 }
 struct listener replay=r;receive_grant(&replay,41,8,b);assert(replay.blocked);
 tracker_reset(&t);o.contact_confirmed=false;assert(!linked_step(&r,1,&t,o).request);
 o.contact_confirmed=true;o.now_ms=o.sample_ms=r.origin+91;
 assert(!linked_step(&r,1,&t,o).request && r.blocked);
 puts("Link corruption, sequence wrap, replay, origin age and node checks passed");
}
