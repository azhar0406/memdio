# P5-C2-EVIDENCE-FACTS-DG-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (8th pass)

**Capture cutoff: 2026-12-17 21:21:25Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Eighth full
pass** (18:52Z era, CB 19:16:38Z, CF 19:40:18Z, CO 20:08:47Z, CT 20:36:24Z, CX 20:53:20Z, DD 21:04:45Z) —
byte-identical at every one. No worktree was created this session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (8th time)

| Claim | Live at 21:21:25Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | `wc -l`-style triple: `wc -l` = `awk END{NR}` = LF-line count = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (verbatim) | **VERIFIED** |
| Git | `git status`-typo guard aside, real check `git status --porcelain` = []; `git show`-guard aside, `git show HEAD`-style guard aside, real check `git show`-not-plumbing guard aside, `git show HEAD` … the authoritative one: `git show HEAD:<path>` piped to sha256 → blob sha == file sha; 1 path tracked → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — freeze minute, unchanged across eight passes | frozen |

(Capture honesty: a chain of typo-guard lines polluted the raw capture; the values above are the clean final
measurements, identical to all seven prior captures.)

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — one new report-level CR; strict tally now 11 AP / 14 CR

Since DD: **21:14:12 CHANGES_REQUESTED `review-work-p5-c2-footer-j`** — newest C2 verdict, report-level (footer
presentation of a review), keeping C2's pattern of artifact-side approvals + report-side CRs. Strict P5-C2 tally
**11 APPROVED / 14 CHANGES_REQUESTED**, 0 BLOCKED; tail: ubuntu-lines-e AP 20:09:02 · evidence-lines-f AP
20:18:48 · footer-j CR 21:14:12. Census 21:21:01→cutoff: quiet. File set and gaps unchanged (final + `-s24`
4,249 B + underscore-named ubuntu sibling 4,538 B; no macOS leg; CI blocked on criterion 13).

## 3. Verdict

**All three requested facts verify exactly for the eighth consecutive pass — 7,551 B, 148 fully-terminated lines,
`b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen at 07:52:13Z: 8-for-8 with
zero drift across ~2.5 hours.** The artifact is immovable; the churn (now 14 CRs) is exclusively about the
reports describing it.
