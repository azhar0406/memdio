# P5-C2-APPROVAL-FACTS-BQ-S26 — C2 latest review verdicts + evidence state, live

**Capture cutoff: 2026-12-17 18:41:52Z** (evidence identity re-measured 18:39:46Z — seventh byte-identical read
today). Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run.
Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Evidence state (18:39–18:41Z)

Three C2 artifacts, all tracked, `git status --porcelain` empty for each:

| File | Size | Lines | SHA-256 | mtime |
|---|---|---|---|---|
| `c2-byte-parity-final-s24.txt` (**current**) | 7,551 B | 148 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | 07:52:13Z |
| `c2-byte-parity-s24.txt` (predecessor) | 4,249 B | 102 | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | 06:51:53Z |
| `c2-byte_parity-ubuntu.txt` (original) | 4,538 B | 92 | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` | 03:28:32Z |

Three-file total **16,338 B** (confirms the corrected figure; the 16,308 lineage is superseded). Current-file
markers re-grepped: `:60` `exit code: 0` (inside `RUN 1`, opened `:54`), `:142` `test result: ok. 72 passed;
0 failed`, `:147` `run 1: exit code 0; output_bytes=3010`, `:148` **`C2-VERDICT=PASS`**. **macOS side still
absent**: 0 files matching `macos|darwin` in `phase5-results/` — C2 is Ubuntu-local-only evidence, as the row says.

## 2. Latest C2-scoped review verdicts (first-marker rule)

17 `review-(p5|work-p5)-c2*` files: **6 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED. Tail (UTC): 16:26:14 AP
test-sha · 17:55:01 AP prefinal-shas · **18:16:36 CR parity-facts** · **18:16:37 AP evidence-size-check** ·
**18:22:34 CR `review-work-p5-c2-final-evidence-check-s26.md` (1,728 B) — newest strictly-C2 verdict**. Adjacent:
`review-work-p5-ev-c2-identity-s26.md` **APPROVED 18:30:19** (identity re-verification of the 7,551 B file).
Census 18:38:54→cutoff: no new C2 review (landings were ev-c10, ev-c8, c5 only).

Both newest CRs hit *citation anchors in reports*, not the evidence:
* final-evidence-check: the report's cited range for the 72 `test … ok` lines does not reproduce (count 72 and the
  "precedes :142" claim verified; the range itself mis-anchored). Its Verified block independently re-confirms the
  full file identity, `L14 RESULT: PASS`, `L54–60` RUN block, and uniqueness of the final file in the worktree.
* parity-facts (18:16:36): review-file cites off by lines (`rev :7` → `:9` for the rerun/exit/72-0 summary;
  `rev :7–9` → `:10` for the `--list` 72; `rev :13` → `:14`), and — the sharpest one — the report cited
  `fin :142` as the **exit-code record** where `:142` is the test summary; correct anchors are `fin :60` or
  `:147`. `:142` stays right for the 72/0 summary.

## 3. Documentary residue

* `INDEX.md:12` row 2 names `c2-byte_parity-{ubuntu,macos}.txt (2) + ci/<run-id>/…log` and says **PRESENT
  (ubuntu) / macOS PENDING** — internally honest, but it lists **neither** s24 artifact (the 4,249 B nor the
  current 7,551 B file): the 5th stale-INDEX symptom after `:11`, `:22`, `:25`, `:26`-vs-`:50`.
* Grep caveat measured live: `7,521|16,308` still matches 6 s26 docs — but mostly as *flagged* stale quotes inside
  correction reports (incl. my own). The assertive, uncorrected instance remains the one in
  `work-p5-c2-evidence-command-y-s26.md` identified at 15:1xZ.

## 4. Verdict

**At 18:41:52Z C2's Ubuntu evidence is byte-frozen and seventh-time-identical (`b3edf050…`, `C2-VERDICT=PASS`,
exit 0 at `:60`/`:147`, 72/0 at `:142`); the newest strictly-C2 verdict is CHANGES_REQUESTED at 18:22:34 over a
mis-anchored line range in a report, with the adjacent identity review APPROVED 18:30:19 — tally 6 AP / 11 CR.**
Nothing this pass touched the evidence itself. Open items are all external to the artifact: fix the two cited
ranges, refresh `INDEX:12` to name the s24 files, and — the criterion's actual gap — the macOS run and CI logs
that no amount of re-measuring can conjure (0 macOS files on disk).
