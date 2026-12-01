"""Generate the mechanical study board and screen first-order enclosure heat/load dump."""
from pathlib import Path
from math import sqrt
import csv
from uuid import NAMESPACE_URL, uuid5

ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 90, 65
MARGIN = 5
DRILL = 3.2


def uid(name):
    return str(uuid5(NAMESPACE_URL, "pascar/envelope/" + name))


def main():
    corners = [(0, 0), (WIDTH, 0), (WIDTH, HEIGHT), (0, HEIGHT)]
    board = ['(kicad_pcb (version 20240108) (generator "pcbnew")',
             '(general (thickness 1.6)) (paper "A4")',
             '(layers (0 "F.Cu" signal) (31 "B.Cu" signal) (36 "B.SilkS" user "b.silkscreen") (37 "F.SilkS" user "f.silkscreen") (44 "Edge.Cuts" user))',
             '(setup (pad_to_mask_clearance 0))']
    for i, (x, y) in enumerate(corners):
        a, b = corners[(i + 1) % 4]
        board.append(f'(gr_line (start {x} {y}) (end {a} {b}) (stroke (width 0.05) (type default)) (layer "Edge.Cuts") (uuid "{uid(str(i))}"))')
    for i, (x, y) in enumerate([(MARGIN, MARGIN), (WIDTH-MARGIN, MARGIN),
                                (MARGIN, HEIGHT-MARGIN), (WIDTH-MARGIN, HEIGHT-MARGIN)]):
        assert min(x, WIDTH-x, y, HEIGHT-y) > DRILL/2
        board.append(f'(footprint "PASCAR:MechanicalHole" (layer "F.Cu") (uuid "{uid(f"hole{i}")}") (at {x} {y}) (attr exclude_from_pos_files exclude_from_bom) (pad "" np_thru_hole circle (at 0 0) (size {DRILL} {DRILL}) (drill {DRILL}) (layers "*.Cu" "*.Mask") (uuid "{uid(f"pad{i}")}")))')
    board.append('(gr_text "MECHANICAL STUDY ONLY" (at 45 32.5) (layer "F.SilkS") (effects (font (size 2 2) (thickness 0.3))))\n)')
    (ROOT / "mechanical-study.kicad_pcb").write_text('\n'.join(board)+'\n')
    with (ROOT / "disconnect-screen.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["effective_cap_uF","continued_input_us","initial_V","final_V"])
        for cap in (20, 47, 100):
            for delay in (0, 10, 50, 100):
                # Conservative scenario: all initial magnetic energy plus continued
                # input reaches the capacitor; no sink, clamp, or parasitic spikes.
                energy = 0.5 * 100e-6 * 7.4**2 + 276 * delay * 1e-6
                voltage = sqrt(84**2 + 2*energy/(cap*1e-6))
                assert voltage >= 84
                writer.writerow([cap, delay, 84, round(voltage, 2)])


if __name__ == "__main__":
    main()
