APPROVED

# Review (re-verification) — plans/phase3-linux-targets.md + plans/phase3-workflow-verification.md (task R-3 r2, 2026-12-12)

**Re-verified files (read-only, not modified):**
- `plans/phase3-linux-targets.md` (SHA-256 `df4fc153…28a1e`)
- `plans/phase3-workflow-verification.md` (SHA-256 `9229ca41…db3b6`)

This re-verification checks the two blockers from `review-phase3-linux-workflow-20261212.md` against the updated files, plus the supervisor's authorization wording. No builds, installs, remote access, or edits to the reviewed files.

---

## Blocker disposition

### B1 — `--manylinux 2_34` flag — CLOSED

All six cited locations now use the correct, documented maturin 1.16.0 spelling:

| Line | Before | After (verified) |
|---|---|---|
| L44 | "known to accept `--manylinux 2_34`" | "accepts the policy flag `--compatibility manylinux_2_34`" |
| L75 | `--manylinux 2_34 \` | `--compatibility manylinux_2_34 \` |
| L89 | `--manylinux 2_34` | `--compatibility manylinux_2_34` (with correct explanation of the policy-value prefix) |
| L92 | "`--compatibility` is the older spelling superseded by `--manylinux`" | "`--compatibility` is the flag that carries the policy value; **there is no `--manylinux` flag in maturin 1.16.0**" |
| L104 | `--manylinux off` | `--compatibility linux` |
| L276 | `--manylinux 2_34` | `--compatibility manylinux_2_34` |

The flag direction is now correct, the value is the tag prefix `manylinux_2_34` (not a bare `2_34`), and the fallback (`--compatibility linux` → native `linux_x86_64` tag → `auditwheel show` "platform tag linux_x86_64" → `auditwheel repair --plat manylinux_2_34_x86_64`) is internally coherent. `grep -nE -- "--manylinux|manylinux off|--compatibility off"` now matches only L92, which is the negation ("there is no `--manylinux` flag"). No residual usage remains.

### B2 — offline-simulation variable mismatch — CLOSED

`plans/phase3-workflow-verification.md` L57 now asserts the live expression:

```
require(r"--interpreter \"?\$\{\{ steps\.python-guard\.outputs\.interpreter \}\}\"?",
        "maturin exact python-guard executable")
```

This matches the live workflow (`.github/workflows/rust.yml` L110: `--interpreter "${{ steps.python-guard.outputs.interpreter }}"`). No `WHEEL_PYTHON` or `wheel-python` reference remains (`grep` → none). The plan also now states the distinct-tag limitation explicitly:
- L95–96: "Only a real CI run can prove that all eight jobs selected the intended interpreters and emitted eight distinct wheel tags."
- L149: "this offline script cannot establish distinct wheel tags."

**Independent proof:** I ran the plan's offline-simulation assertions verbatim against the live workflow. Result: `ALL OFFLINE SIMULATION ASSERTIONS PASS against live workflow`. The script is now consistent with the workflow it is meant to check.

---

## Authorization wording — present and correct

`plans/phase3-workflow-verification.md` L18–21 now states: "Agent37 instance creation, start, and deletion are not authorized and require explicit user approval. Any Mac Mini SSH activity remains read-only inspection unless a task explicitly authorizes a build." This matches the supervisor's correction.

---

## Non-blocking items (unchanged, carried forward)

- **NB1** — `assert len({r["sha256"] …}) == 8` (L132) still asserts distinct *bytes* rather than distinct *tags*; L131 is the distinct-tag assertion. Not gating.
- **NB2** — `plans/phase3-ci-matrix-analysis.md` still documents the *proposal* naming (`steps.wheel-python.outputs.executable` / `WHEEL_PYTHON`), while the live workflow and `phase3-workflow-verification.md` use `steps.python-guard.outputs.interpreter`. Residual naming drift across the plan set remains; not gating (that file is outside this task's two review targets).
- **NB3** — the maturin-provenance justification in `phase3-linux-targets.md` L44 is now correct; the earlier "≥ 1.7.0" claim is gone.

---

## Verdict

**APPROVED.** Both blockers (B1 flag spelling/direction, B2 simulation-variable mismatch) are closed with verified evidence, the authorization wording is present, and the remaining items are non-blocking. The core answer is now correctly encoded in the plan itself: the offline simulation validates workflow declaration + guard wiring only; distinct wheel tags require a real CI run plus the still-missing `actions/upload-artifact` step (acknowledged at L145–151).

## Non-actions

The reviewed files were not modified (SHA-256 recorded above). No build, install, benchmark, remote-host access, or credential use; git read-only. Exactly one file written: `plans/review-phase3-linux-workflow-r2-20261212.md`.
