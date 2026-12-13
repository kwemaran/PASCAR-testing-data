"""Reject a mismatched review archive. Not a safety approval."""
import csv,hashlib,subprocess
from pathlib import Path
here=Path(__file__).parent.resolve()
cad=here.parent/'pcb/kicad'
def rows(p):
 with p.open() as f:return list(csv.reader(f))[1:]
parts={r[0]:r[1] for r in rows(cad/'components.csv')}
assert len(parts)==129 and parts=={r[0]:r[1] for r in rows(here/'qualification.csv')}
pins={(r,num):net for net,r,num,_ in rows(cad/'pin-map.csv') if num}
for ref,expected in {'R48':['/SW','/DAMP'],'C43':['/DAMP','/PGND'],'C3':['/BST','/SW'],'J5':['/Interlocks/PERMIT_FEED','/Interlocks/PACK_LOOP_OK'],'C26':['/COMP','/FB']}.items():
 assert [pins[ref,str(i)] for i in [1,2]]==expected
assert all(pins['C'+str(i),'1']=='/BUS_INTERNAL' and pins['C'+str(i),'2']=='/PGND' for i in range(37,43))
for path,text in [('electrical-check','Errors 0  Warnings 0'),('layout-check','Found 0 DRC violations'),('layout-check','Found 0 unconnected pads')]:
 assert text in (cad/'verification'/(path+'.txt')).read_text()
for p in [cad/'PCB-review.pdf',cad/'PASCAR-MPPT-review.pdf']:assert p.read_bytes().startswith(b'%PDF')
assert len(list((here/'REVIEW-ONLY').glob('*.g?l')))>0
paths=[*cad.glob('*.kicad_sch'),*cad.glob('*.kicad_pcb'),*cad.glob('*.pdf'),*cad.glob('*.csv'),*(here/'REVIEW-ONLY').glob('*'),*(cad/'verification').glob('*.txt')]
with (here/'SHA256SUMS').open('w') as out:
 for p in sorted(paths):print(hashlib.sha256(p.read_bytes()).hexdigest(),p.relative_to(here.parent.parent),sep='  ',file=out)
print(len(paths),'review files hashed')
