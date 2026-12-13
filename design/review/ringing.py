"""Post-commutation small-signal tank. No MOSFET or board extraction."""
import csv,itertools,math
from pathlib import Path
def peak(L,C,I,R,Cs,dt):
 # implicit midpoint update, v and w relative to settled bus
 i,v,w=I,0.,0.
 h=dt/2
 g=1/(R+h/Cs) if Cs else 0
 a=h/L/(1+.08*h/L)
 best=0
 for k in range(round(300e-9/dt)):
  j=i/(1+.08*h/L)
  m=(v+h/C*(j+g*w))/(1+h/C*(a+g))
  i=2*(j-a*m)-i
  v=2*m-v
  w+=dt*g*(m-w)/Cs if Cs else 0
  best=max(v,best)
 return 83.52+best
out=[]
for L,C,I in itertools.product([5,10,20,40,60,100],[300,600,1200],[3,6.42,9,11.5]):
 for R,Cs in [(0,0),(6.8,330),(4.7,680),(3.3,1000)]:
  p,q=[peak(L*1e-9,C*1e-12,I,R,Cs*1e-12,d*1e-9) for d in (.1,.05)]
  out.append([L,C,I,R,Cs,q,abs(q-p),Cs*1e-12*83.52**2*180e3])
with Path(__file__).with_name('ringing.csv').open('w') as f:
 w=csv.writer(f);w.writerow('nH node_pF initial_A R_ohm snub_pF peak_V convergence_V cycle_W'.split());w.writerows(out)
for r in (0,6.8,4.7,3.3):
 a=[x for x in out if x[3]==r]
 print(r,'ohms, >100, >105, >150, worst V, delta V, W',*[sum(x[5]>v for x in a) for v in (100,105,150)],*[max(x[k] for x in a) for k in (5,6,7)])
assert max(x[6] for x in out)<.12
