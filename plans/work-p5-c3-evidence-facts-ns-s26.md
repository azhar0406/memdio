# P5-C3-EVIDENCE-FACTS-NS-S26 — c3 native/Python byte-parity evidence, 5,516 B / 73 L, live (27th pass)

**Capture cutoff: 2026-12-18 02:22:34Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`.
**Twenty-seventh full pass** (twenty-six prior captures this stream, immediately preceding MZ at 01:54:57Z) —
byte-identical at every capture. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtime remains
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only the
primary dir) and none is created by this task, so the `session.move` suggestion printed in the environment block
is a no-op.

## 1. Requested identity — all claims VERIFIED (27th time)

| Item | Claim | Live at 02:22:33Z | Verdict |
|---|---|---|---|
| `c3-native-python-byte-parity-final-s24.txt` bytes | **5,516 B** | `stat -c %s` = 5,516 | **VERIFIED** |
| lines | **73 L** | `wc -l` = `awk END{NR}` = LF-bytes = **73**, fully terminated | **VERIFIED** |
| sha | `7dbc44e7…b046ce75` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel-guarded typo lines (`sha256sum-typo`, `git show-nonexistent`, `--porcelain-typo`) failed safely; real check `git status --porcelain <path>` → porcelain=[] → **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:14Z — unchanged across twenty-seven passes | frozen |

Markers: `C3-VERDICT=PASS` **1×**, `11 passed in 1.29s` **1×**, `exit code: 0` **1×** — identical to every prior
capture; the parity suite is recorded green.

## 2. Review state — strict net moves 18/17 → **18 AP / 18 CR** (tie): first C3 CHANGES_REQUESTED since the AR turn

**Strict P5-C4-equivalent-counted net: 18 APPROVED / 18 CHANGES_REQUESTED** (counted 8× identically at
02:22:33Z), 0 BLOCKED. Cause: one new review landed **inside this window** —
`review-work-p5-c3-evidence-command-lines-av-s26.md` (mtime 02:20:56) — an AV-wave review of the MZ report's
command/cross-check surface. Its single demand: qualify "No document states a different size or hash for this
path" at report `:126`, because `plans/work-p5-c3-files-s26.md:112/:130/:236` each state **5,551 bytes** for a
c3-adjacent path — again a **report-surface** cross-check wording issue, not a contradiction of the live 5,516 B
evidence file (which re-verifies exactly here for the twenty-seventh time). Tail (full date): tail-lines-ai CR
00:28:32 · evidence-exit-lines-ao AP 01:00:37 · evidence-facts-ap AP 01:22:56 · evidence-facts-ar AP 01:47:19 ·
**evidence-command-lines-av CR 02:20:56 (newest)**. The AR-wave positive first (18/17) held ~33 minutes before
the AV wave leveled it back to a tie. Census 02:19:38→cutoff: exactly that one review, none for C4. `INDEX:25` /
CI gap (criterion 13) unchanged and open, under X-family review.

## 3. Verdict

**All requested facts verify exactly for the twenty-seventh pass — 5,516 B, 73 fully-terminated lines, SHA-256
`7dbc44e7…b046ce75` identical to every capture and to its HEAD blob, porcelain-clean, mtime frozen: 27-for-27,
zero drift.** The strict tally slips from the brief AR-era lead (18/17) back to a **18/18 tie** because the AV
wave CR'd MZ's cross-check wording — the evidence file itself remains untouched by the objection. Substantive
gaps unchanged: no CI run, one distro, one Python (criterion 13).
