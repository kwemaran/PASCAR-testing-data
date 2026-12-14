#include "link.h"
#include <assert.h>
#include <stdio.h>
int main(void){
 unsigned n=0,on=0;
 for(unsigned mask=0;mask<64;mask++)
 for(unsigned age=0;age<=101;age++)
 for(unsigned connected=0;connected<2;connected++)
 for(unsigned node=1;node<=6;node++){
    struct listener r={0};struct tracker s;tracker_reset(&s);
    uint8_t b[8]={0x11,1,0,0,0,255,0,0};
    b[7]=check8(b);receive_grant(&r,0,8,b);
    b[1]=2;b[3]=mask;b[5]=(uint8_t)~mask;b[7]=check8(b);
    receive_grant(&r,10,8,b);
    struct observation o={.now_ms=10+age,.sample_ms=10+age,.pv_mv_div10=4500,
        .bus_mv_div10=7200,.pack_mv_div10=7200,.pv_ma=5500,
        .samples_valid=true,.thermal_ok=true,.contact_confirmed=connected};
    struct command c=linked_step(&r,node,&s,o);
    bool expected=false;
#ifdef PASCAR_EMULATOR_ONLY
    expected=connected && age<=90 && (mask&(1u<<(node-1)));
#endif
    assert(c.request==expected && c.arm_edge==expected);
    if(!expected)assert(!c.dac_code);
    on+=c.request;n++;
 }
 printf("%u valid team-frame combinations, %u requests\n",n,on);
}
