# Single-channel mechanical study and disconnect screen

**Release disposition: mechanical mock-up only.** The KiCad file contains a closed 90 × 65 mm rectangular outline, four 3.2 mm non-plated mounting holes on 80 × 55 mm centers, and an identifying legend. Use the perimeter to try enclosure locations. Copper stackup, connector footprints, clearance boundaries and routing remain open. CAD-tool import and electrical DRC have not been verified.

## Packaging tradeoffs

Reserve one end of the enclosure for a keyed, latched, shrouded PV inlet and the opposite end for an independently keyed bus connector. Plan strain relief on the enclosure so harness loads bypass solder joints. Confirm touch protection on the energized half of each unmated pair, voltage/current/temperature ratings, mating cycles, vibration retention, wire gauge and installed bend radius against the actual harness before selecting footprints. Bring isolated CAN out separately. Keep high-voltage probing and service access outside the driver compartment. Maintain a short output-ceramic/MOSFET commutation loop and Kelvin sensing. [TI layout guidance, section 10](https://www.ti.com/lit/ds/symlink/lm5122.pdf)

For packaging estimates only, 90 × 65 × 1.6 mm at assumed laminate density 1.85 g/cm³ gives roughly 17 g of laminate. Weigh the assembly with magnetics, copper, connectors, enclosure, mounts and harness. At 276 W input, 97% conversion would release 8.28 W per board. A 40°C enclosure-to-ambient rise budget would require about 4.8°C/W or better for that lumped heat path; junction temperatures additionally depend on the component-to-enclosure path. Measure in still air and representative vehicle airflow before reducing the outline.

## Battery disconnect

The CSV sweeps effective bus capacitance and residual energy delivery after losing the battery sink. Start at 84 V, 100 µH, 7.4 A and assume 276 W continues for the listed delay. Energy balance uses Vfinal² = Vinitial² + (L I² + 2 P t)/C. The calculation excludes clamping, harness inductance, ESR/ESL spikes, control dynamics and energy from other branches. It cannot qualify a capacitor or predict the worst transient on the shared bus. Use actual effective capacitance at voltage and temperature, trip-delay bounds and simultaneous multi-channel behavior in the electrical design review.

## Before issuing files

Obtain the BMS charge-enable envelope and vehicle connector/volume constraints. Complete pin-level schematic, component selection, floating supply and isolation scheme, hardware disconnect and trip circuit; simulate the actual compensated circuit. Then place and route parts, establish voltage/spacing rules for the actual environment, run ERC/DRC and review fabrication and assembly exports. Manufacture an engineering sample for emulator, thermal, transient, vibration and multi-channel tests before any production run. See the [verification record](../validation.md).

![Proposed component placement for electrical review](placement-review.svg)

[Editable boost power-stage schematic](boost-power-stage.sch) uses EAGLE XML for EasyEDA Standard import. Five schematic components and six named nets cover the switching stage. Symbols have no assigned PCB packages. Live import, controller and protection sheets, and PCB layout are pending.
