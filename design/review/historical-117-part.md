# Layout and schematic review • December 2026

**Disposition: CAD review. Physical qualification pending.** One hardware channel serves one 73-cell string. Six channels operate on the propulsion bus. This layout supersedes the 90 × 65 mm placement study. The supplied checkout, schematic PDF, board SVG and pin map refer to the same design.

## Decisions for the electrical reviewer

- The LM5122 feedback divider senses the internal 82 V bus. R12, D7 and the branch switch lie between that point and J4. Compare J4 voltage with internal voltage over the full charge-current range. If the team requires 82.0 V at J4 under load, change the feedback architecture and repeat stability and load-dump analysis.
- A 3.3 V referenced current clamp using 33.2 kΩ / 10 kΩ, gain 20 and 10 mΩ gives 3.82 A nominal per board and 22.92 A across six. Qualify supply, gain, shunt, resistor tolerance, drift and transient response before relying on either the 4.0 A branch ceiling or the 25 A net ceiling. Propulsion bus current and battery current require separate measurements.
- Q3 and Q4 share sources. Their opposed body diodes block the branch in the off state. D7 impedes reverse current from the energized pack. Analyze single-short failures, reverse recovery, fuse clearing and the upstream body-diode path into the internal bus. J4 voltage by itself cannot distinguish an energized common bus from a connected battery.
- The independent nominal 83 V trip has only 0.52 V to the team's 83.52 V ceiling. As an energy screen, a 110 µH choke at 9 A stores 4.46 mJ. With an effective 160 µF initially at 83.30 V and continued input of 350 W for 10 µs, the calculated bus peak is 83.89 V. This assumed corner exceeds the ceiling. The model excludes parasitics and distinguishes internal bus voltage from J4. Obtain a lower trip threshold or independently bounded disconnect/clamp response before powered operation.
- Keep physical charge permission inhibited until the delivered DALY interface, stale-data behavior, pack current and cell-level inhibit are verified. The current firmware is a host-tested controller core. A target build with the hardware drivers and gateway remains outstanding.
- Wiring uses the isolated side of U2 for CAN. Check isolation spacing on every layer around U2, U8 and J1 and through mounting hardware. Verify isolation from SWD, chassis and auxiliary supplies with the installed harness. No harness may return current around the BMS.
- Board checks cover pad-to-net parity and geometric connectivity. Electrically connected traces can still have excessive inductance, unsafe spacing or thermal rise. Review the switching loop, gate returns, shunt Kelvin taps, signal branches on power nets, conductor cross sections, choke fastening and MOSFET thermal path. Confirm copper weights, stackup, soldermask and creepage for the actual environment. Small through vias use 0.20 mm drills and 0.40 mm lands. Confirm via-in-pad fill and cap requirements with the chosen fabricator. The only fine-pitch clearance overrides apply between two pads on U5 itself or two pads on U15 itself (0.15 mm).
- Verify the choke lead spacing and fixing against the delivered Bourns 1140 series part. Confirm both fuse links' DC breaking capacity against pack fault current and protect the vehicle harness at its source. Target cost remains unverified.

## Evidence required before connection to the car

| Stage | Instruments and measurement | Gate |
|---|---|---|
| Unpowered assembly | DMM continuity, isolation checks at J3/J4/J1/SWD, inspection of copper and connector polarity | Matches reviewed harness and netlist. Independent engineer approves the completed fault and spacing analysis. |
| Auxiliary rails and controls | Isolated current-limited supplies, isolated SWD, scope on request, latch and MOSFET gates | Power-up, reset, missing authority, stale data and watchdog expiration leave the branch physically off. Verify both polarities of blocking within approved device leakage limits. |
| One string and battery emulator | PV emulator, programmable sinking battery emulator, isolated differential probes and calibrated shunts | Sweep hot/cold and partial-shade curves, prebias and irradiance steps. No >4.0 A branch excursion or pack-terminal excursion above the approved battery ceiling after including instrument uncertainty. Verify stable CC/CV/MPPT handover and log input/output Wh versus an independent meter. |
| Disconnect and thermal | High-bandwidth isolated voltage/current capture, thermal camera and thermocouples | Engineer approves fault-energy containment before applying a disconnect stimulus. Verify device stress, J4 overshoot, fuse behavior and component thermal margins under intended cooling. Abort on an unexpected protection trip or unstable regulation. |
| Six boards and gateway | Six PV channels or equivalent, battery emulator, calibrated **net** pack shunt, CAN logger | Disabling any permission stops the affected branch. Missing data is detectable. Net charge stays within the lower of the BMS allowance and 25 A, including uncertainty. Regen remains disabled. |

No measured hardware performance or manufacturer release accompanies this revision.
