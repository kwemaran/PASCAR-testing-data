"""Sensitivity screens. No physical measurements or hardware approval."""
import csv
from pathlib import Path
base=Path(__file__).parent
def rows(file):
 with (base/file).open() as f:return list(csv.DictReader(f))
dump=rows('dump.csv')
for delay in (25,50,100):
 a=[float(x['peak_V']) for x in dump if float(x['ESR_ohm'])<=.01 and float(x['us'])<=delay]
 print('dump <=10mOhm through',delay,'us',len(a),max(a),sum(v>83.52 for v in a))
ring=[x for x in rows('ringing.csv') if float(x['R_ohm'])==6.8]
for i in (3,6.42,9,11.5):
 a=[float(x['peak_V']) for x in ring if float(x['initial_A'])==i]
 print('ring',i,'A',len(a),sum(v>100 for v in a),sum(v>105 for v in a))
stress=rows('stress.csv')
with (base/'thermal-retest.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['case','part','ambient_C','assumed_K_per_W','loss_W','estimated_C','over_125'])
 for col,part,theta in [('Qlow_W','Q1',10),('D7_W','D7',20)]:
  for ambient in (25,45,60):
   for k in (theta/2,theta,theta*2):
    temps=[]
    for j,row in enumerate(stress,1):
     loss=float(row[col]);temp=ambient+k*loss;temps.append(temp)
     w.writerow([j,part,ambient,k,loss,temp,temp>125])
    if ambient==60:print(part,k,'K/W',max(temps),sum(t>125 for t in temps),'of',len(temps))
