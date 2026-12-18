# P5-C12-CANONICAL-CHECK-S26 — canonical C12 record: verdict + exit codes (live)

**Task:** Verify, live and read-only, the C12 canonical record
(`phase5-results/c12-rust-verification-loop.txt`): the verdict marker, the count of `exit 0`
lines, and the single `C12-VERDICT=PASS`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence
file was edited; no Git mutation; no network; no cargo/pytest/benchmark run.
**Capture:** 2026-12-17T14:12Z (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. File identity (live, re-measured)

| Fact | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Bytes / Lines | **6,875 / 107** |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git | `100644 4bc8a7848e1deeb4cfcd0bd2844f841de187ffee 0` — tracked, unmodified |
| Final-snapshot tree copy | byte-identical (sha256 recomputed over `source-snapshot-final-s24/tree/...` matches manifest entry `743c2444…`, 6,875 B) |

## 2. Results table — live state (ROWS 1–7, one per command)

RESULTS block lines 62–69 (all `exit 0`, all UTC windows shown):

| # | Command | `exit 0` line | UTC window |
|---|---|---|---|
| 1 | fmt | **YES** (line 63) | 07:46:04Z..07:46:05Z |
| 2 | clippy | **YES** (line 64) | 07:46:05Z..07:46:07Z |
| 3 | test | **YES** (line 65) | 07:46:07Z..07:46:08Z |
| 4 | machete | **YES** (line 66) | 07:46:08Z..07:46:08Z |
| 5 | deny | **YES** (line 67) | 07:46:08Z..07:46:09Z |
| 6 | maturin | **YES** (line 68) | 07:46:09Z..07:46:10Z |
| 7 | pytest | **YES** (line 69) | 07:46:10Z..07:46:11Z |

**All 7 commands report `exit 0`. 7 / 7 = 100%.**

### Full `exit 0` count (whole file)

`grep -c "exit 0" phase5-results/c12-rust-verification-loop.txt` = **8** — the 7 RESULTS lines
(63–69) plus one re-run / reference line (line 93, `11 passed in 1.38s  (exit 0)` — native-parity
re-execution note). **No nonzero exit code appears anywhere in the file**: the only exit code
token in the whole file is `exit 0`.

## 3. Verdict marker (live)

```
Line 107: # C12-VERDICT=PASS
```

`grep -c "VERDICT=" phase5-results/c12-rust-verification-loop.txt` → **1** (exactly one verdict
marker in the file, line 107, value PASS). No FAIL/ERROR/ABORT strings anywhere.

### Verdict + exit-code summary

| Item | Value |
|---|---|
| Rows 1–7 exit-0 | **YES / YES / YES / YES / YES / YES / YES** (7/7) |
| Total `exit 0` lines in file | 8 (7 RESULTS + 1 re-run reference, line 93) |
| Nonzero exits | 0 |
| Single `C12-VERDICT=PASS` (line 107) | **YES** (only verdict marker in file) |
| Expected / recorded verdict match | PASS = PASS ✓ |

## 4. Evidence trail (for auditability)

- **RESULTS with exit codes**: file lines 62–69 (7 exit-0 markers).
- **Re-run reference**: line 93 (`11 passed in 1.38s (exit 0)`) — python-native parity assertion, distinct from the 7 RESULTS.
- **Single verdict**: line 107 (`# C12-VERDICT=PASS`) — the only `VERDICT=` marker in the file.
- **Zero nonzero exits**: byte scan confirms the only exit-code token in the file is `exit 0` (8×).
- **Out-of-loop bindings**: native .so sha256 `d70bd1e9…8bfd6a5`, build_id `142fc95a…`, pytest
  `11 passed in 1.38s` (line 93); source of the `exit 0` marker for test+machete+deny+fmt+clippy is the RESULTS block, not an independent re-run line.

## 5. Cross-references

- **File is the canonical, non-clobber** C12 record. Superseded in its own line 101 (referenced
  above as `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` — 531 L / 23,812 B).
- **Source of 107-line / 6,875-byte identity**: file records its own `wc -l` self-consistency
  at line 27 (per `work-p5-c12-file-lines-s26.md`); live re-measurement matches.
- **Raw logs** (referenced in file line 100): `phase5-results/c12-raw-final-s24-fix2/` — 7
  per-command logs + summary. Not required for this check; cited only for completeness.

## 6. Notes

1. **No re-execution at current HEAD (`e1b9066`)** was performed. This reads the file at HEAD
   capture; the loop ran at the historical `64fae9b`. No source / toolchain / lockfile change is
   claimed here — the 7 exit-0 markers and the verdict are recorded facts in the file, not a live
   re-measurement.
2. **The `exit 0` count (8) is a file-wide count.** Row 8 in the requested table maps to line 93
   (the python-native re-run note, `(exit 0)`), which is outside the 7 RESULTS lines — it is
   recorded here for completeness so the 8 total is fully accounted for.
3. **Single verdict marker confirmed**: exactly one `C12-VERDICT=` is present (line 107,
   `PASS`); no FAIL, ABORT, or ERROR tokens anywhere in the file.
4. **The `7 / 7` exit-0 outcome is the loop's result**, not the python native parity re-run
   (11 passed, line 93). The two are distinct: 7 RESULTS = 5 cargo + maturin + pytest; 1
   reference = native parity after a separate re-verify. The python `11 passed` is not one of
   the 7 lines.

## Conclusion

The canonical C12 record `phase5-results/c12-rust-verification-loop.txt` is tracked and
unmodified at HEAD `e1b9066`, 6,875 B / 107 lines, SHA-256 `743c2444edc7f215…76fe79`.
**All 7 loop commands report `exit 0` (7/7 = 100%).** The file-wide `exit 0` count is **8**
(7 RESULTS + 1 re-run reference line 93). **A single `C12-VERDICT=PASS`** appears at line 107;
no other verdict marker, exit-failure, FAIL, ABORT, or ERROR token is present. File identity
matches the final-snapshot manifest entry and the byte-identical tree copy. The expected
verdict (PASS) and recorded verdict (`C12-VERDICT=PASS`) are consistent. No nonzero exit code
appears anywhere in the file. All requested facts reproduce live.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no cargo/pytest/benchmark run.*