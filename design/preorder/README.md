# Pre-order digital stress test

**Hold the PCB order.** Tested hardware revision 89ff71941e90c5c4212f1d64c194d7679f61dabe. No board, firmware, or production design-rule changes were made during this test.

| Test | Result | Interpretation |
|---|---|---|
| Native KiCad ERC and DRC with schematic parity | Zero reported violations, opens or parity mismatches | Project connectivity and configured rules pass. |
| Existing converter sweep | 2,160 cases. 1,558 positive continuous-current solutions, 494 outside that model, 108 without boost headroom. Largest modeled peak 7.389 A. | The check verifies energy arithmetic for assumed resistances and switching frequencies. It does not simulate the actual control loops or prove their stability. |
| Battery opens at high power | 77 of 180 assumed corners exceeded 83.52 V on the internal bus. Example 83.8947 V with an initial 83.30 V, 110 µH, 9 A, 160 µF and 350 W continuing for 10 µs. | The count describes a chosen grid, not a probability. All magnetic energy and continued input are assumed to charge the internal capacitance. No clamp, parasitics, or battery-terminal response is modeled. |
| Isolated CAN copper clearance | Nine pairwise findings under an exploratory 1.0 mm clearance rule. Minimum reported 0.4000 mm between U8 pin 6 and local CAN_RX copper on In1.Cu. | Several findings involve the same trace. Select the actual insulation requirement for the installation, specify it in the project and verify all layers. 1 mm is a screening threshold, not a race or certification requirement. |
| Six control cores and grant expiry | 12,928 combinations of six permission bits and grant ages 0–201 ms passed, including counter rollover. Existing controller tests and Cortex-M4 object build passed. | Software requests obeyed the programmed 200 ms timeout. Summed nominal allocations stayed at or below 24 A. This test has no analog current plant or actual CAN interface. |
| Open contactor with shared bus still powered | At 100 ms, with plausible voltage readings and the last valid grant still fresh, the actual controller code continued to request charging. | The software cannot distinguish an open contactor in this state. Physical switch timing or safety of the branch cannot be inferred from this test. |

## Before ordering

Resolve or bound the battery-disconnect event at both the internal capacitor and J4. Establish how a pack or contactor inhibit reaches the hardware when the shared propulsion bus remains energized. Define the insulation boundary and rerun a matching clearance check. An electrical reviewer should also evaluate hot-loop geometry, gate-drive ringing, compensation and thermal margins. None of these tests establishes physical efficiency, race compliance, or permission to connect a pack.

## Reproduce from the repository root

    python3 -B design/stress_test.py
    make -C firmware check cortex-m4-object
    python3 design/preorder/screen.py --kicad-cli kicad-cli
    cc -std=c11 -Wall -Wextra -Werror design/preorder/grants.c firmware/tracker.c -o /tmp/pascar-grant-test
    /tmp/pascar-grant-test

The clearance test applies its extra rule to a temporary project copy. The CSV files contain the individual clearance findings and all disconnect cases. The TI ISO1042 datasheet documents the distinction between the local logic pins and isolated bus pins: https://www.ti.com/lit/ds/symlink/iso1042.pdf
