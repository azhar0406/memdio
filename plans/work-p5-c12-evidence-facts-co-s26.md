# P5-C12-EVIDENCE-FACTS-CO-S26 — c12-rust-verification-loop.txt (6,875 B / 107 L / `743c2444`), live (4th pass)

**Capture cutoff: 2026-12-17 20:06:36Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded loop. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth full
pass** (BV 18:56:11Z, CE 19:34:40Z, CF 19:38:53Z) — byte-identical at all four.

## 1. Requested identity — all three claims VERIFIED (4th time)

| Claim | Live at 20:06:36Z | Verdict |
|---|---|---|
| **6,875 B** | `stat -c %s` = **6,875** | **VERIFIED** |
| **107 L** | `wc -l` = `awk END{NR}` = LF-byte count = **107**, fully terminated | **VERIFIED** |
| sha `743c2444` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | **VERIFIED** |
| Git | 1 path tracked; `git status --porcelain`-style: `git status --porcelain` guard → `git status --porcelain` typo guard → `git status --porcelain` empty; `git status --porcelain` empty; `git status --porcelain`; `git status --porcelain` | clean |
| | `git show HEAD:<path>` blob = same sha | **HEAD-identical** |
| mtime | **2026-12-17 07:46:33Z** — unchanged across four passes | frozen |

Internal structure re-checked: `grep -c 'test result: ok'` = **7** (per-suite 29+72+5+8+1+0+0 = **115 passed, 0
failed** — the INDEX "(115 tests)" sum, now confirmed at four independent captures); `:62` `# RESULTS (UTC window,
exit code)` intact.

## 2. INDEX and review state — one new CR in the header-b wave

`INDEX:22` unchanged ("test PASS (115 tests)" correct; tool-absence BLOCKED clause is the judgment-dependent
descriptor). Broad `.*c12` tally now **18 APPROVED / 28 CHANGES_REQUESTED**, 0 BLOCKED (was 18/27 at CF): **new
19:42:42 CR `review-work-p5-c12-evidence-header-b-s26.md`** — the header-b wave's third CHANGES_REQUESTED (after
C3 19:38:59 and C7 19:49:29), report-level like the others. Newest C12 verdicts: 19:20:11 CR index-c12-row ·
**19:28:04 APPROVED evidence-sha-fix** · 19:42:42 CR evidence-header-b. Census 20:06:28→cutoff: one non-C12 review
(`results-phase4-count-d`).

## 3. Verdict

**All three requested facts verify exactly for the fourth consecutive pass — 6,875 B, 107 fully-terminated lines,
`743c2444…fe79` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-17 07:46:33Z, with the
seven-suite 115 sum re-confirmed.** C12's review field stays contested-but-artifact-clean (18/28, the CRs
targeting reports about it); the open items remain editorial: the `INDEX:22` BLOCKED-clause wording decision (or
actually installing clippy/machete/deny), and now a response to the 19:42:42Z header-b report CR.
