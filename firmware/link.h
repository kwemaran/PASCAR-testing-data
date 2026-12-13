#ifndef PASCAR_LINK_H
#define PASCAR_LINK_H
#include "tracker.h"
#include "permission.h"
/* Team bus only. No DALY wire format implied. Reset the receiver only with
 * the branch inhibited. Sender and receiver share a sequence per session. */
struct listener { uint16_t seq; uint32_t origin; bool seen, blocked; unsigned mask; };
static inline uint8_t check8(const uint8_t *p) {
    uint8_t crc=0xff;
    for(unsigned i=0;i<7;i++) {
        crc^=p[i];
        for(int j=0;j<8;j++)crc=(uint8_t)((crc<<1)^((crc&128)?0x1d:0));
    }
    return crc;
}
static inline void encode_grant(uint8_t b[8],uint16_t seq,uint32_t now,const struct pack_report *p) {
    unsigned mask=daly_live_mask();
#ifdef PASCAR_EMULATOR_ONLY
    mask=grant_mask(now,p);
#endif
    b[0]=0x11;b[1]=seq;b[2]=seq>>8;b[3]=mask;
    b[4]=mask && p ? now-p->sample_ms : 0;
    b[5]=(uint8_t)~mask;b[6]=0;
    b[7]=check8(b);
}
static inline void receive_grant(struct listener *r,uint32_t now,unsigned dlc,const uint8_t *b){
    if(r->blocked)return;
    if(!b || dlc!=8 || b[0]!=0x11 || b[3]>63 || b[4]>90 ||
       (b[5]^b[3])!=255 || b[6] || b[7]!=check8(b)){
        r->blocked=true;return;
    }
    uint16_t seq=b[1]+256u*b[2];
    if((!r->seen && b[3]) || (r->seen && ((uint16_t)(seq-r->seq)!=1 || now-r->origin>90))){
        r->blocked=true;return;
    }
    r->seq=seq;r->seen=true;r->mask=b[3];r->origin=now-b[4];
}
static inline struct command linked_step(struct listener *r, unsigned node,struct tracker *s,struct observation o){
    if(r->seen && o.now_ms-r->origin>90)r->blocked=true;
    o.permission=r->seen && !r->blocked && node>=1 && node<=6 && (r->mask&(1u<<(node-1)));
#ifndef PASCAR_EMULATOR_ONLY
    o.permission=false;
#endif
    o.grant_ms=r->origin;o.allocation_ma=o.permission?4000:0;
    if(r->blocked)o.local_trip=true;
    return tracker_step(s,&o);
}
#endif
