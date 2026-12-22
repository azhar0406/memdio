# Phase 5 C13 — approved expected SHA binding (Session 33)

**Decision (supervisor):** For C13 capture attempt following the invalid concurrent capture of run `50458577521`, the approved expected head SHA is the full 40-hex commit:

`161747cc944f5c0fe5433ec53ba77c6623f98fac`

**Binding facts:**
- Branch: `phase5-parity`
- Commit subject: `ci: retrigger parity matrix for corrected C13 capture`
- Tree: `adda8d075a6893fef201a632f39269bd0abea1d7`, byte-identical tree to approved Phase 5 commit `fa1316e`
- Workflow: `.github/workflows/parity.yml`
- Selected run: `50462900723`, attempt `1`, event `push`, conclusion `success`
- Reason: the empty retrigger commit changes no tree bytes from the approved Phase 5 revision and exists only to obtain fresh green Parity CI evidence for the corrected fail-closed capture.

**Scope:** this approves only the expected SHA binding for the C13 capture recipe. It does not certify any prior capture, does not authorize workflow/source edits, and does not resolve the 7-day retention / 90-day evidence-policy gap.
