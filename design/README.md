# PASCAR boost MPPT • single-channel preliminary design

Design one repeatable power channel for a 73-cell Me3 string. Outputs share the propulsion bus; each channel controls its own PV voltage. Target 272–276 W at standard test conditions. This revision defines the circuit architecture, initial magnetics and control interfaces for engineering review. It precedes component qualification, PCB layout and pack testing.

## Power stage

```mermaid
flowchart TD
  PV["PV string"] --> IN["PV branch protection, input disconnect and PV current sensor"]
  IN --> L["Input capacitor bank and 100 µH series inductor"]
  L --> SW["Switch node"]
  SW --> LOW["Low-side MOSFET to local power return"]
  SW --> HIGH["Synchronous rectifier to output capacitor bank"]
  HIGH --> OUT["Output branch current sensor, protection and isolation switch"]
  OUT --> BUS["Common bus via array disconnect system"]
  CTRL["LM5122 candidate and gate drivers"] --> LOW
  CTRL --> HIGH
  ADC["PV and branch V/I sensors"] --> MCU["MCU: PV voltage target and isolated CAN"]
  MCU --> CTRL
```

**Reference implementation.** Start the schematic from TI's LM5122 typical synchronous boost circuit, retaining cycle-by-cycle inductor current sensing, slope compensation, soft start and gate-driver bootstrap. The controller accepts up to 65 V input and supports up to 100 V output. The string can already reach 53.6 V open-circuit at 25°C. Qualify cold open-circuit voltage, bus transients, switching-node overshoot and actual BMS minimum before selecting this IC. The 60 V case below is an analysis point. The allowable pack minimum remains a team input. [TI LM5122 and datasheet](https://www.ti.com/product/LM5122)

| Element | First-pass decision | What determines the production value |
|---|---|---|
| Switching | 150 kHz, synchronous boost, one phase | Verify controller timing, switching losses, EMI and available inductor |
| Inductor | 100 µH nominal, prototype selection target ≥10 A saturation at operating temperature | Verify inductance under DC bias and saturation margin above **worst-case hardware trip**, including tolerance and delay |
| MOSFET pair | Screen 150 V N-channel parts | Measure hot resistance, gate charge, dead time and voltage ringing |
| Capacitors | At 45→84 V, 6 A input, 3.2 A output: ideal output capacitance ≥20 µF for 0.5 V switching ripple, from Iout × D/(f × ΔV) | Allow for DC bias, ESR, ripple-current heating, connector inductance and load dump; size input bank from allowable PV ripple and source impedance |
| Telemetry | Candidate INA293A1 (20 V/V) with separate 5 mΩ Kelvin shunts gives 0.60 V at 6 A and 0.18 W per 6 A shunt | Check 110 V common-mode limit including transients, calibration and low-current error. Use separate signed sensing for reverse current or pack current. [TI sensor](https://www.ti.com/product/INA293) |
| Protection | Independent overvoltage comparator/latch, hardware overcurrent, PV branch isolation, output reverse-current protection and charge inhibit | Verify backfeed and passive PV-to-bus conduction with gates disabled. Provide a path to safely absorb inductor energy on disconnect. BMS and physical array disconnect retain authority. |

**Control interface.** The inner current-mode controller drives the MOSFETs. A slower PV-voltage loop reduces allowed converter current when measured PV voltage falls below its target. A candidate implementation uses an analog pull-down clamp on COMP, with the feedback divider setting an independent voltage ceiling. The exact clamp circuit, absolute limits and loop compensation require design and bench verification. A still slower perturb-and-observe loop updates the PV target using measured input power after settling. Freeze perturbations during current limiting, charge curtailment and faults. Compare periodic bounded voltage sweeps against ordinary tracking under moving shade. [Microchip AN1521](https://www.microchip.com/content/dam/mchp/documents/OTH/ApplicationNotes/ApplicationNotes/00001521A.pdf)

**Six-channel behavior.** Allocate the BMS-authorized charge-current budget across channels; six boards each using the pack-wide limit would exceed it. Each defaults to charge inhibited on stale charge permission. A local hardware shutdown and branch isolation must work with a stalled MCU. Wi-Fi is read-only. Bench-test the case where one branch trips while the other five remain active.

## Model results

![One-cycle inductor current waveform](../charts/boost-cycle.svg)

At 45 V in, 84 V out, and 6 A average input, the cycle model predicts **46.7% duty, 5.30–6.70 A inductor current**, and 1.36 W in the assumed series resistances. The model solves both RL switch intervals at periodic steady state. It excludes gate drive, switching transitions, diode dead time, core losses, auxiliary loads, sensor loading outside the modeled paths, EMI filters, and thermal rise. Do not derive device efficiency from this subtotal. The model assumes stiff rails and continuous current; it cannot validate startup, tracking dynamics, light load or loop stability.

[18 operating points](../data/boost-operating-points.csv) · [Reproduce with Python](boost_model.py)

## Comparisons that change the design

| Alternative | Quantitative comparison | Engineering decision |
|---|---|---|
| Six independent boosts vs three boosts, each with two 73-cell strings in parallel | Same roughly 45 V operating point; about 6 A vs 12 A per tracker and 275 vs 550 W. At equal path resistance one 12 A path loses twice as much as two 6 A paths combined. | Three paired boosts avoid the hot-voltage problem of three **bucks**. Parallel strings share voltage but carry independent currents. Test whether their best voltages diverge enough to justify six trackers. |
| Diode boost vs synchronous boost | At 3.2 A output, assumed 0.8 V diode drop costs 2.56 W. At 6 A inductor current, 46.7% duty and assumed 15 mΩ hot rectifier resistance, synchronous conduction is about 0.29 W before drive and switching losses. | Roughly 2.3 W/channel potential saving at that point. A diode prototype is a useful simpler baseline. LT3758 supports a low-side switch and external rectifier. [ADI LT3758](https://www.analog.com/en/products/lt3758.html) |
| Six vs two including standby consumption | For the 8 kWh baseline and 98%/97% example, four extra boards drawing 1 W each for 8 h raise required extra PV harvest from 1.03% to **1.44%**. | Meter auxiliary draw independently at low light, when fixed losses consume a larger fraction of harvest. |
| Standard P&O vs periodic global search | Compare collected Wh against synchronized reference I–V sweeps under identical shade traces. Global sweeps consume energy while searching. | Choose sweep timing using net delivered energy; bypassed substrings can introduce multiple peaks. [Microchip AN1521](https://ww1.microchip.com/downloads/jp/AppNotes/jp561417.pdf) |

## Bench bring-up order

1. Review cold string voltage, pack range, max charge current, floating array, protection coordination and instrumentation isolation with PASCAR’s electrical mentor. Confirm applicable [race rules](https://www.solarcarchallenge.org/challenge/docs/rules2027.pdf).
2. Validate hardware trips, gate timing, soft-start and prebiased output with a current-limited source and battery emulator. Check for shoot-through and scope switch-node overshoot. Separate this work from first connection to the traction pack.
3. Close and verify the PV-voltage loop on a PV emulator before enabling perturbations. Exercise startup, unplugging, shade, BMS inhibit, stale CAN and bus disconnect. Verify aggregate limits with two boards before scaling to six.
4. Measure calibrated input, output and auxiliary energy, plus temperatures, across 10–100% load. Compare paired and independent strings on identical recorded PV curves. Make the final architecture decision on measured net Wh and fault behavior.

## Custom 72 V Molicel pack

The selected pack is 20 series groups of 11 parallel INR-21700-M65A cells. Its 220 cells give 71.5 Ah typical, 72.0 V nominal, 5.148 kWh nominal and an 84.0 V cell-derived upper ceiling. Charge termination must respect the highest individual series-group voltage. The team’s approved voltage setpoint needs margin for sensing error, imbalance and overshoot. [Manufacturer cell datasheet](https://www.molicel.com/wp-content/uploads/Product-Data-Sheet-of-INR-21700-M65A-80153-0.1_250805.pdf)

[Pack profile](m65a-pack.json) drives the converter analysis. [Available solar current](../data/m65a-solar-current.csv) assumes six identical 73-cell strings at 3.78 W/cell and illustrative 97% conversion. This gives 22.31 A at 72 V, or about 2.03 A per cell with equal sharing and zero traction load. The 84 V row is a source-capability calculation; actual charging must taper or stop at the pack limit.

The manufacturer lists 2.5 V/cell as the discharge endpoint. At 50 V pack voltage a 53.6 V open-circuit string can exceed the bus even at 25°C. The 60 V emulator point therefore cannot establish compatibility throughout the pack range. Confirm the lowest charge-enabled bus voltage against cold string open-circuit voltage and verify physical blocking of passive current before enabling a boost channel. Keep branches isolated if the bus is outside the qualified window.

Leave charging inhibited until the pack builder confirms BMS voltage, current, temperature, and minimum charge-enabled bus settings. Enforce the lesser of the pack-approved current and live BMS charge-current limit across all six channels, accounting for any other charge source. Missing permission or limits mean zero charge authorization. The JSON nulls are unresolved design inputs. This model generates no hardware commands.

[Compact PCB mechanical study and battery-disconnect screen](pcb/README.md)
