# P5-C2-EVIDENCE-FACTS-JM-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (18th pass)

**Capture cutoff: 2026-12-18 00:02:28Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Eighteenth full
pass** (CB–DL and DW/ED/EY yesterday eve, FR 22:44:55Z, GI 23:00:05Z, HQ 23:19:18Z, IF 23:28:12Z, IQ 23:39:30Z) —
byte-identical at every one, now crossing the midnight boundary. Session state confirmed via ctx_resume; no
external worktree exists (worktree list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (18th time)

| Claim | Live at 00:02:28Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | triple count: `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD-blob digest printed **identical**, side by side | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status`-style guard noted (one plain `git status` echo), real check `git status --porcelain <path>` → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — unchanged across eighteen passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally 17 AP / 17 CR: the AD wave CRs C2 too (documentary)

Since IQ: **`review-work-p5-c2-criteria-exact-ad` (CHANGES_REQUESTED, just after midnight ≈00:00Z)** — the AD-wave
criteria-exactness review that already CR'd C3 (23:42:15) and C1 (23:46:41) now asks C2's report for the same
surface changes (artifact data itself matches again, section 1). Strict net **17/16 → 17 APPROVED / 17
CHANGES_REQUESTED**, 0 BLOCKED (counted 8× identically) — level. Note: the tail listing sorts by time-of-day
string, which places the post-midnight file oddly early; the census confirms its date (2026-12-18). Tail (by date):
ubuntu-identity-w AP 22:38:37 · evidence-command-y CR 22:58:00 · criteria-exact-aa AP 23:06:04 · criteria-exact-ad
CR ≈00:00Z (newest). Census 23:59:31→cutoff: four reviews landed (`c2-`/`c10-`/`c15-criteria-exact-ad`,
`c3-criteria-exact-ae`), one C2-scoped (the CR). Gaps unchanged (no macOS leg; CI blocked on criterion 13).

## 3. Verdict

**All three requested facts verify exactly for the eighteenth consecutive pass — 7,551 B, 148 fully-terminated
lines, `b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 18-for-18 with zero
drift across ~17 hours.** C2 level at 17/17; the AD CR is report-surface like its C1/C3 siblings. Open items:
answer criteria-exact-ad, macOS leg, CI=0.
