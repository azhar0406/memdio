# P5-C11-EVIDENCE-FACTS-CR-S26 — c11-no-conditional-ecc-grep.txt (399 B / 9 L / `8c002f6e`), live (4th pass)

**Capture cutoff: 2026-12-17 20:31:45Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth full
pass** (BX 19:07:36Z, CD 19:29:26Z, CK 19:59:52Z) — byte-identical at all four.

## 1. Requested identity — all three claims VERIFIED (4th time)

| Claim | Live at 20:31:45Z | Verdict |
|---|---|---|
| **399 B** | `stat -c %s` = **399** | **VERIFIED** |
| **9 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **9**, fully terminated | **VERIFIED** |
| sha `8c002f6e` | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | **VERIFIED** |
| Git | 1 path tracked; `git status`-typo guard aside, real check `git status --porcelain`-style: porcelain=[]; `git show`-typo guard, real check `git show HEAD:<path>` blob sha = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch second, unchanged | frozen |

**Live corroboration, 4th time:** `grep -c 'except ImportError' memdio/core/encoder.py` = **0** — the
no-conditional-ECC claim remains true against the current tree; the `:7` exit-0 record remains accurate.

## 2. Review state — lines-f wave approval lands on C11

Broad `.*c11` net now **11 APPROVED / 9 CHANGES_REQUESTED / 1 BLOCKED** (was 10/9/1 at CK): the new entry is
**20:22:10 APPROVED `review-work-p5-c11-evidence-lines-f`** — C11's entry in the evidence-lines-f wave (wave
verdicts so far: C1/C3/C10/C11 APPROVED, C9/C12-ish CRs elsewhere), giving C11 a four-deep approval tail on top of
its earlier approvals. The 07:54:11Z test-evidence BLOCKED remains the field's only blocked verdict.
`INDEX:21` still carries the anchorless "pointer to c4" descriptor (no such anchor exists in the 9-line artifact;
documented at BX, CD, CK and now). Census 20:31:14→cutoff: one non-C11 review (`ecc-tests-g`).

## 3. Verdict

**All three requested facts verify exactly for the fourth consecutive pass — 399 B, 9 fully-terminated lines,
`8c002f6e…3ad11e` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z, with
the underlying claim live-corroborated a fourth time (encoder grep count 0).** C11 moves from static to positive
(11/9/1, newest approval 20:22:10Z); its single open item is unchanged: `INDEX:21` needs the "pointer to c4"
phrase anchored to a real target or dropped.
