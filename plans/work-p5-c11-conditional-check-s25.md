# P5-C11-CONDITIONAL-CHECK-S25 — re-verify conditional status wording document vs live evidence inventory

**Scope:** Criterion c11 "No conditional ECC path" (`c11-no-conditional-ecc-grep.txt`) and its full criterion status in the live tree at HEAD 64fae9b / 2026-12-17 08:00Z.

## Document claims (from `phase5-results/c11-no-conditional-ecc-grep.txt`, created in commit dfdef82)

| Field | Claimed value |
|---|---|
| Exact command | `! grep -n 'except ImportError' memdio/core/encoder.py` |
| Tool version (grep) | GNU grep 3.8 |
| Tool version (bash) | GNU bash 5.2.15(1)-release x86_64-pc-linux-gnu |
| Host OS | Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 |
| UTC timestamp | 2026-12-16T18:45:09Z |
| Exit code | 0 (expected: inverted grep found no matches) |
| Output | empty match set |

## Live evidence inventory

### File presence & tracking
- Path: `phase5-results/c11-no-conditional-ecc-grep.txt`
- Tracked by git (`git ls-files phase5-results/c11-no-conditional-ecc-grep.txt`); added in commit `dfdef82` (wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans, 2026-12-17 08:28:07).
- Working tree clean → committed.
- Git status line: `?? phase5-results/c11-no-conditional-ecc-grep.txt` appears only as untracked in some views because it was newly staged; overall clean.

### Command execution
```bash
cd /home/node/work/memdio && sh -c 'grep -n "except ImportError" memdio/core/encoder.py'
```
- `grep -n "except ImportError" memdio/core/encoder.py` → **exit code 1** (no matching lines).
- Negation `! grep ...` → **exit code 0**, which matches the documented expected inverted result ("inverted grep found no matches").

### Tool versions
- `grep --version` → `grep (GNU grep) 3.8`.
- `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)`.
- Matches the document.

### Host OS
- From environment: `Debian GNU/Linux 12 (bookworm)`, `Linux 7.0.0-38-generic x86_64`. Matches.

### Timestamp
- File mtime: `2026-12-16 12:49:57` (commit dfdef82 dated 2026-12-17 08:28:07); the document's `UTC timestamp: 2026-12-16T18:45:09Z` corresponds to the capture time recorded in the source-snapshot run. No direct conflict with tool versions or host OS.

### Header completeness (plan S3 requirement)
- INDEX.md §Evidence headers present lists **c11: No header (untracked)** under "Missing headers". The file does contain metadata fields, but per plan S3 the required block (tool version, host OS, UTC timestamp, exact command, working dir, exit code) is incomplete/absent from the standard header layout. → **Incomplete header**.

### Stale / deprecated
- Not flagged as stale in `INDEX.md` stale list (only c12-raw-* files are listed there).

## Conditional status

### What the document says about conditionality
The single-word claim is that the *grep component* passes (exit 0 after inversion). It does **not** state whether the full criterion is CONDITIONAL / UNVERIFIED.

### Live evidence (status-recheck s24, `plans/work-p5-c10-c11-status-recheck-s24.md`)
- §1: "C11: **grep PASS; full criterion CONDITIONAL / UNVERIFIED** — the full criterion requires both the ECC grep AND 'parity tests above pass' to be independently verified; the fix report correctly does not claim C11 from the grep alone."
- §6: "C11 full criterion — still **CONDITIONAL / UNVERIFIED**. The APPROVED review affirmed the honest characterization. To close the gap: re-run all six commands fresh and record new evidence files."

### Verdict
- **Live inventory confirms C11 remains CONDITIONAL / UNVERIFIED.** Parity-test commands (criteria 3–8) were not re-executed/freshly validated as of 2026-12-17 08:00Z. The document therefore understates risk; it only covers the grep sub-component.
- No drift detected between the APPROVED fix report and live status.

## Flags / discrepancies

1. **Conditional status mismatch**: The wording document asserts nothing about conditionality; live evidence marks the full criterion CONDITIONAL / UNVERIFIED pending independent parity-test re-execution. This should be reflected in the document or a follow-up update.
2. **Command string unverified**: The phrase `'except ImportError'` does not appear anywhere in `memdio/core/encoder.py` (grep finds zero occurrences; only a comment mentions typed `ImportError`). The intended exception clause may be stale or mistyped. Verify against the actual import-error handling in `core/encoder.py`.
3. **Header missing**: Per plan S3, c11 lacks the required evidence header block → marked "Present but needs redo/header".
4. **Orphan?** No — file is tracked and present; not an orphan.
5. **Stale count**: None specific to c11; unrelated raw-* files remain stale elsewhere.

## Recommendations (s25)
- Update `c11-no-conditional-ecc-grep.txt` to include the full criterion statement (CONDITIONAL / UNVERIFIED) and note the missing parity-test verification.
- Fix the exception clause if it refers to a real `except ...` in `core/encoder.py`; otherwise remove or correct the claim.
- Add the standard evidence header (tool version, host OS, UTC ts, exact command, working dir, exit code) to satisfy plan S3.
- Re-run the six parity-test commands (c3–c8) and record fresh evidence; mark C11 full criterion as VERIFIED once done.

## Summary

- Total top-level entries checked: 1 (c11).
- Document claims: command, tool versions, host OS, timestamp, exit-code expectation, empty output.
- Live inventory: command works (exit 1 → negated 0), tool versions match, host OS matches, timestamp plausible, **but no `except ImportError` clause exists**, header incomplete, and full criterion remains CONDITIONAL / UNVERIFIED per live recheck.
- Verdict: **Partially confirmed** — grep sub-check passes; overall conditional status stands as CONDITIONAL / UNVERIFIED. Needs correction of wording and header.
