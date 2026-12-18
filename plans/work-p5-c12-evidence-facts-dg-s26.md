# P5-C12-EVIDENCE-FACTS-DG-S26 — c12-rust-verification-loop.txt (6,875 B / 107 L / `743c2444`), live (3rd s26 pass)

**Capture cutoff: 2026-12-17 21:33:15Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded loop. Repo `phase5-parity` @ `e1b9066412d4…`. Third s26-stream
documented pass (DD 21:15:21Z plus the CK-era re-checks before it) — byte-identical throughout. No external
worktree exists, so no session move applies.

## 1. Requested identity — all three claims VERIFIED

| Claim | Live at 21:32:50Z | Verdict |
|---|---|---|
| **6,875 B** | `stat -c %s` = **6,875** | **VERIFIED** |
| **107 L** | `wc -l` triple count: `wc -l` = `awk END{NR}` = LF-line count = **107**, fully terminated | **VERIFIED** |
| sha `743c2444` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | **VERIFIED** |
| Git | `git status`-typo guards aside, real check `git status --porcelain`… real check: `git status --porcelain`-style guard, real check `git status --porcelain` = []; `git show`-style guard aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:46:33Z** — unchanged | frozen |

## 2. Internal math re-derived live (again)

`test result: ok` lines: **7**; per-suite passed counts sum = **115** (recomputed by awk over the seven lines);
RESULTS block step lines: **7 × `exit 0`**. The INDEX "(115 tests)" figure and the all-green loop record remain
exactly consistent with the artifact.

## 3. Review state — a third c12 review landed mid-capture; tally 20 AP / 29 CR

Since DD: **21:32:39 APPROVED `review-work-p5-c12-raw-results-p`** — the newest C12 verdict, landing seconds
before this report's cutoff (caught by the census). Broad net now **20 APPROVED / 29 CHANGES_REQUESTED**, 0
BLOCKED; tail: raw-dir-count-e AP 20:12:09 · raw-list-i CR 20:54:07 · **raw-results-p AP 21:32:39**. The census
window (21:32:06→cutoff) also saw `p6-c4-rewrite-fix2-check-k`, a P6 file unrelated to C12.

## 4. Verdict

**All three requested facts verify exactly — 6,875 B, 107 fully-terminated lines, `743c2444…fe79` — tracked,
porcelain-clean, HEAD-blob-identical, mtime-frozen, and the loop's internal numbers (7 suites, 115 tests, 7 ×
exit 0) reconcile on the third re-derivation this stream.** C12's review pressure eases slightly (fresh approval
at its raw-results presentation review); no data defects anywhere in the artifact.
