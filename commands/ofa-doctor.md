---
description: Honest health check on the OFA install. What is present, what is missing, what is broken, what should be deleted. One honest report.
---

Run `python3 scripts/doctor.py`.

Prints a PASS/FAIL row per check and an overall count. Exit 1 on any FAIL so CI can gate on it.
