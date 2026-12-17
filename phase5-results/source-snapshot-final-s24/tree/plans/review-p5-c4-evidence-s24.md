# Review — Phase 5 C4 local evidence (s24)

**Verdict: APPROVED.** Dev 888d1164 recorded criterion-4 local evidence exactly per the supervisor
decision (v1797482345 = A): true Debian host token, never "ubuntu"; both USE_RUST legs exit 0 with
12/12 passed and 0 skipped; INDEX.md c4 row updated consistently.

## Verified independently (read-only)

- Deliverables exist and are untracked (no git mutation): `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`,
  `...USE_RUST1.txt`, `phase5-results/INDEX.md`, `plans/work-p5-c4-evidence-s24.md`.
- Both evidence files: correct header (exact command, Python 3.11.2, pytest 9.2.0, Debian 12 bookworm
  via /etc/os-release, UTC window, working dir), verbatim full output `12 passed`, `Exit code: 0`,
  skip-policy verdict. The kernel string "Ubuntu SMP" is correctly explained as not the distro.
- Environment claims re-checked live: `/etc/os-release` PRETTY_NAME="Debian GNU/Linux 12 (bookworm)";
  `.venv/bin/python -VV` = Python 3.11.2; pytest 9.2.0; native extension loads;
  `pytest --collect-only` = exactly the 12 named tests, matching the work report list.
- Raw run captures exist at `/tmp/opencode/p5c4/{base,rust0,rust1}.out` with `*_EXIT=0` and matching
  durations (14.66s / 9.34s / 9.57s) identical to the evidence files.
- INDEX.md: c4 row = **PRESENT (local Debian py3.11)** with supersession note; the two summary bullets
  and the rerun "Next steps" item adjusted consistently; no stale c4=PENDING/missing remains.
- Scope: no benchmarks, no git mutations, no source edits (pre-existing dirt unchanged); c7
  cross-reference note is accurate (c7 row still PENDING, untouched).

## Minor observations (non-blocking)

- The INDEX.md "Evidence headers present" checklist (c1,c2,c3,c8,c12) was not extended with a c4 ✅
  line; the c4 row itself already states "proper evidence header". Optional consistency follow-up for
  the evidence-inventory owner.
- Base (no-override) leg is recorded only in the work report, not as a third evidence file; the task
  named only the two files, and the header documents it. Acceptable.

*Read-only review; no benchmarks; memdio package used (one CRC-mismatch decode noted by dev; encode OK).*
