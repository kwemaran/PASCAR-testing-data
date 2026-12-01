# PASCAR MPPT verification record

**Manufacturing decision: hold.** The repository contains an analytical power-stage model and an architecture proposal. No PCB has been released or physically tested. The following results concern one 73-cell channel feeding the proposed 20s11p M65A bus.

## Reproduce the sweep

Run `PYTHONDONTWRITEBYTECODE=1 python3 design/stress_test.py` from the repository root. [All 2,160 cases](../data/boost-stress.csv) include the input conditions and classification. The sweep covers 30–53.6 V PV, 50–84 V bus, 0.1–6.42 A input, 80–120 µH, 135–165 kHz, and 1×/1.5× assumed path resistance. These are deterministic sensitivity cases, including deliberately artificial combinations of PV voltage and current. Their counts do not estimate race probabilities or hardware yield.

| Result | Cases | Interpretation |
|---|---:|---|
| Positive continuous current | 1,558 | Numerical integration of resistive dissipation agreed with input minus output power within 0.001 W. Highest modeled peak 7.389 A. |
| Outside positive continuous current | 494 | Current reaches zero in the modeled cycle. Diode-emulation, pulse skipping, or reverse current needs a separate controller-specific model and bench test. |
| No boost headroom | 108 | At 53.6 V input and 50 V bus, a plain boost cannot regulate downward. Verify physical branch isolation with PWM disabled and a prebiased output. |

The agreement checks energy arithmetic inside the assumed RL circuit. It gives no measured efficiency, semiconductor temperature, voltage overshoot, safe current rating, or stability margin. Cold open-circuit voltage can exceed the 53.6 V endpoint. The [TI controller specification](https://www.ti.com/product/LM5122) lists 65 V maximum input; actual worst-case stress requires a qualified cell-temperature envelope and measured transients.

## Release gates

| Stage | Evidence still needed |
|---|---|
| Authorize prototype PCB fabrication | Approved pack/BMS charge envelope, PV temperature extremes and grounding plan; pin-level schematic including independent shutdown and physical blocking; selected BOM with voltage/current/thermal derating; compensation analysis; electrical-rule and layout checks, spacing/thermal review, fabrication plots and drill files. |
| Authorize powered prototype evaluation | Mentor-reviewed current-limited bench plan, battery emulator, instrumentation isolation and explicit trip thresholds. Verify prebias, startup, disconnect and safe energy discharge before connecting to a pack. |
| Authorize a six-board production run | Measured waveforms for switch-node overshoot, gate timing and fault isolation; stable response to irradiance/load steps; thermal soak in the intended enclosure; calibrated efficiency and tracking curves including low light; multi-board BMS limit, stale-CAN and load-dump tests. Record equipment, conditions, limits, traces and outcomes in Git. |

BMS settings remain null in the pack profile. The analysis reads this profile only to generate calculations; no embedded charge-control firmware exists in this revision.
