import re,math,csv
from pathlib import Path
here=Path(__file__).resolve().parent
s=(here/'../pcb/kicad/PASCAR-MPPT.kicad_pcb').read_text()
rows={}
for m in re.finditer(r'\(segment\s+\(start (\S+) ([^)]*)\)\s+\(end (\S+) ([^)]*)\)\s+\(width ([^)]*)\)\s+\(layer "(.*?)"\)\s+\(net "(.*?)"\)',s):
 x,y,a,b,w=map(float,m.groups()[:5])
 key=(m[7],m[6],w)
 rows[key]=rows.get(key,0)+math.hypot(a-x,b-y)
assert len(list(re.finditer(r'\(segment\s',s)))==len(list(re.finditer(r'\(segment\s+\(start',s)))
with open(here/'copper.csv','w') as f:
 writer=csv.writer(f);writer.writerow(['net','layer','width_mm','total_mm','series_mOhm_if_35um_20C'])
 for (net,layer,w),length in sorted(rows.items()):
  writer.writerow([net,layer,w,round(length,3),round(.4926*length/w,3)])
