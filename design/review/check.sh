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
# Challenge the boundary on a disposable copy. Keep it out of the release geometry.
tmp=$(mktemp -d)
cp -R . "$tmp/board"
sed -i 's/min 1.0mm/min 10.0mm/' "$tmp/board/$p.kicad_dru"
kicad-cli pcb drc -o "$o/can-positive-control.txt" "$tmp/board/$p.kicad_pcb"
grep -m1 '10.0000 mm' "$o/can-positive-control.txt"
cp "$p.kicad_dru" "$tmp/board/"
echo '(rule "Exploratory 0.6mm all copper" (constraint clearance (min 0.6mm)))' >> "$tmp/board/$p.kicad_dru"
kicad-cli pcb drc -o "$o/sensitivity.txt" "$tmp/board/$p.kicad_pcb"
grep -m3 '0.6000 mm' "$o/sensitivity.txt" || true
