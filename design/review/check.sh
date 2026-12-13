set -eu
cd "$(dirname "$0")/../pcb/kicad"
o=../../review/checks
mkdir -p "$o"
p=PASCAR-MPPT
kicad-cli version
kicad-cli sch erc -o "$o/erc.txt" "$p.kicad_sch"
kicad-cli pcb drc --schematic-parity --refill-zones -o "$o/drc.txt" "$p.kicad_pcb"
cat "$o"/*.txt
kicad-cli sch export pdf -o "$o/schematic.pdf" "$p.kicad_sch"
kicad-cli pcb export pdf --layers F.Cu,B.Cu,In1.Cu,In2.Cu,Edge.Cuts,F.Silkscreen --mode-multipage -o "$o/layout.pdf" "$p.kicad_pcb"
kicad-cli sch erc --exit-code-violations -o "$o/erc.txt" "$p.kicad_sch"
kicad-cli pcb drc --exit-code-violations --schematic-parity --refill-zones -o "$o/drc.txt" "$p.kicad_pcb"
mkdir -p "$o/REVIEW-ONLY"
kicad-cli pcb export gerbers --layers F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts -o "$o/REVIEW-ONLY/" "$p.kicad_pcb"
kicad-cli pcb export drill -o "$o/REVIEW-ONLY/" "$p.kicad_pcb"
kicad-cli pcb export pos --format csv --units mm -o "$o/REVIEW-ONLY/placement.csv" "$p.kicad_pcb"
cp components.csv pin-map.csv "$o/"
echo 'HOLD. Engineering geometry only. No fabrication, assembly or vehicle use.' > "$o/REVIEW-ONLY/HOLD.txt"
