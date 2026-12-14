# Four-area retest of b07d68d

**Hold fabrication and vehicle connection.** Board files unchanged. The archived CAD hashes matched. This retest uses numerical sensitivity models and host C tests. No battery, oscilloscope, thermal fixture, CAN bus or physical BMS was connected.

| Area | Result | Interpretation |
|---|---|---|
| Disconnect | 94 of 810 cases above 83.52 V. At ≤10 mΩ, zero of 216 through 25 µs, zero of 270 through 50 µs and one of 324 through 100 µs. | The 25 µs subset peaked at 83.359 V. Actual ESR, shutdown delay, harness energy and J4 excursion remain unknown. Internal bus only. |
| Switching | 58/72 above 100 V operating and 52/72 above 105 V absolute with R48 and C43. At 6.42 A initial tank current, 13/18 above 105 V. | [TI limits](https://www.ti.com/lit/ds/symlink/lm5122.pdf). Initial tank current is an assumption, not measured PV current. See REVISION.md for model omissions. No failure probabilities inferred. |
| Cooling | 2,592 part/ambient/resistance combinations. At 60 °C ambient, Q1 at 10 K/W exceeds 125 °C in 6/144 cases and D7 at 20 K/W in 60/144. At 5 and 10 K/W respectively neither crosses. | Estimated junction temperature = ambient + assumed total thermal resistance × loss. Target 125 °C. No shared heating, transient response, enclosure model or measured thermal paths. Some forced converter corners exceed normal available input. See thermal-retest.csv. |
| Charge permission | All 78,336 cases per build met expectations. Normal linked_step issued zero requests. Emulator issued 17,472. | Valid PASCAR masks 0–63, ages 0–101 ms, both contact states and all six IDs. The live path is deliberately disabled. No DALY frames decoded or physical contacts tested. |

Before approval require extracted switching-loop behavior and engineering review of SW/BST margins, worst-case internal and terminal disconnect voltage, heat paths, independent interlocks and delivered BMS configuration. Physical validation needs a supervised current-limited emulator setup before vehicle use.

Run from the repository root.

    shasum -a 256 -c design/review/SHA256SUMS
    python3 design/review/corners.py
    python3 design/review/limits.py
    python3 design/review/ringing.py
    python3 design/review/retest.py
    make -C firmware review
