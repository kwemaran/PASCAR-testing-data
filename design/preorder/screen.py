"""Run independent disconnect energy bounds and an exploratory inter-domain DRC."""
import argparse
import csv
import itertools
import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
CAD = HERE.parent / "pcb/kicad"
ISO = ("/CAN_H", "/CAN_L", "/CAN_5V_ISO", "/CAN_GND_ISO")


def disconnect():
    rows = []
    for start, cap, amps, power, delay in itertools.product(
        (82.0, 83.0, 83.30), (160, 200, 240), (6.42, 9), (276, 350), (0, 5, 10, 25, 50)
    ):
        energy = 0.5 * 110e-6 * amps**2 + power * delay * 1e-6
        peak = math.sqrt(start**2 + 2 * energy / (cap * 1e-6))
        rows.append((start, cap, amps, power, delay, round(peak, 4), peak > 83.52))
    with (HERE / "disconnect.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("start_V", "effective_uF", "choke_A", "continued_W", "delay_us", "internal_peak_V", "above_83p52"))
        writer.writerows(rows)
    print("disconnect cases", len(rows), "above screen", sum(row[-1] for row in rows))


def isolation(cli):
    def domain(item):
        return "(" + " || ".join(f"{item}.NetName == '{net}'" for net in ISO) + ")"
    a, b = domain("A"), domain("B")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "kicad"
        shutil.copytree(CAD, work)
        rule = work / "PASCAR-MPPT.kicad_dru"
        with rule.open("a") as stream:
            stream.write(f'\n(rule "Exploratory CAN boundary" (condition "({a} && !{b}) || ({b} && !{a})") (constraint clearance (min 1.0mm)))\n')
        out = work / "audit.json"
        subprocess.run([cli, "pcb", "drc", "--schematic-parity", "--format", "json", "-o", str(out), str(work / "PASCAR-MPPT.kicad_pcb")], check=True)
        report = json.loads(out.read_text())
        findings = [v for v in report["violations"] if v["type"] == "clearance" and "1.0000 mm" in v["description"]]
        if report["violations"] and not findings:
            raise RuntimeError(report["violations"][0])
        with (HERE / "can-clearance.csv").open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(("finding", "item_A", "item_B", "x_A_mm", "y_A_mm"))
            for v in findings:
                one, two = v["items"][:2]
                writer.writerow((v["description"], one["description"], two["description"], one["pos"]["x"], one["pos"]["y"]))
        print("1 mm boundary findings", len(findings))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--kicad-cli", default="kicad-cli")
    args = parser.parse_args()
    disconnect()
    isolation(args.kicad_cli)
