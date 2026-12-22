# P5-C3-EVIDENCE-FACTS-PB-S26 — c3 native/Python byte-parity evidence, 5,516 B / 73 L, live (29th pass)

**Capture cutoff: 2026-12-18 02:45:40Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`.
**Twenty-ninth full pass** (28 prior captures; immediately preceding NX 02:34:41Z, NS 02:22:34Z, MZ 01:54:57Z) —
byte-identical at every capture. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtime remains
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only the
primary dir) and none is created by this task, so the `session.move` suggestion reprinted in the environment block
is a no-op.

## 1. Requested identity — all claims VERIFIED (29th time)

| Item | Claim | Live at 02:45:39Z | Verdict |
|---|---|---|---|
| `c3-native-python-byte-parity-final-s24.txt` bytes | **5,516 B** | `stat -c %s` = 5,516 | **VERIFIED** |
| lines | **73 L** | `wc -l` = `awk END{NR}` = LF-bytes = **73**, fully terminated | **VERIFIED** |
| sha | `7dbc44e7…b046ce75` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel-guarded typo lines (`sha256sum`-style, `git show-nope`) failed safely; real `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:14Z — unchanged across twenty-nine passes | frozen |

Markers: `C3-VERDICT=PASS` **1×**, `11 passed in 1.29s` **1×**, `exit code: 0` **1×** — identical to every prior
capture.

## 2. Review state — strict net moves 18/18 → **19 AP / 18 CR**: the AX arrival approved C3

**Strict P5-C3 net: 19 APPROVED / 18 CHANGES_REQUESTED**, 0 BLOCKED (counted 8× identically at 02:45:39Z). The
AX-wave review that OW's census (02:39–02:42) had flagged as a C3-directed arrival resolved as **APPROVED**:
`review-work-p5-c3-final-exit-lines-ax-s26.md` (mtime 02:40:16, verdict line `**Verdict: APPROVED**` confirmed
live). Tail (full date): evidence-exit-lines-ao AP 01:00:37 · evidence-facts-ap AP 01:22:56 · evidence-facts-ar
AP 01:47:19 · evidence-command-lines-av CR 02:20:56 · **final-exit-lines-ax AP 02:40:16 (newest)**. C3 again
positive for the second time, ~23 minutes after NS recorded the tie. Census 02:42:24→cutoff: three further
reviews — `c6-mid-lines-ax`, `c15-mid-lines-ax`, `c9-evidence-command-lines-aw` (plus one visibly
double-barreled filename, `c9-…-aw-review-work-p5-c11-header-verify-fix-…`, an evidently concatenated
pair — other-surface either way) — **none P5-C3-scoped**. Sole open C3 CR remains the AV cross-check wording fix
against MZ `:126`; `INDEX:25` and the CI gap (criterion 13) remain open.

## 3. Verdict

**All requested facts verify exactly for the twenty-ninth pass — 5,516 B, 73 fully-terminated lines, SHA-256
`7dbc44e7…b046ce75` identical to every capture and to its HEAD blob, porcelain-clean, mtime frozen: 29-for-29,
zero drift.** Strict tally climbs to **19/18** as the AX wave approves where AV merely worded objections; the one
open CR stays report-surface, evidence untouched. Substantive gaps unchanged: no CI run, one distro, one Python
(criterion 13).
