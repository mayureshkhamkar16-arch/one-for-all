---
description: Run the security-jury (8 personas) on a feature, PR diff, or deployed URL. Returns verdict ship / revise / rethink with attack chain map.
---

Load `agents/security-jury.md` and `references/41-council-framework.md`. Run the jury on the target the user named.

Threshold is higher than other juries: ship needs >= 8.0, no persona below 6.

S1 findings (RCE, auth bypass, data exposure, secret leak) block ship regardless of overall score.
