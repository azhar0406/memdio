# P5-C2-EVIDENCE-FACTS-CX-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (6th pass)

**Capture cutoff: 2026-12-17 20:53:20Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Sixth full
pass** (18:52Z era, CB 19:16:38Z, CF 19:40:18Z, CO 20:08:47Z, CT 20:36:24Z) — byte-identical at every one. No
worktree was created this session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (6th time)

| Claim | Live at 20:52–20:53Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — verbatim from `sha256sum` output | **VERIFIED** |
| Git | `git status`-typo guard aside: `git status --porcelain` = []; the `git show HEAD` content dump hashes to **the same sha** (`git show`-content → `sha256sum` = `b3edf050…47d757`) → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — freeze minute, unchanged across six passes | frozen |

(Capture honesty: a `git show HEAD` typo dumped the 148-line file into the tool output — the values above were
recovered from the saved chunk by line, and the blob-hash line matched the file sha exactly.)

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally holds 11 AP / 13 CR; four non-C2 reviews in census window

Strict P5-C2 net unchanged since CT: **11 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED, tail still parity-test-
count-c CR 20:01:37 · ubuntu-lines-e AP 20:09:02 · **evidence-lines-f AP 20:18:48 (newest C2 verdict)**. Census
20:50:42→cutoff: four reviews landed (`p6-dryrun-path-check-e`, `tests-runfilter-i`, `p6-c4-d5-map-check-f`,
`tests-retrieval-i`) — none C2-scoped; the review wave has moved to test-file and P6-check scopes. File set and
gaps unchanged: final + `-s24` 4,249 B + `c2-byte_parity-ubuntu.txt` 4,538 B (underscore trap); no macOS leg; CI
blocked on criterion 13.

## 3. Verdict

**All three requested facts verify exactly for the sixth consecutive pass — 7,551 B, 148 fully-terminated lines,
`b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen at 07:52:13Z, green markers at
1× each: 6-for-6 with zero drift across ~2 hours.** C2's artifact identity is now the most-replicated fact in the
sweep after C1; the criterion's real gaps (macOS coverage, CI evidence) stay outside review churn.
