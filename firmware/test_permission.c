#include "permission.h"
#include <assert.h>
#include <stdio.h>
int main(void){
 struct pack_report p={.sample_ms=0xffffffff,.valid=true,.explicit_allow=true,
 .contact_closed=true,.cells_ok=true,.temperatures_ok=true,.regen_off=true};
 assert(!daly_live_mask());
 for(unsigned a=0;a<=50000;a++){
    p.allowed_ma=a;
    unsigned m=grant_mask(0,&p);
    unsigned n=__builtin_popcount(m);
    assert(n<=6 && (!n || n*4000+1000<=a));
    assert(a<25000 || m==63);
 }
 assert(!grant_mask(100,&p));
 p.net_ma=24000;assert(!grant_mask(0,&p));p.net_ma=0;
#define CHECK(x) p.x=false;assert(!grant_mask(0,&p));p.x=true
 CHECK(valid);CHECK(explicit_allow);CHECK(contact_closed);CHECK(cells_ok);
 CHECK(temperatures_ok);CHECK(regen_off);
 puts("50001 allowances and gateway inhibits passed");
}
