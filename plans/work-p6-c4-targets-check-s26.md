# P6-C4-TARGETS-CHECK-S26 — marker and whole-file banner claims verified live

**Task:** verify, live and read-only, the marker and whole-file banner claims made in
`plans/work-p6-c4-addendum-targets-fix2-s26.md`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index or evidence file was
edited; no Git-mutating command; no benchmark and no test run. Checks used `grep`, `sed`, `wc`, `stat`,
`sha256sum`, `find`, `git ls-files`/`log`/`status`, and pure shell/Python arithmetic. No scratch files
were created (the worktree-Markdown count was piped to `wc -l`, not redirected to a file).
**Capture:** 2026-12-17 (UTC, session 26; well after the 13:51:31Z source capture) · root
`/home/node/work/memdio` · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

**Verdict: the load-bearing claims are correct live.** The exact marker `D5 supersession` is **absent**
from `plans/phase-plan.md` (no output, exit 1; and the target contains no `supersession` substring in any
case), the target's **whole-file `SUPERSEDED` banner is line 1 and points to `plans/phase-plan-r5.md`**,
the four whole-word `D5` lines are exactly **55, 63, 75, 86** (`grep -ow D5 | wc -l` = 4) with **64 and
87 containing `D5` only inside `MD5`**, and both target files are byte-identical to their s24 snapshot
copies. The time-scoped counts reproduce **exactly** after accounting for the two files written after the
source capture: 88 → **95** lines and 37 → **39** files under `plans/`, 90 → **97** case-insensitive
lines, 114 → **121** worktree-Markdown lines. One non-load-bearing defect: the report's "**66** lines …
containing both 'supersed…' and the whole word `D5`" figure is **not reproducible** as a line count (or
as the nearest token count) from the description, and no command is given for it.

---

## 1. Claims under test

| Source line | Claim |
|---|---|
| `work-p6-c4-addendum-targets-fix2-s26.md:5` | Target files unchanged since s24: `plans/phase-plan.md` SHA-256 `6249014830…ebee8b`, **185 lines / 13,200 B**; `plans/phase6-ops-docs.md` SHA-256 `21a122e4…4630` |
| `:9` | `plans/phase-plan.md` lines **55, 63, 75, 86** are the four whole-word `D5` lines (`grep -ow D5 \| wc -l` = **4**); lines **64** and **87** contain `D5` only inside `MD5`; **line 1** is the `SUPERSEDED (frozen history, R1)` banner pointing to `plans/phase-plan-r5.md` |
| `:10` | `plans/phase6-ops-docs.md` L101 = "Historical docs are never rewritten" rule; L126 = "Phase-plan Phase 0 table superseded" finding |
| `:14` | `grep -n 'D5 supersession' plans/phase-plan.md` → no output, **exit 1**, case-sensitive literal |
| `:16–17` | Case-insensitive same string under `plans/`: **90** lines; lines in `plans/*.md` with both "supersed…" and whole-word `D5`: **66** |
| `:37–45` | Fail-closed counts at 13:51:31Z: **88** lines / **37** files under `plans/`; **114** lines for worktree Markdown |
| `:50` | Earlier figures: 52 (first s26 report), 56 (fix report); stable qualitative fact: **0 in the target file, non-zero elsewhere under `plans/`** |
| `:54` | Verdict: corrections applied; no authorization concluded; C4 remains gated |

## 2. Target identity — "unchanged since s24" verified

| Property | `plans/phase-plan.md` | `plans/phase6-ops-docs.md` |
|---|---|---|
| Lines / bytes | **185 / 13,200** | 252 / 32,963 |
| SHA-256 | **`6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b`** | **`21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630`** |
| Mode / mtime | 644 / 2026-12-16 12:27:45Z | 644 / 2026-12-16 12:27:45Z |
| Tracked / clean | yes / yes (`git status` empty) | yes / yes |
| Last commit | `753805d` 2026-12-12T14:12:10+05:30 | `ad91c42` 2026-12-12T18:13:27+05:30 |

Both hashes and sizes **match the fix2 report exactly**. "Unchanged since s24" is confirmed by snapshot
copies: all four copies of each file outside `.git` (live, `source-snapshot-s24/tree/plans/`,
`source-snapshot-final-s24/tree/plans/`, and the nested
`…/final-s24/tree/phase5-results/source-snapshot-s24/tree/plans/`) are **byte-identical** — 185 lines /
13,200 B / `6249014830…` and 252 lines / 32,963 B / `21a122e4…` respectively. Both files' last commits
predate the s24 capture.

## 3. Marker claim (a) — verified, and stronger than stated

| Check | Command | Result |
|---|---|---|
| Exact marker in target | `grep -n 'D5 supersession' plans/phase-plan.md` | **no output, exit 1** — as claimed |
| Case-insensitive `supersession` in target | `grep -in 'supersession' plans/phase-plan.md` | **no match, exit 1** |
| `SUPERSEDED` in target | `grep -n 'SUPERSEDED' plans/phase-plan.md` | **one** hit, line 1 only |
| Whole-word `D5` in target | `grep -ow D5 plans/phase-plan.md \| wc -l` | **4** |
| `D5`-bearing lines in target | `grep -n 'D5' plans/phase-plan.md` | 6 lines: **55, 63, 75, 86** (whole word) + **64, 87** (`MD5` only) |

So the narrow claim is correct, and for this target it can be stated more strongly: `plans/phase-plan.md`
contains **no** `supersession` substring at all (any case), not merely no exact `D5 supersession` string.
The fix2 report's caveat that marker absence cannot establish absence of a *differently worded* addendum
remains sound — the target's marker vocabulary is `SUPERSEDED` only.

## 4. Whole-file banner claim — verified verbatim

`plans/phase-plan.md:1`, read live:

```
> **SUPERSEDED (frozen history, R1).** Current revision: `plans/phase-plan-r5.md`
```

That is the whole-file banner described at `:9` — `SUPERSEDED (frozen history, R1)`, pointing to
`plans/phase-plan-r5.md`, on line 1, with no competing banner elsewhere in the file (the only
`SUPERSEDED` occurrence is line 1). The banner and the four `D5` lines are **byte-identical** between the
live file and its s24 snapshot copy (`sed -n '55p;63p;75p;86p'` digest
`b810680483c30227b00ce39385c1b1e01f74f1c41ef25a8881e27a03edc2cf4a` in both).

`D5` line content (whole-word lines, abbreviated): line 55 the D5 duplicates row ("READY, NOT DELETED");
line 63 the deletion action row; line 75 the exit-condition "D5/D4/C resolved … **Not met today.**"; line
86 "D5 deletion (user-authorized) and D4 commit." Lines 64 and 87 are the `MD5` recapture rows — `D5`
appears there only inside `MD5`, exactly as claimed.

## 5. Policy lines (`plans/phase6-ops-docs.md`) — verified

| Line | Live text (abbreviated) |
|---|---|
| 101 | `2. **Historical docs are never rewritten.** Append dated addenda or supersession banners — …` |
| 126 | `6. **Phase-plan Phase 0 table superseded.** plans/phase-plan.md Phase 0 rows (D4 "uncommitted", D5 "READY, NOT DELETED", E5/E6 "NOT STARTED") contradict handoff §4 … The phase-plan needs a dated supersession addendum, not a rewrite …` |

Both lines are byte-identical to their s24 snapshot copy (line digests `1e5b3b81…` and `70a2eab5…`
respectively). The descriptions at `:10` are accurate.

## 6. Time-scoped counts — reproduced exactly from the capture values

Live re-run of the fix2 commands (all fail-closed, exit status checked; grep rc 0 = matches):

| Metric | Fix2 at 13:51:31Z | Live now | Files written after the capture | Live reconstruction |
|---|---:|---:|---|---:|
| (a) marker in target | 0 (rc 1) | **0** (rc 1) | — | 0 ✅ |
| (b) `grep -rn 'D5 supersession' plans/` lines | 88 | **95** | fix2 **5** (13:52:31Z) + `work-p6-c4-d5-hash-verify-s26.md` **2** (14:01:02Z) = **7** | 88 + 7 = **95** ✅ |
| (b) matching files under `plans/` | 37 | **39** | **2** files | 37 + 2 = **39** ✅ |
| case-insensitive same string, `plans/` lines | 90 | **97** | **7** | 90 + 7 = **97** ✅ |
| (c) worktree Markdown lines (pruned) | 114 | **121** | **7** | 114 + 7 = **121** ✅ |

Every live value equals the recorded value plus exactly the contributions of the only two files written
after the capture (verified by `stat` mtimes and per-file `grep -c`: fix2 = 5 occurrences, d5-hash-verify
= 2; the review file `review-work-p6-c4-addendum-targets-fix-s26.md` is dated 13:47:11Z, i.e. **before**
the capture, and contributes 1). This is strong corroboration of both the commands and the capture values.
The fix2 report's own caveat is also verified: it contains the marker **5** times, so its inclusion makes
the counts self-inflating by construction, exactly as `:25` warns.

Stable qualitative fact re-verified: `0` in `plans/phase-plan.md`, non-zero elsewhere under `plans/`. The
earlier 52 → 56 → 88 progression is consistent with monotonically growing concurrent plan writing
(`work-p6-c4-addendum-targets-fix-s26.md` records 56 lines / 27 files at 13:05Z).

For completeness, measured again immediately after this report was written: the same commands return
**101** lines / **40** files under `plans/`, **103** case-insensitive and **127** worktree-Markdown — this
report adds **6** marker-bearing lines, so the same +6 relation holds, as expected for a time-scoped
tally.

## 7. Defect: the "66" figure is not reproducible as described

The fix2 report states "lines in `plans/*.md` containing both 'supersed…' and the whole word `D5`: 66"
(`:17`) but supplies **no command** for it. Measured live under the natural readings:

| Reading | Live value (this capture) | Value implied at 13:51:31Z |
|---|---:|---:|
| Line-level intersection, `plans/*.md` (`grep -i supersed plans/*.md \| grep -w D5`) | **50** | ≈ 47 (fix2 contributes 3) |
| Line-level intersection, recursive `plans/` | **51** | ≈ 48 |
| Same, `D5` as substring (includes `MD5`) | **53** | ≈ 50 |
| `D5` **token** count on lines containing "supersed", `plans/*.md` | **68** | ≈ 62 (fix2 contributes 6) |
| Line-level intersection, whole worktree Markdown (pruned) | 102 | ≈ 99 |

No reading yields 66 at either time; the figure sits between the line count (~47) and the token count
(~62) without matching either. It is therefore **unreproducible from the report as written** and should
carry an explicit command if kept. Severity **low**: the report itself labels these tallies "heuristic …
not a parse of the target file" (`:19`) and they are not load-bearing — the criterion-relevant facts
(marker absent from the target, banner present, 0 in target / non-zero elsewhere) are all verified above.

## 8. Verdict summary

| Claim | Status |
|---|---|
| Target identities (hashes, 185 lines / 13,200 B; ops-docs hash) | ✅ exact; 4 byte-identical copies each; clean |
| Marker `D5 supersession` absent from target (exit 1) | ✅ verified, and no `supersession` substring at all |
| Whole-file `SUPERSEDED (frozen history, R1)` banner at line 1 → `plans/phase-plan-r5.md` | ✅ verbatim |
| Four whole-word `D5` lines 55/63/75/86; `D5` only in `MD5` on 64/87 | ✅ exact |
| `phase6-ops-docs.md` L101 rule and L126 finding | ✅ verbatim, snapshot-identical |
| Fail-closed counts 88 / 37 files / 90 / 114 | ✅ reproduce exactly as +7 lines / +2 files from the two post-capture files |
| Earlier 52 → 56 progression | ✅ consistent (monotone growth; 56 @13:05Z recorded in the fix report) |
| "66 lines containing both supersed and D5" | ❌ not reproducible as described; ~47 line count / ~62 token count at capture; no command given (low severity) |
| Verdict "no authorization, C4 remains gated" | ✅ consistent with the evidence; nothing verified here authorizes execution |

Read-only respected: only this report was written; no file edited, no scratch file created, no Git
mutation, no test or benchmark run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree; marker
counts are time-scoped and this report itself contains the marker string.*