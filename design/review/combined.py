"""Joint sensitivity screen using existing model outputs for one tracker."""
import csv,math,itertools
from pathlib import Path
base=Path(__file__).parent
def read(name):
 with (base/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def count(rows,key,limit):return sum(float(row[key])>limit for row in rows)
thermal=read('thermal-retest')
print('full thermal',len(thermal),count(thermal,'estimated_C',125))
stress=[r for r in read('stress') if [float(r[k]) for k in ['PV_V','bus_V','I_A','Hz','L_H']]==[42,81.2,6.42,150000,.00011]]
ring=[r for r in read('ringing') if float(r['R_ohm'])==6.8 and float(r['initial_A'])==6.42]
assert len(stress)==2 and len(ring)==18
rows=[]
for s,r,t,esr,(q,d) in itertools.product(stress,ring,[5,25,50,100],[.005,.01,.03,.06],[(5,10),(10,20),(20,40)]):
 i=float(s['peak_A'])
 bus=math.sqrt(83.12848**2+(.00011*i*i+2*42*6.42*t*1e-6)/.001664)+esr*i
 # Linear tank amplitude scales with initial current. Coincident peak assumption.
 sw=bus+(float(r['peak_V'])-83.52)*i/6.42
 tq=60+q*float(s['Qlow_W'])
 td=60+d*float(s['D7_W'])
 rows.append([s['edge_sum_s'],r['nH'],r['node_pF'],t,esr,q,d,bus,sw,tq,td,bus<=83.52 and sw<=100 and max(tq,td)<=125])
with (base/'combined.csv').open('w') as f:
 w=csv.writer(f);w.writerow('edge_s nH pF delay_us ESR_ohm Q1_K_W D7_K_W bus_V SW_V Q1_C D7_C within_screens'.split());w.writerows(rows)
for a in [rows,[x for x in rows if x[3]<=25 and x[4]<=.01 and x[5]==5]]:
 print(len(a),'within',sum(x[-1] for x in a),'bus>83.52, SW>100, SW>105, Q1>125, D7>125',*[sum(x[k]>v for x in a) for k,v in [(7,83.52),(8,100),(8,105),(9,125),(10,125)]])
