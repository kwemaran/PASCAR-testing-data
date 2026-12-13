import math,csv,itertools
from pathlib import Path
print('threshold A',.0655/.00808,.0875/.00792)
rows=[]
for v,i,r,t,c in itertools.product([81.2,82.75,83.12848],[7.4,9,11.5],[.005,.01,.02,.03,.06],[1,5,10,25,50,100],[.001664,.00208,.002496]):
 energy=.5*.000110*i*i+350*t/1e6
 peak=math.sqrt(v*v+2*energy/c)+i*r
 budget=(.5*c*((83.52-i*r)**2-v*v)-.5*.000110*i*i)/350*1e6
 rows.append((v,i,r,t,c,peak,budget,peak>83.52))
with Path(__file__).with_name('dump.csv').open('w') as f:
 w=csv.writer(f);w.writerow('V0 I_A ESR_ohm us C_F peak_V budget_us exceeds'.split());w.writerows(rows)
a=[x for x in rows if x[2]<=.01 and x[3]<=25]
print(len(rows),sum(x[-1] for x in rows),len(a),sum(x[-1] for x in a),max(x[5] for x in a),min(x[6] for x in a))
print('L1 winding at 100C',(.025*(1+.00393*75))*(6.42**2+2**2/12))
print('U1 pass loss excluding Iq', (53.6-7.6)*2*120e-9*180000)
