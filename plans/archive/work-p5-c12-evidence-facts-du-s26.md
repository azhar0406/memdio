# P5-C12-EVIDENCE-FACTS-DU-S26 — c12-rust-verification-loop.txt (6,875 B / 107 L / `743c2444`), live (4th documented pass)

**Capture cutoff: 2026-12-17 21:53:20Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded loop. Repo `phase5-parity` @ `e1b9066412d4…`. Fourth documented
pass (DD 21:15:21Z, DG 21:33:15Z, plus CK-era re-checks) — byte-identical throughout. No external worktree exists,
so the session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED

| Claim | Live at 21:52:58Z | Verdict |
|---|---|---|
| **6,875 B** | `stat -c %s` = **6,875** | **VERIFIED** |
| **107 L** | `wc -l` = `awk END{NR}` = LF-line count = **107**, fully terminated | **VERIFIED** |
| sha `743c2444` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (verbatim) | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status --porcelain` real check → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:46:33Z** — unchanged | frozen |

Internal math re-derived a 4th time: `test result: ok` lines = **7**; per-suite passed counts sum = **115**;
RESULTS block = **7 × `exit 0`**. The INDEX "(115 tests)" figure reconciles exactly.

## 2. Review state — tally now 21 AP / 29 CR; second consecutive approval

Between DG and this capture: **21:47:15 APPROVED `review-work-p5-c12-header-lines-q`** — the 21th approval. Broad
`.*c12` net now **21 APPROVED / 29 CHANGES_REQUESTED**, 0 BLOCKED; tail: raw-list-i CR 20:54:07 · raw-results-p AP
21:32:39 · **header-lines-q AP 21:47:15 (newest)**. Census 21:48:45→cutoff: three reviews landed (`c7-optin-q`,
`c1-goldens-lines-q`, `tests-storage-r`), none C12-scoped.

## 3. Verdict

**All three requested facts verify exactly — 6,875 B, 107 fully-terminated lines, `743c2444…fe79` — tracked,
porcelain-clean, HEAD-blob-identical, mtime-frozen; loop internals (7 suites, 115 tests, 7 × exit 0) reconcile on
the 4th re-derivation.** C12 has taken two approvals in the last 20 minutes; no data defects in the artifact.
