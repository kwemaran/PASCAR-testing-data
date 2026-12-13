"""Sensitivity calculations only. Units in CSV headers."""
import csv,math,itertools,os
from pathlib import Path
os.chdir(Path(__file__).parent)
def write(name,header,rows):
 with open(name+'.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(rows)
def divider(v,d,r,t):
 return [(v+s*d)*(1+r*(1+s*t)/(1-s*t)) for s in (-1,1)]
for top in [202,200]:
 print('CV',top,divider(1.2,.012,top/3,.001))
trip=divider(2.5,.009,32.1,.0005)
print('OVP',trip)
for top in [33.2,35.7]:
 print('CC nominal, high',16.5/(1+top/10),
 (3.3*1.03/(1+top*.999/10.01)+.005)/(19.8*.0099))
rows=[]
for v,c,i,p,t,r in itertools.product([82,83,83.3,trip[1]],[1664,2080,2496],[6.42,9],[276,350],[0,5,10,25,50,100],[0,.01,.03,.06]):
 peak=math.sqrt(v*v+(110e-6*i*i+2*p*t*1e-6)/(c*1e-6))+r*i
 rows.append([v,c,i,p,t,r,peak,peak>83.52])
write('disconnect','start_V C_uF peak_A power_W delay_us ESR_ohm screen_V over',rows)
for data in [rows,[a for a in rows if a[0]<=83.3 and a[4]<=50 and a[5]==0],[a for a in rows if a[0]==trip[1] and a[4]<=25 and a[5]<=.01]]:
 print('disconnect n, over, max',len(data),sum(a[-1] for a in data),max(a[-2] for a in data))
rows=[]
for l,i,t in itertools.product([10,30,60,100],[6,9],[10,25,50,100]):
 rows.append([l,i,t,83.52+l*i/t])
write('spikes','loop_nH A fall_ns Vds_V',rows)
print('peak inductive',max(a[-1] for a in rows))
rows=[]
for vin,v,i,f,L,tr in itertools.product([30,42,53.6],[60,81.2],[3,6.42],[120e3,150e3,180e3],[90e-6,110e-6],[50e-9,150e-9]):
 d=1-vin/v; ripple=vin*d/L/f; rms2=i*i+ripple**2/12
 out=min(3.61,vin*i/v)
 rhp=(v/out)*(1-d)**2/(2*math.pi*L)
 q=rms2*d*.022+.5*v*i*tr*f
 rows.append([vin,v,i,f,L,tr,ripple,i+ripple/2,rhp,q,65/q,2*120e-9*7.6*f,out*1.1])
write('stress','PV_V bus_V I_A Hz L_H edge_sum_s ripple_pp_A peak_A RHP_Hz Qlow_W max_K_W gates_W D7_W',rows)
print('cases min RHP, max peak, Qlow, min K/W, gates, diode',len(rows),min(a[8] for a in rows),max(a[7] for a in rows),max(a[9] for a in rows),min(a[10] for a in rows),max(a[11] for a in rows),max(a[12] for a in rows))
# TI LM5122 Eq 16, reduced CCM resistive-load plant, ideal Type II error amplifier
import cmath
rows=[]
for rc,cc,cf in [(39000,22e-9,220e-12),(100000,220e-9,330e-12)]:
 for vi,rl,C,esr,L,As in itertools.product([30,42,53.6],[40,80],[.001664,.002496],[.01,.06],[90e-6,110e-6],[9,11]):
  dp=vi/81.2
  for n in range(501):
   f=10**(n/100)
   s=2j*math.pi*f
   gm=rl*dp/(2*.008*As)*(1+s*esr*C)*(1-s*L/(rl*dp**2))/(1+s*rl*C/2)
   z=1/(s*cf+1/(rc+1/(s*cc)))
   loop=gm*z/200000*cmath.exp(-s/240000)
   if abs(loop)<=1:
    rows.append([rc,cc,cf,vi,rl,C,esr,L,As,f,(180+math.degrees(cmath.phase(loop)))%360])
    break
  else:raise ArithmeticError
 a=[x for x in rows if x[0]==rc]
 print('RC, n, crossover range Hz, min modeled phase margin',rc,len(a),min(x[-2] for x in a),max(x[-2] for x in a),min(x[-1] for x in a))
write('loop','R_ohm C_F Cf_F Vin_V Rload_ohm Cout_F ESR_ohm L_H As crossing_Hz PM_deg',rows)
