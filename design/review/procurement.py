import csv,re
from pathlib import Path
here=Path(__file__).parent
parts={
'U1':('LM5122MH/NOPB','https://www.ti.com/lit/ds/symlink/lm5122.pdf','Verify PWP20 thermal land and gate supply loss'),
'R1':('WSL25128L000FEA','https://www.digikey.com/en/products/detail/vishay-dale/WSL25128L000FEA/713490','Two-terminal, not four-terminal. Verify separate sense takeoffs and fault pulse energy'),
'R12':('WSL2512R0100FEA','https://www.digikey.com/en/products/detail/vishay-dale/WSL2512R0100FEA/713493','Verify thermal drift and sense takeoffs'),
'C43':('C1206C331J2GACTU','https://www.digikey.com/en/products/detail/kemet/C1206C331J2GACTU/2215688','200 V 330 pF. Verify dV/dt and RMS current'),
'R48':('CRM2512-FX-6R80ELF','https://www.mouser.com/en/c/passive-components/resistors/?q=CRM2512-FX-6R80ELF','Require repetitive pulse curve at actual switching rate and film temperature'),
'L1':('1140-101K-RC','https://www.digikey.com/en/products/detail/bourns-inc/1140-101K-RC/774917','10.5 A rated, 20.6 A saturation listing. Verify hot inductance, core loss and restraint')}
for j in ['J3','J4']:
 parts[j]=('1715022','https://www.phoenixcontact.com/en-us/products/printed-circuit-board-terminal-mkds-15-2-1715022','Confirm 5 mm pitch, conductor range, drill, torque and strain relief')
with open(here/'../pcb/kicad/components.csv') as f,open(here/'qualification.csv','w') as out:
 w=csv.writer(out); w.writerow(['Ref','CAD','Footprint','Candidate','Source','Disposition','Required check'])
 for r,v,fp,_ in list(csv.reader(f))[1:]:
  pn,url,check=parts.get(r,('','','Select order code and check rating, land pattern and tolerance'))
  if r in ('F1','F2'):check='Clip only. Require cable ampacity, prospective DC fault current, time-current and interrupt rating'
  elif not pn and r.startswith(('U','D','Q','TH')):pn=v;check='Confirm package, pin order, SOA and temperature limits'
  elif r in ['C37','C38','C39','C40','C41','C42']:pn=v.split()[0];check='Check pitch, retention, ripple, ESR over temperature and aging'
  w.writerow([r,v,fp,pn,url,'HOLD',check])
