from pathlib import Path
import csv,re,collections
base=Path(__file__).parent
def domain(n):
 if not n.startswith('/'):return 'unknown'
 if n in ('/CAN_H','/CAN_L','/CAN_5V_ISO','/CAN_GND_ISO'):return 'isolated'
 if n in ('/SW','/DAMP','/HO','/BST'):return 'switch'
 if n in ('/BUS_INTERNAL','/BRANCH_SENSED','/PACK_POS') or n.startswith('/Branch/') and n!='/Branch/PV_RAW':return 'bus'
 if n in ('/PV_PROTECTED','/Branch/PV_RAW','/ISENSE_N','/ISENSE_P'):return 'pv'
 if n.endswith('_MID'):return 'divider'
 return 'local'
s=(base/'../pcb/kicad/verification/sensitivity.txt').read_text()
rows=[]
for item in s.split('[clearance]:')[1:]:
 lines=item.splitlines()
 nets=[(re.findall(r'\[(.*?)\]',l) or ['?'])[0] for l in lines[2:4]]
 groups=sorted(map(domain,nets))
 rows.append([float(re.search(r'actual ([\d.]+)',lines[0])[1]),'-'.join(groups),*nets,*lines[2:4]])
with (base/'spacing.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['gap_mm','domains','a','b','feature_a','feature_b']);w.writerows(sorted(rows))
print(len(rows),collections.Counter(r[1] for r in rows))
