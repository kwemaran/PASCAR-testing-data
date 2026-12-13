from pathlib import Path
import re,csv,os
os.chdir(Path(__file__).resolve().parent/'../pcb/kicad')
def prop(s,k):
 m=re.search(r'\(property "'+k+r'" "([^"]*)"',s)
 return m[1] if m else ''
sch={}
for f in Path('.').glob('*.kicad_sch'):
 for line in f.read_text().splitlines():
  if not line.startswith('(symbol (lib_id'):continue
  ref=prop(line,'Reference')
  if ref.startswith('#'):continue
  assert ref and (ref not in sch or sch[ref][:2]==(prop(line,"Value"),prop(line,"Footprint"))),ref
  sch[ref]=(prop(line,'Value'),prop(line,'Footprint'),'/' if f.stem=='PASCAR-MPPT' else '/'+f.stem+'/')
names={(r,n):name for net,r,n,name in csv.reader(open('../../review/pins-original.csv'))}
pins=[];seen=set()
for s in Path('PASCAR-MPPT.kicad_pcb').read_text().split('\n\t(footprint "')[1:]:
 s=s.split('\n\t)')[0]
 r=prop(s,'Reference')
 if r not in sch:print('PCB only',r);continue
 assert r not in seen
 seen.add(r)
 assert sch[r][:2]==(prop(s,'Value'),s.split('"')[0]),(r,sch[r],prop(s,'Value'),s[:60])
 for pad in s.split('\n\t\t(pad "')[1:]:
  pad=pad.split('\n\t\t)')[0]
  def field(k):
   m=re.search(r'\('+k+' "([^"]*)"',pad)
   return m[1] if m else ''
  pins.append((field('net'),r,pad.split('"')[0],field('pinfunction') or names.get((r,pad.split(chr(34))[0]),'')))
assert seen==sch.keys(),sch.keys()-seen
for file,header,rows in [('components','Reference,Value or MPN,Footprint,Sheet',[(r,*sch[r]) for r in sch]),('pin-map','Net,Reference,Pin,Pin function',sorted(pins))]:
 with open(file+'.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split(','));w.writerows(rows)
print(len(seen),'matched parts',len(pins),'pads')
