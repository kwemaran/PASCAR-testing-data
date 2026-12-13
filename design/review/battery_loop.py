"""Linear sensitivity around a conducting battery branch. Ideal inner current loop."""
import math,cmath,itertools,csv
from pathlib import Path
rows=[]
for vin,io,rb,c,esr,As in itertools.product([30,42,53.6],[1,2],[.05,.2,1,5],[.001664,.002496],[.01,.06],[9,11]):
 dbar=vin/81.2
 for step in range(-400,401):
  f=10**(step/100)
  s=2j*math.pi*f
  y=1/rb+io/81.2+s*c/(1+s*c*esr)
  plant=dbar/(.008*As*y)*(1-s*.000110*io/(81.2*dbar*dbar))
  z=1/(s*330e-12+1/(100000+1/(s*220e-9)))
  # Finite 80 dB amplifier with single-pole approximation to 3 MHz GBW.
  A=1e4/(1+s/(2*math.pi*300))
  comp=(z/200000)/(1+(1+z/3000+z/200000)/A)
  gain=plant*comp*cmath.exp(-s/240000)
  if abs(gain)<=1:
   rows.append([vin,io,rb,c,esr,As,f if step>-400 else 0,(180+math.degrees(cmath.phase(gain)))%360 if step>-400 else ''])
   break
assert len(rows)==192
with Path(__file__).with_name('battery_loop.csv').open('w') as f:
 w=csv.writer(f);w.writerow('pv_V output_A dynamic_ohm bank_F ESR_ohm As crossing_Hz PM_deg'.split());w.writerows(rows)
for rb in [.05,.2,1,5]:
 a=[r[-2] for r in rows if r[2]==rb]
 print(rb,len(a),a.count(0),min(a),max(a))
