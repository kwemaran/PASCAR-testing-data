# PASCAR six-string MPPT — engineer review

Open **PASCAR-MPPT.kicad_pro** with KiCad 10. The root sheet and four sibling sheets share project symbol and footprint libraries. Each board serves one 73-cell string. J3 is the string input. J4 connects to a separately protected propulsion-bus branch. Both negative pins share PGND and the vehicle harness must return exclusively through the BMS-protected P− terminal.

| Review file | Contents |
|---|---|
| [Circuit drawing](PASCAR-MPPT-review.pdf) | Five sheets covering power conversion, housekeeping, regulation, interlocks and branch protection |
| [Board drawing](PCB-review.svg) | Front copper, component references, pads and edge cuts |
| [Component schedule](components.csv) | All 117 schematic references, values and assigned land patterns. Generic items still require orderable part selection. |
| [Pin map](pin-map.csv) | Physical package pin and electrical net for each exported schematic node |
| [Electrical rules](verification/electrical-check.txt) | KiCad schematic checks |
| [Board rules and parity](verification/layout-check.txt) | Connectivity, layout checks and schematic parity |
| [Engineering release record](REVIEW-STATUS.md) | Operating limits, physical design assumptions and outstanding tests |

The board measures 150 × 103 mm. The larger outline accommodates the 38.1 mm choke, two clip fuses and the four TO-220 devices. The four copper layers carry routed traces. Check the board revision alongside the verification record when reviewing it in KiCanvas.
