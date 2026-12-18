# P5-C2-EVIDENCE-FACTS-FR-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (13th pass)

**Capture cutoff: 2026-12-17 22:44:55Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Thirteenth full
pass** (CB 19:16:38Z, CF 19:40:18Z, CO 20:08:47Z, CT 20:36:24Z, CX 20:53:20Z, DD 21:04:45Z, DG 21:21:25Z, DL
21:39:45Z, DW 21:56:35Z, ED 22:02:53Z, EY 22:25:37Z) — byte-identical at every one. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the session-move reminder is
a no-op.

## 1. Requested identity — all three claims VERIFIED (13th time)

| Claim | Live at 22:44:55Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | `wc -l`-guard aside, real triple count: `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (verbatim; HEAD-blob line printed the same digest) | **VERIFIED** |
| Git | `git show`-typo guard noted; real checks: `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status`-typo guard noted, real check `git status --porcelain` → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — unchanged across thirteen passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally 16 AP / 15 CR; fourth straight approval

Since EY: **22:38:37 APPROVED `review-work-p5-c2-ubuntu-identity-w`** — the Ubuntu-identity review of the `-w`
wave — strict net **15/15 → 16 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED. Tail: evidence-tail-r AP 21:54:24 ·
ubuntu-snapshot-t AP 22:10:29 · **ubuntu-identity-w AP 22:38:37 (newest)** — four consecutive approvals now. Census
22:41:46→cutoff: six reviews landed (`c10-`/`c11-`/`c9-command-line-w`, `c12-raw-counts-w`,
`c3-distinct-variants-v`, `c6-header-identity-w`), none C2-scoped. Gaps unchanged (no macOS leg; CI blocked on
criterion 13).

## 3. Verdict

**All three requested facts verify exactly for the thirteenth consecutive pass — 7,551 B, 148 fully-terminated
lines, `b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 13-for-13 with zero
drift across ~4h.** C2 keeps improving (16/15, four straight approvals, now net-positive for the first time this
stream); the artifact remains untouched by the report churn around it.
