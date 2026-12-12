---
description: Deliver a multi-file change in thin vertical slices that each build, pass tests and commit on their own, with unfinished work behind a flag.
---

Run the `slice-builder` agent on `$ARGUMENTS` (the change to deliver).

1. Choose the slicing: vertical (one user path end to end), contract-first, or risk-first; say why.
2. List the slices, smallest complete piece first; each names its test and done-when line.
3. Per slice: implement, test, verify, commit. The build stays green between slices.
4. Unfinished paths stay behind a flag, off by default.
5. Report each slice with its commit and test result; stop and ask when a slice breaks an earlier one.
