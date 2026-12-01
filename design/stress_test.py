"""Reproduce the steady-state electrical envelope; run with Python 3."""
import itertools
import json
import math
from collections import Counter
from pathlib import Path
from unittest.mock import patch

import boost_model as model


def check_cycle(vin, bus, amps, result):
    """Independent midpoint integration of instantaneous copper and FET I²R loss."""
    duty, valley, peak, output = result
    heat = 0
    for start, volts, resistance, fraction in [
        (valley, vin, model.R_ON, duty),
        (peak, vin - bus, model.R_OFF, 1 - duty),
    ]:
        for index in range(64):
            time = fraction * model.PERIOD * (index + 0.5) / 64
            current = model.interval(start, volts, resistance, time)
            heat += fraction / 64 * resistance * current**2
    imbalance = abs(vin * amps - bus * output - heat)
    if imbalance > 0.001 or not 0 < output <= amps or not valley < amps < peak:
        raise RuntimeError(f"Energy/current check failed: {vin}, {bus}, {amps}, {imbalance}")
    return imbalance


def main():
    profile = json.loads(Path(__file__).with_name("m65a-pack.json").read_text())
    series = profile["series_groups"]
    buses = [50, profile["bench_low_bus_V"], series * profile["cell_nominal_V"],
             series * profile["cell_charge_V"]]
    rows = []
    counts = Counter()
    for vin, bus, amps, inductance, frequency, rscale in itertools.product(
        (30, 38, 45, 48, 53.6), buses, (0.1, 0.5, 1, 3, 6, 6.42),
        (80, 100, 120), (135, 150, 165), (1, 1.5)
    ):
        # Independent stiff-source stresses; some pairs exceed the real PV power curve.
        peak = residual = None
        with patch.multiple(model, INDUCTANCE=inductance*1e-6, PERIOD=1/(frequency*1000),
                            R_ON=0.035*rscale, R_OFF=0.040*rscale):
            if vin >= bus:
                status = "no boost headroom"
            else:
                try:
                    result = model.solve(vin, bus, amps)
                except model.DiscontinuousCurrent:
                    status = "outside positive CCM"
                else:
                    residual = check_cycle(vin, bus, amps, result)
                    peak = result[2]
                    status = "CCM checked"
        counts[status] += 1
        rows.append([vin, bus, amps, inductance, frequency, rscale, status,
                     round(peak, 5) if peak is not None else "",
                     round(residual, 8) if residual is not None else ""])
    model.write_csv("boost-stress.csv", ["pv_V", "bus_V", "input_A", "L_uH", "f_kHz",
                    "resistance_multiplier", "classification", "peak_A", "energy_residual_W"], rows)
    valid = [row for row in rows if row[6] == "CCM checked"]
    print(len(rows), dict(counts), "highest peak A:", max(row[7] for row in valid),
          "largest power residual W:", max(row[8] for row in valid))


if __name__ == "__main__":
    main()
