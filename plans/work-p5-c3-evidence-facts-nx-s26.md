# P5-C3-EVIDENCE-FACTS-NX-S26 — c3 native/Python byte-parity evidence, 5,516 B / 73 L, live (28th pass)

**Capture cutoff: 2026-12-18 02:34:41Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`.
**Twenty-eighth full pass** (27 prior captures this stream; immediately preceding NS at 02:22:34Z, before that MZ
01:54:57Z) — byte-identical at every capture. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtime
remains 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only
the primary dir) and none is created by this task, so the `session.move` suggestion printed in the environment
block is a no-op.

## 1. Requested identity — all claims VERIFIED (28th time)

| Item | Claim | Live at 02:34:40Z | Verdict |
|---|---|---|---|
| `c3-native-python-byte-parity-final-s24.txt` bytes | **5,516 B** | `stat -c %s` = 5,516 | **VERIFIED** |
| lines | **73 L** | `wc -l` = `awk END{NR}` = LF-bytes = **73**, fully terminated | **VERIFIED** |
| sha | `7dbc44e7…b046ce75` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel-guarded typo lines (`sha256sum`-style, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:14Z — unchanged across twenty-eight passes | frozen |

Markers: `C3-VERDICT=PASS` **1×**, `11 passed in 1.29s` **1×**, `exit code: 0` **1×** — identical to every prior
capture.

## 2. Review state — strict net holds the 18 AP / 18 CR tie; census very busy, zero strict-C3 arrivals

**Strict P5-C3 net unchanged: 18 APPROVED / 18 CHANGES_REQUESTED**, 0 BLOCKED (counted 8× identically at
02:34:40Z). Tail unchanged — evidence-exit-lines-ao AP 01:00:37 · evidence-facts-ap AP 01:22:56 ·
evidence-facts-ar AP 01:47:19 · **evidence-command-lines-av CR 02:20:56 (newest, the AV-wave wording objection
against MZ `:126` recorded in NS)**. Census 02:24:02→cutoff: **nine** reviews landed —
`c12-evidence-command-lines-av`, `c12-raw-repro-ag`, `c15-approval-status-fix`, `c16-brief-repro-ag`,
`c4-evidence-command-lines-av`, `c5-evidence-command-lines-aw`, `c8-green-command-lines-av`,
`low-criteria-10-aq`, `low-criteria-2-aq` — the AV→AW wave sweeping c4/c5/c8/c12/c15/c16 and the low-criteria
AQ pair; **none P5-C3-scoped**, so C3 stays exactly where NS left it (tied). The same AV family's pattern
(cross-check/command-line citation wording, not evidence data) predicts any future C3 AV arrival would also be
report-surface. Also this hour: the harness-verify document fix (separate surface) was filed at 02:34:21Z.
`INDEX:25` and the CI gap (criterion 13) remain open.

## 3. Verdict

**All requested facts verify exactly for the twenty-eighth pass — 5,516 B, 73 fully-terminated lines, SHA-256
`7dbc44e7…b046ce75` identical to every capture and to its HEAD blob, porcelain-clean, mtime frozen: 28-for-28,
zero drift.** Strict tally holds the 18/18 tie from NS; the sole open C3 CR is a report-surface cross-check
wording fix, the evidence file itself untouched. Substantive gaps unchanged: no CI run, one distro, one Python
(criterion 13).
