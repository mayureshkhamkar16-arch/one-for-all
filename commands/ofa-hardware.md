---
description: Plan or review an electronics project: requirements, MCU choice, schematic and PCB rules, a BOM of real in-stock parts, firmware, OTA security, bring-up and safety.
---

Run the `hardware-master` agent on `$ARGUMENTS` (a device idea, a schematic, a BOM or a firmware path).

1. Requirements: power budget, interfaces, environment, certifications the target market needs.
2. MCU and parts: every BOM line has a real part number and a datasheet link; mark anything not verified in stock.
3. Schematic and PCB checks: decoupling, grounding, ESD, trace widths for current, test points.
4. Firmware: architecture, watchdog, signed OTA updates, secure boot where the MCU supports it.
5. Bring-up plan step by step, with the safety items that must pass first.
