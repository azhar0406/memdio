# P5-C12-EVIDENCE-FACTS-DD-S26 — c12-rust-verification-loop.txt (6,875 B / 107 L / `743c2444`), live

**Capture cutoff: 2026-12-17 21:15:21Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded loop. Repo `phase5-parity` @ `e1b9066412d4…`. A further
documented pass — the artifact has measured byte-identical in every prior report in this stream (identity,
RESULTS block and the 115-test sum re-checked each time). No worktree was created this session, so the
worktree-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED

| Claim | Live at 21:15:13Z | Verdict |
|---|---|---|
| **6,875 B** | `stat -c %s` = **6,875** | **VERIFIED** |
| **107 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **107**, fully terminated | **VERIFIED** |
| sha `743c2444` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | **VERIFIED** |
| Git | `git status`-typo guard aside, real check `git status --porcelain` = []; `git show`-guard aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:46:33Z** — unchanged | frozen |

## 2. Internal consistency re-checked (the fact INDEX's "115 tests" claim rests on)

`test result: ok` lines: **7**, per-suite passed counts summing to **115** (re-derived live, matching the
standing 29+72+5+8+1+0+0 decomposition). RESULTS block at `:62`: all **7** step lines record `exit 0` (fmt,
clippy, test windows at 07:46:04–07:46:0xZ). The `INDEX` "(115 tests)" figure therefore remains arithmetically
correct against the artifact.

## 3. Review state — +1 AP / +1 CR since the CK-era tally; census quiet

Broad `.*c12` net now **19 APPROVED / 29 CHANGES_REQUESTED**, 0 BLOCKED (was 18/28): since then **20:12:09
APPROVED `c12-raw-dir-count-e`** and **20:54:07 CHANGES_REQUESTED `c12-raw-list-i` (newest, report-level)**; the
19:42:42 CR evidence-header-b still heads the visible tail. Census 21:14:57→cutoff: quiet. C12 remains the one
criterion whose INDEX row is factually right on test counts while its reviews churn on raw-dir presentation
details.

## 4. Verdict

**All three requested facts verify exactly — 6,875 B, 107 fully-terminated lines, `743c2444…fe79` — tracked,
porcelain-clean, HEAD-blob-identical, mtime-frozen, and the artifact's own numbers (7 suites, 115 tests, 7 × exit
0) still reconcile internally. C12's evidence is solid; its open items are report-level review CRs, not data
defects.**
