# PASCAR testing data

**Manufacturing status: hold.** [Stress-test results and remaining release gates](design/validation.md). Original repository materials are available under the [MIT License](LICENSE). Linked third-party documents retain their own terms.

Design analysis for Palo Alto Solar Car and Racing’s proposed **438-cell Maxeon Gen III Me3 array** and **72 V nominal, 84 V full** battery. All plotted values are calculations or illustrative scenarios. This release contains **zero bench or race measurements**.

**Recommendation:** preserve six accessible 73-cell sections before lamination and prototype one boost tracker. The same sections can later form two 219-cell strings for a two-buck comparison. Select the race architecture using delivered watt-hours, fault behavior, temperature, and reliability.

## String layout and voltage

| MPPTs | Series cells per input | Operating V at STC | Open-circuit V at STC | Input W per board at STC |
|---|---|---:|---:|---:|
| 2 buck | 219 each | 134.9–137.1 | 158.6–160.7 | 815–828 |
| 3 buck | 146 each | 89.9–91.4 | 105.7–107.2 | 543–552 |
| 6 boost | 73 each | 45.0–45.7 | 52.9–53.6 | 272–276 |
| 7 boost | 4 × 63 and 3 × 62 | 38.2–39.4 | 44.9–46.2 | 231–238 |

![String operating voltage compared with the 84 V battery](charts/voltage.svg)

The three-buck layout starts with only 5.9–7.4 V of operating margin at full charge. Heat or partial shading can erase that margin. Two buck trackers retain ample step-down margin but already exceed 150 V open circuit at 25°C. Cold conditions increase that voltage further. For six boost trackers, check cold open-circuit voltage against the actual minimum bus voltage, including startup and shutdown conditions. The 72 V nominal value alone cannot establish compatibility. These figures are operating estimates, not component ratings.

![Peak input power by architecture](charts/power.svg)

All layouts have the same 1.63–1.66 kW cell nameplate total. Six controllers handle about one-third the power per board of two controllers. A single isolated open branch takes out roughly 17% versus 50% of equal-area capacity. Six also require more wiring, enclosures, auxiliary power, and testing. Seven are worth considering if the deck has seven physically distinct shading zones.

## What would make six more efficient?

![Energy delivered as independent tracking recovers more panel energy](charts/energy.svg)

Harvested energy is the integral of panel terminal power. Delivered energy is the integral of tracker output power. With an illustrative 8 kWh input, two 98%-efficient trackers deliver 7.84 kWh. Six 97%-efficient trackers deliver 7.76 kWh with identical harvest, or 7.92 kWh if independent tracking recovers 2% more. Break-even extra harvest is 98/97 − 1 = **1.03%**, before differences in auxiliary consumption. These efficiencies are hypotheses. For a race estimate, integrate measured conversion efficiency across load and temperature and deduct supplemental energy use separately.

## Measurements and local dashboard

Each tracker measures its own PV voltage/current and output branch voltage/current. Log synchronized values over isolated CAN to a supplemental-powered gateway. Serve a read-only dashboard over local Wi-Fi. Suggested recording rate is 10 Hz, with a 1–2 Hz display refresh. Keep charge control and disconnect operation independent of the gateway.

| Channel | Calculation or interpretation |
|---|---|
| PV input watts | PV voltage × PV current. Measures extracted electrical power. A reference cell and periodic I–V sweeps help estimate available sunlight and unharvested power. |
| Output watts | Output voltage × branch current. Sum over trackers for array delivery to the shared bus. |
| Efficiency and losses | Output/input and input minus output. Suppress ratios near zero input, record auxiliary draw separately, and calibrate both meters. |
| Net pack power | Pack voltage × signed pack current. Motor demand can make net charging negative even with strong solar output. |
| Energy | Integrate watts over timestamps and divide watt-seconds by 3,600 for Wh. Flag gaps rather than integrating stale values. |
| Diagnostics | String ID, board and panel temperature, limiting reason, fault code, message age, reference-cell irradiance. |

## How to decide before building six boards

1. Map shade and curvature onto six physical zones. Confirm cell bin, bypass groups, and string routing with the fabricator.
2. Characterize one boost board and a comparable buck converter at 10%, 25%, 50%, 75%, and 100% load across pack voltage and board temperature. Verify fault isolation, thermal margin, BMS limits, startup, and disconnect behavior with the electrical mentor.
3. Record synchronized I–V curves for all six zones. For six independent strings, sum each string’s maximum power. For two series groups, sum three string voltages at each common current, account for bypass operation, and maximize each group’s power. Repeat in uniform sun and representative moving shade.
4. Apply measured converter loss maps and integrate net delivered energy over each run. Report measurement uncertainty alongside the Wh difference. At 275 W a one-point efficiency difference is only 2.75 W.

## Inputs, data, and reproduction

The Me3 datasheet ranges used per cell are 0.616–0.626 V at maximum power, 0.724–0.734 V open circuit, and 3.72–3.78 W peak. Multiply each by series cell count. STC assumes 25°C cell temperature and 1,000 W/m² irradiance. Recalculate for a different bin, measured temperature profile, or final string count.

- [Per-string design calculations](data/strings.csv)
- [Illustrative energy sensitivity](data/energy-sensitivity.csv)
- Run `python3 analyze.py` from the checkout to regenerate both CSVs and all three figures. No third-party packages required.
- [Maxeon Gen 3 cell datasheet, page 2](https://oceanplanetenergy.com/wp-content/uploads/2023/11/Maxeon_3_Solar_Cell_ds_en_a4_166_519452E-final.pdf)
- [2027 Solar Car Challenge rules](https://www.solarcarchallenge.org/challenge/docs/rules2027.pdf), especially supplemental power, disconnects, and frame isolation in §§5.4–5.5. Confirm the floating-array arrangement with the cell supplier given the datasheet’s grounding guidance.
- [Elmar race MPPT datasheet](https://www.elmar.solar/wp-content/uploads/2021/02/race2.pdf) for a commercial boost-tracker comparison.

## Boost prototype design

[Single-channel circuit architecture, controller comparison, component sizing and bring-up plan](design/README.md). Includes a third architecture worth testing: three boost trackers, each fed by two parallel 73-cell strings. Run `python3 design/boost_model.py` to regenerate the [18 operating points](data/boost-operating-points.csv) and [inductor waveform](charts/boost-cycle.svg).

The [custom Molicel M65A configuration](design/README.md#custom-72-v-molicel-pack) uses the team's 20s11p pack. Its [solar-current estimates](data/m65a-solar-current.csv) distinguish power available at the shared bus from charge current accepted by the pack.
