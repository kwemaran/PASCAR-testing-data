# Tracker interlock model
Only the gateway may interpret BMS traffic. The proposed **separate tracker CAN bus** uses standard ID 0x180 for a 20 ms grant broadcast. ID and frame format are filtered by the future hardware driver, then the eight data bytes enter receive_grant. This ID is a PASCAR proposal and has no DALY meaning. J1 pins 1/2/3 are H/L/isolated reference. Install two bus-end terminators and verify harness isolation.

| Byte | Field |
|---|---|
| 0 | 0x11 message/version |
| 1–2 | 16-bit sequence, little endian |
| 3 | Bits 0–5 permit nodes 1–6, upper bits zero |
| 4 | Age of underlying permission sample in ms at transmission |
| 5 | Byte 3 complemented |
| 6 | Zero |
| 7 | CRC-8 polynomial 0x1D, initial 0xFF, MSB first, no final XOR over bytes 0–6 |

Start inhibited with an all-off frame. Each permission expires at 90 ms from the reported origin, reserving 10 ms of the 100 ms budget for transport. This assumption needs a measured upper bound and no queued retries of old grants. CRC and sequence detect accidental corruption and immediate replay. They do not authenticate a sender or prevent replay of a captured sequence after reset. Driver must clear queues and verify the session before rearming. Missing sequence, wrong format or timeout requires operator reset with the branch physically disabled. Run linked_step periodically even when CAN is silent. Never enable the emulator macro in vehicle builds. Raw tracker_step is a computational core and must not be wired directly to enable pins.

The [DALY approval sheet](https://5.imimg.com/data5/SELLER/Doc/2023/6/318737938/AI/DJ/ZA/24089924/nmc-20s-100a-smart-bms-can-bt-with-4ntc-buzzer-ais156-standard-daly.pdf) shows an optional PH2.0 five-position interface with 3 GND, 4 CAN_H, 5 CAN_L. Confirm orientation and the delivered option independently. Do not wire GND to PGND or B− on that basis. Verify isolation, protocol revision, explicit charge permission, cell voltages, temperatures, net pack current, charge allowance and contact feedback. J5 needs a separate isolated permit per tracker. No onboard pin senses J5 closure. contact_confirmed must come from independent feedback. The delivered vehicle adapter and physical STM32 drivers remain unavailable. Real output is inhibited.
