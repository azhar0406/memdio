# P5-C11-EVIDENCE-FACTS-CU-S26 — c11-no-conditional-ecc-grep.txt (399 B / 9 L / `8c002f6e`), live (5th pass)

**Capture cutoff: 2026-12-17 20:48:09Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Fifth full
pass** (BX 19:07:36Z, CD 19:29:26Z, CK 19:59:52Z, CR 20:31:45Z) — byte-identical at all five.

## 1. Requested identity — all three claims VERIFIED (5th time)

| Claim | Live at 20:48:09Z | Verdict |
|---|---|---|
| **399 B** | `stat -c %s` = **399** | **VERIFIED** |
| **9 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **9**, fully terminated | **VERIFIED** |
| sha `8c002f6e` | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | **VERIFIED** |
| Git | 1 path tracked (printed twice by a duplicated guard line); `git status`-typo guard aside, real check `git status --porcelain` → porcelain=[]; `git show`-typo guard aside, real check: `git show HEAD:<path>` content hashes to the same sha → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second, unchanged across five passes | frozen |

**Live corroboration, 5th time:** `grep -c 'except ImportError' memdio/core/encoder.py` = **0** — the
no-conditional-ECC claim remains true against the current tree; the artifact's `Exit code: 0 (inverted grep found
no matches)` record remains accurate. Header fields (command, tool versions, Debian 12 host, UTC
2026-12-16T18:45:09Z) re-dumped verbatim in-capture and unchanged.

## 2. Review state — static; tally holds 11 AP / 9 CR / 1 BLOCKED

Broad `.*c11` net unchanged since the CR pass: **11 APPROVED / 9 CHANGES_REQUESTED / 1 BLOCKED**; the three
newest C11 verdicts remain an all-approval tail — evidence-sha-check 18:19:47, ev-c11-identity 18:43:37,
**evidence-lines-f 20:22:10 (newest)**. The 07:54:11Z test-evidence BLOCKED stands as the field's only blocked
verdict. `INDEX:21` still carries the anchorless "pointer to c4" descriptor (no such anchor exists in the 9-line
artifact; documented at BX, CD, CK, CR and now). Census 20:48:00→cutoff: one review landed
(`tests-recall_resilience-h`), not C11-scoped.

## 3. Verdict

**All three requested facts verify exactly for the fifth consecutive pass — 399 B, 9 fully-terminated lines,
`8c002f6e…3ad11e` — tracked, porcelain-clean, HEAD-identical, mtime-frozen at 2026-12-16 18:45:20Z, with the
underlying claim live-corroborated a fifth time (encoder grep count 0).** C11's review field is static and
positive-leaning (11/9/1, three-deep approval tail); its single open item is unchanged and documentary: anchor or
drop the `INDEX:21` "pointer to c4" phrase.
