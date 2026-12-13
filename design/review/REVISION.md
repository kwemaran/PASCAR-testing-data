# Electrical change record

**Disposition — hold all fabrication and powered checkout.** This record updates the previous 127-part draft. Test counts are deterministic parameter combinations. They cannot estimate a real failure rate.

## Changes on the board

C3 now bypasses BST to SW beside U1. Both gate routes have a wider 0.35 mm inner section, and the upper gate no longer changes layers twice. HO drops from 24.39 to 19.55 mm and LO from 34.39 to 27.95 mm. The earlier SW inventory double-counted duplicate segments. Counting each identical segment once gives 66.42 mm in 0577cd6. Length is a routing metric only. The board still needs a low-inductance return plane, shunt Kelvin layout review and extraction of the actual switching loop.

R48 and C43 provide a series RC path from SW to PGND. The 6.8 Ω and 330 pF combination is a tuning candidate. See [qualification](qualification.csv) for candidate parts and outstanding approvals. Do not treat the values as validated. Keep the RC branch out of the shunt pickup.

## Switching and thermal decision

[TI LM5122](https://www.ti.com/lit/ds/symlink/lm5122.pdf) specifies 100 V operating SW, 105 V absolute and 115 V absolute BST. At 83.52 V only 16.48 V remains to the SW operating limit. At 11.5 A changing in 20 ns a simple L di/dt screen allows about 28.7 nH before other ringing or voltage error. This is a design budget, not an extracted inductance.

[New ringing data](ringing.csv) model initial stray inductance current into lumped node capacitance after commutation. With deviations v and w of SW and snubber capacitor from the bus, L i′ = −v − 0.08i, C v′ = i − (v−w)/R and Cs w′ = (v−w)/R. Initial capacitor deviations are zero. Implicit midpoint integration over 300 ns at 0.05 and 0.1 ns differed by less than 0.011 V in peak. The assumed 300–1200 pF range brackets a rough two-device scale from [Infineon](https://www.infineon.com/assets/row/public/documents/24/49/infineon-irfb4115-datasheet-en.pdf). No nonlinear Coss, recovery, diode conduction, avalanche, gate transition or extracted geometry is represented. Extreme results indicate missing margin, not predictions of actual voltage.

| R and C | Above 105 V out of 72 | Above 150 V | Estimated full-swing resistor load at 180 kHz |
|---|---:|---:|---:|
| Unsnubbed | 58 | 21 | 0 W |
| 6.8 Ω and 330 pF | 52 | 15 | 0.414 W |
| 4.7 Ω and 680 pF | 45 | 7 | 0.854 W |
| 3.3 Ω and 1 nF | 42 | 5 | 1.256 W |

Larger values exceed or approach the nominal 1 W resistor budget before hot derating and ringing. None establishes safe switching. Validate actual VGS, SW, BST, reverse recovery and dead time with differential probes after independent design review. Do not solve this by changing the MOSFET voltage rating alone.

The 65.5–87.5 mV sense threshold and 8 mΩ ±1% imply 8.11–11.05 A before propagation and slope effects. The extra 11.5 A point is a sensitivity assumption. At 6.42 A average and 2 A peak-to-peak ripple, L1 winding loss is approximately 1.34 W at 100 °C assuming 25 mΩ at 25 °C and copper temperature coefficient 0.00393/K. Core loss is additional. U1 internal gate regulator loss can reach 1.99 W in a sensitivity case with 53.6 V input, 7.6 V VCC and 120 nC per gate at 180 kHz. That alone requires below 32.7 K/W junction to ambient for a 65 K budget. Verify bias dissipation, exposed pad heat path and auxiliary sequencing. Do not share uninsulated MOSFET tabs.

## Disconnect and software

[Extended load dump](dump.csv) adds the high-current case. 94/810 points exceed the team's 83.52 V screen. With effective ESR ≤10 mΩ and shutdown ≤25 µs, 0/216 exceed and the highest is 83.359 V. Neither constraint has been demonstrated. This is the internal node only. J4 transients, contactor arc, ESL and wire energy require separate evidence. Independent U12/U13 shutdown still requires complete worst-case offset, hysteresis and rail sequencing verification.

[Tracker grant protocol](../../firmware/LINK.md) and host tests cover corrupted bits, replay, sequence wrap, invalid node IDs, stale origin and contact loss. A received packet cannot renew an old source sample indefinitely. No live DALY permission is granted. The team needs the delivered variant's signed-off signal map and physical interlock design. No independent reviewer has signed this revision.

## Firmware fault injection

An armed tracker previously kept requesting charge with a zero internal bus reading. The regression failed before the change. A bus more than 5 V below PV now trips, as does PV sensor current over 8 A. Both are provisional plausibility bounds based on the passive Q2 diode path and preliminary PV envelope. PV hot plug into discharged capacitors can legitimately cause this condition. Startup must wait for precharge and stable readings with PWM inhibited. A lost contact, temperature approval, invalid sample, expired grant or expired measurement while active latches off. The reset function must be reserved for supervised recovery in hardware. A valid-looking stuck sensor remains undetectable from one reading. See test_faults.c for the eleven injected cases. Never compile PASCAR_EMULATOR_ONLY into a vehicle image.

## Reproduction

From the project root run the original analysis in README.md, followed by

    python3 design/review/limits.py
    python3 design/review/ringing.py
    python3 design/review/procurement.py
    python3 design/review/spacing.py
    python3 design/review/verify.py
    shasum -a 256 -c design/review/SHA256SUMS

The verification script checks component identity, selected pad nets and report status then writes a fresh integrity manifest. For download integrity run only the last command against the committed manifest. No numerical check or native CAD result substitutes for independent review.

## Additional battery-loop screen

[192 cases](battery_loop.csv) use fixed PV voltage, a conducting output branch with incremental resistance rb and an ideal current-programmed inner loop. The output admittance combines 1/rb, Io/Vo and the capacitor ESR model. The error amplifier is approximated by a single pole with 80 dB DC gain and 3 MHz unity bandwidth. At 50 mΩ the modeled crossover falls to 0.76–1.70 Hz. At 5 Ω it reaches 132–447 Hz. The earlier resistive-load result does not represent a stiff battery. Do not use CV loop response as the rapid disconnect mechanism. Confirm the dynamic impedance, analog clamp interaction, sampling delay, diode transition and subharmonic behavior. Reproduce with python3 design/review/battery_loop.py.

## Final CAD record

[135dff2 native run](https://github.com/kwemaran/PASCAR-testing-data/actions/runs/49170231867) reported zero ERC, DRC, unconnected or parity findings under project settings. The current board has 129 parts and four mounting holes. SW now totals 60.83 mm including 8.12 mm of new damping branch. [Spacing audit](spacing.csv) groups every 0.6 mm exploratory finding by net role. Of 499 entries, 377 are local-local and 22 bus-local. Some bus-local features are 0.25 mm apart. The groups are triage labels, not a voltage-withstand determination. Review all layers under the actual environment. The [review geometry](REVIEW-ONLY/) and PDFs are from this run. Electrical limits, independent review and physical measurements remain open.
