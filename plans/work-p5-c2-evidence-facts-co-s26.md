# P5-C2-EVIDENCE-FACTS-CO-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (4th pass)

**Capture cutoff: 2026-12-17 20:08:47Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth full
pass of the final file** (18:52Z era, 19:16Z CB, 19:40Z CF) — byte-identical at every capture.

## 1. Requested identity — all three claims VERIFIED (4th time)

| Claim | Live at 20:08:47Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | `wc -l`-quadruple: `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff36a7ff2a47d757` — measured exactly as `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | **VERIFIED** |
| Git | 1 path tracked; `git status --porcelain` empty; `git show HEAD:`-blob = same sha | clean, **HEAD-identical** |
| mtime | **2026-12-17 07:52:13Z** — freeze minute, unchanged | frozen |

(One transcription slip to flag honestly: my first echo of the sha above dropped an `8`; the measured value, shown
in full next to it, matches the requested `b3edf050…` prefix and every earlier capture — bytes, not memory, are
the authority here.)

Marker count re-checked: the four decisive lines (`RESULT: PASS` header note, `exit code: 0`, `test result: ok.
72 passed…`, `C2-VERDICT=PASS`) are all present (4/4), at their previously recorded line numbers.

## 2. Review state — two new report-level CRs; strict tally 9 AP / 13 CR

Strict P5-C2 net now **9 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED (was 9/11 at 19:40Z): **19:58:07 CR
`review-work-p5-c2-review-status-fix`** (caught by the census earlier as non-C8 noise — it is C2-scoped) and
**20:01:37 CR `review-work-p5-c2-parity-test-count-c`** — both target *reports about* the parity test counts,
consistent with the wave of review-of-review activity. Newest artifact-relevant approval remains **19:33:08
APPROVED evidence-header-b**; the file set (final + `-s24` 4,249 B + `c2-byte_parity-ubuntu.txt` 4,538 B =
16,338 B, underscore-name trap noted at CF) is unchanged. Census 20:08:31→cutoff: quiet.

## 3. Verdict

**All three requested facts verify exactly for the fourth pass — 7,551 B, 148 fully-terminated lines,
`b3edf050…47d757` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 07:52:13Z, `C2-VERDICT=PASS`
and the 72-passed Rust leg intact.** C2's evidence stays rock-solid while its *reports* keep drawing CRs (two in
the last 10 minutes, 9 AP / 13 CR overall); the criterion-2 gaps are unchanged: no macOS leg, no CI logs
(criterion 13), and the naming traps that keep tripping auditors.
