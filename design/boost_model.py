"""Single-channel forced-CCM model with stiff input and output rails."""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analyze import POWER, chart, label, line, write_csv

FREQUENCY = 150_000
PERIOD = 1 / FREQUENCY
INDUCTANCE = 100e-6
# Illustrative hot conduction resistances, not selected components.
R_ON = 0.035  # inductor + shunt + low-side FET
R_OFF = 0.040  # inductor + shunt + high-side FET


def interval(current, voltage, resistance, duration):
    delta = -math.expm1(-resistance * duration / INDUCTANCE)
    return current + (voltage / resistance - current) * delta


def currents(vin, bus, duty):
    # Solve the periodic boundary condition i(T) = i(0) for both RL segments.
    ton = duty * PERIOD
    toff = PERIOD - ton
    intercept = interval(interval(0, vin, R_ON, ton), vin - bus, R_OFF, toff)
    valley = intercept / -math.expm1(-(R_ON * ton + R_OFF * toff) / INDUCTANCE)
    peak = interval(valley, vin, R_ON, ton)
    # Integral of L di/dt = V - Ri over each switch interval.
    rise = INDUCTANCE * (peak - valley)
    q_on = (vin * ton - rise) / R_ON
    q_off = ((vin - bus) * toff + rise) / R_OFF
    return valley, peak, (q_on + q_off) / PERIOD, q_off / PERIOD


class DiscontinuousCurrent(ValueError):
    """The positive-current CCM assumption no longer applies."""


def solve(vin, bus, amps):
    if not all(math.isfinite(x) for x in (vin, bus, amps)) or not (0 < vin < bus and amps > 0):
        raise ValueError("Expected positive input current and 0 < PV voltage < bus voltage")
    low, high = 0.0, 0.95
    for _ in range(55):
        duty = (low + high) / 2
        if currents(vin, bus, duty)[2] < amps:
            low = duty
        else:
            high = duty
    valley, peak, average, output = currents(vin, bus, duty)
    if abs(average - amps) >= 1e-6:
        raise ValueError("Requested current outside modeled duty range")
    if valley <= 0:
        raise DiscontinuousCurrent("Light-load operation requires a different conduction model")
    assert abs(interval(peak, vin - bus, R_OFF, PERIOD * (1-duty)) - valley) < 1e-8
    return duty, valley, peak, output


def main():
    pack = json.loads(Path(__file__).with_name("m65a-pack.json").read_text())
    nominal = pack["series_groups"] * pack["cell_nominal_V"]
    full = pack["series_groups"] * pack["cell_charge_V"]
    buses = (pack["bench_low_bus_V"], nominal, full)
    # Available STC bus current before BMS curtailment or traction loads.
    pack_rows = []
    for bus in buses:
        watts = 73 * POWER[1] * 0.97
        branch = watts / bus
        total = 6 * branch
        pack_rows.append([bus, round(branch, 3), round(total, 3),
                          round(total / pack["parallel_cells_per_group"], 3)])
    write_csv("m65a-solar-current.csv",
              ["bus_V", "available_branch_A", "available_six_branch_A",
               "per_cell_A_if_all_power_charges_balanced_pack"], pack_rows)
    rows = []
    for vin in (38, 45, 48):
        for bus in buses:
            for amps in (3, 6):
                duty, valley, peak, output = solve(vin, bus, amps)
                rows.append([vin, bus, amps, duty, valley, peak, output, vin*amps - bus*output])
    write_csv("boost-operating-points.csv",
              ["pv_V", "bus_V", "input_A", "duty", "valley_A", "peak_A",
               "output_A", "modeled_conduction_loss_W"],
              [[round(v, 5) for v in row] for row in rows])
    duty, valley, peak, _ = solve(45, full, 6)
    samples = []
    for step in range(201):
        t = step * PERIOD / 200
        if t < duty * PERIOD:
            current = interval(valley, 45, R_ON, t)
        else:
            current = interval(peak, 45 - full, R_OFF, t - duty * PERIOD)
        samples.append((t, current))
    pts = " ".join(f"{95+600*t/PERIOD:.2f},{240-(i-5)*77:.2f}" for t,i in samples)
    marks = [line(95, 82, 95, 240), line(95, 240, 695, 240),
             f'<polyline points="{pts}" fill="none" stroke="#222" stroke-width="3"/>',
             label(50, 242, "5 A"), label(50, 166, "6 A"), label(50, 90, "7 A"),
             label(95, 268, "0"), label(620, 268, "6.67 µs"),
             label(265, 302, "Time within one switching cycle")]
    chart("boost-cycle.svg", "Inductor current in one modeled switching cycle",
          f"45 V input, {full:g} V bus, 6 A average, 100 µH, 150 kHz. Calculated steady state.", marks)


if __name__ == "__main__":
    main()
