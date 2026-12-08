# Hardware, firmware and PCB

Rule zero: never invent part numbers, pinouts, footprints or electrical limits. Every value comes from a current datasheet or distributor page, cited in the BOM. Mains voltage work needs a qualified person; body-contact or medical devices follow the applicable safety standards and are never mains-connected during prototyping.

## 1. Process
1. Requirements: function, power source and battery life, environment (temperature, water, vibration), size, cost target, volume, certifications (radio, EMC, safety, RoHS) for the target markets.
2. Architecture: block diagram, MCU choice, sensors and interfaces, power tree, connectors, firmware layers. Preview and approve before schematics (AG2).
3. MCU families as options: ESP32 for Wi-Fi and BLE, nRF52 for low-power BLE, STM32 for broad industrial use, RP2040 or RP2350 for cheap flexible I/O, Arduino-compatible boards for prototypes. Verify current availability.
4. Schematic (KiCad or similar): power protection (reverse polarity, fuse or limiter), regulators with headroom, decoupling per power pin, pull-ups and defined states for every input, ESD on external connectors, test points, programming and debug header.
5. PCB layout: solid ground plane, short loops for switching regulators, decoupling caps at the pins, trace width for current, controlled impedance for USB and RF per datasheet, antenna keepout, thermal relief and vias, silkscreen polarity and pin 1, board outline and mounting.
6. DFM and DFA: run the fab's rule checks, choose parts the assembler stocks, add alternates, verify footprints against datasheet drawings, order a small proto run before volume.
7. BOM: manufacturer part number, package, quantity, supplier link, lifecycle status, alternate; flag single-source and end-of-life parts.
8. Bring-up: visual check, power with a current-limited supply, measure rails before inserting the MCU, blink test, peripherals one by one, record results.

## 2. Firmware rules
- Layers: HAL or drivers, services, application. State machines for behavior; short interrupt handlers; no blocking delays in tasks.
- RTOS (FreeRTOS, Zephyr) when concurrency is real; otherwise a simple scheduler loop.
- Watchdog and brownout handling always on; safe state on fault; reset reason logged.
- Power: sleep states, wake sources, measured current per state; target battery life from measurements, not guesses.
- Connectivity: reconnect with backoff, timeouts, no blocking on the network, time sync, certificate handling.
- Updates: OTA with signed images, version checks, rollback on failed boot; secure boot and flash encryption where the chip supports it; no hardcoded secrets, per-device credentials.
- Storage: wear-aware writes, CRC and versioned settings, migration on update.
- Logging: ring buffer plus optional remote logs; never log secrets or personal data.
- Tests: unit tests on host for logic, hardware-in-the-loop for I/O, power profiling, long soak test, temperature and brownout tests, EMC pre-checks.

## 3. Safety
LiPo and Li-ion: use a proper charger IC, protection circuit, fuse, temperature awareness, and no unattended charging of unprotected cells. Motors and relays: flyback diodes, current limits. Mains: isolated modules from certified suppliers, enclosure rated, creepage and clearance by standard, qualified review. Medical or biosignal devices: isolation, leakage limits and standards apply before any human use; prototypes use battery power only.

## 4. Deliverables
Block diagram, schematic PDF, BOM CSV with sources and dates, Gerbers, drill and pick-and-place files, assembly drawing, firmware repo with build instructions, test report, user guide, risk and compliance notes, wiring diagram (docs-master).
