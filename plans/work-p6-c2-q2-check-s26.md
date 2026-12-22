# P6-C2-Q2-CHECK-S26 — Q2 path counts and absent entries, verified live

**Task:** verify, live and read-only, the Q2 path counts (24 named paths / 22 present / 2 absent) and
both absent entries asserted by the latest P6-C2 Q2 reports.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, INDEX, evidence or
review file was edited; no Git-mutating command; no benchmark, test or network access. Checks used
`ls`, `find`, `grep`, `wc`, `stat`, `sha256sum`, `git ls-files`/`log`/`rev-list`/`check-ignore`/
`status`, and stdlib-Python `os.path`.
**Capture:** 2026-12-17 (UTC, session 26; checks ran ~14:16–14:18Z) · root `/home/node/work/memdio` ·
branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: the counts reproduce and both absent entries are genuinely absent.** The Q2 execution plan
names **24 filesystem paths**: **22 exist** (21 match the recorded byte sizes exactly; only the
append-only `status.md` ledger has grown since) and **2 are absent** —
`docs/history/memdio-issues.md` and `GEMINI.md`. The plan **marks only the first as absent**
(`:89`, `:171`); `GEMINI.md` is named only as an edit target/gate (`:39`, `:151`) with no absence
annotation, exactly as `work-p6-c2-q2-files-fix-s26.md` §4 and
`work-p6-c2-q2-path-count-s26.md` §2/§5 say. The fix report's own **§6 count table contradicts that**
(claims both are "correctly marked absent" and "0 … not marked absent (fixed in this revision)") — live
facts, and the same report's §4, say the unmarked count is **1**, and no plan edit exists after
11:49:29Z. That self-contradiction plus one wrong `docs/history/` file count are the defects found.

---

## 1. What is being counted

| Input | Identity (live) |
|---|---|
| Plan `plans/phase6-c2-q2-execution-plan-draft-fix-s24.md` | **24,927 B / 210 lines**, sha256 `b768368c2ae00e91f815fcf3b27e348265eecce46eb0ddb394257b89353e5ed9`, mode 644, mtime **2026-12-17 11:49:29Z**, **untracked** (`??`) |
| `plans/work-p6-c2-q2-files-fix-s26.md` (13:30Z) | its §1 table lists 22 present paths; §2 lists 1 absent; §4 adds `GEMINI.md` as a second absent; §6 gives the count table |
| `plans/work-p6-c2-q2-path-count-s26.md` (13:51Z) | states 24 named = 22 expected-present + 2 absent (`:12–14`); §2/§5 correctly say GEMINI is **not** marked absent |
| `plans/work-p6-c2-q2-facts-s26.md` (13:56Z) | checks 12 paths + 1 absence and calls the result "complete and successful" (`:40`) |

Count definition used here and by the reports: distinct filesystem path tokens in the plan, after
resolving bare `plans/`-namespace names (`phase6-ops-docs.md` → `plans/phase6-ops-docs.md`), excluding
2 execution-time templates and 1 root-relative URL example. Verified by searching the plan for every
one of the 24 strings: 23 appear verbatim as full paths, and `phase6-ops-docs.md` appears once as a
bare name that resolves to the existing `plans/phase6-ops-docs.md` (32,963 B). No 25th filesystem path
is named (`plans/disposition` is prose; `.git` is named only as an exclusion; `.gitignore` is not named
in this plan).

## 2. The 22 expected-present paths — all exist (21/22 size-exact)

| # | Path | Live | Recorded (fix report) |
|---|---|---|---|
| 1 | `plans/phase6-c2-q2-execution-plan-draft-s24.md` | 3,875 B / 63 lines | 3,875 ✓ |
| 2 | `plans/review-phase6-c2-q2-execution-plan-draft-s24.md` | 3,631 B / 20 lines (untracked) | 3,631 ✓ |
| 3 | `plans/phase6-c2-disposition-analysis-fix3-s24.md` | 32,593 B / 582 lines | 32,593 ✓ |
| 4 | `plans/review-phase6-c2-disposition-analysis-fix3-s24.md` | 2,599 B / 12 lines | 2,599 ✓ |
| 5 | `plans/phase6-execution-plan.md` | 22,875 B / 276 lines | 22,875 ✓ |
| 6 | `plans/phase6-docs-consolidation-plan.md` | 22,873 B / 452 lines | 22,873 ✓ |
| 7 | `plans/phase6-consolidation-dryrun.md` | 6,627 B / 88 lines | 6,627 ✓ |
| 8 | `plans/phase6-chunk-precheck.md` | 8,081 B / 49 lines | 8,081 ✓ |
| 9 | `plans/phase6-docs-merge-map.md` | 16,853 B / 303 lines | 16,853 ✓ |
| 10 | `plans/phase6-ops-docs.md` | 32,963 B / 252 lines | 32,963 ✓ |
| 11 | `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` | 20,988 B / 350 lines | 20,988 ✓ |
| 12 | `plans/review-work-p6-c2-q2-fix3-prep-s24.md` | 1,780 B / 12 lines | 1,780 ✓ |
| 13 | `plans/work-p6-c2-q2-fix3-prep-fix-s24.md` | 9,299 B / 129 lines | 9,299 ✓ |
| 14 | `memdio-issues.md` | 376 B / 4 lines, sha256 `dacc93c8…e6b0f`, tracked, clean | 376 ✓ |
| 15 | `docs/history/` | directory, **4 files** | exists ✓ |
| 16 | `status.md` | **334,050 B / 1,432 lines** at 14:17Z (335,423 B / 1,436 at 14:18Z) | 301,633 / 1,341 — **drifted** |
| 17 | `decisions.md` | 30,585 B / 206 lines; `grep -c -E 'Q1\|Q2\|Q5'` = **0** | 30,585 ✓ |
| 18 | `README.md` | 13,663 B / 353 lines | 13,663 ✓ |
| 19 | `scripts/check_relative_links.py` | 9,593 B / 280 lines | 9,593 ✓ |
| 20 | `.venv/bin/python` | 6,809,944 B (untracked) | 6,809,944 ✓ |
| 21 | `/home/node/work/memdio` | directory (declared root) | exists ✓ |
| 22 | `/tmp/opencode/c2q2_linkcheck.out` | **106,238 B / 362 lines** (matches plan `:58`) | 106,238 ✓ |

**Only variance: `status.md`.** It is the append-only supervisor ledger and is drifting between every
capture: 301,633 B / 1,341 lines (fix report, 13:30Z) → 318,083 B / 1,387 lines (path-count report,
13:50Z) → 334,050 B / 1,432 lines (14:17Z) → 335,423 B / 1,436 lines (14:18Z). Its role is unaffected;
no other present path differs from its recorded size.

Tracked state (for completeness): the governance files, `memdio-issues.md`, `status.md`,
`decisions.md`, `README.md` and `scripts/check_relative_links.py` are tracked, with one exception —
`plans/review-phase6-c2-q2-execution-plan-draft-s24.md` is untracked; `.venv/`, the repo root and the
`/tmp` capture are outside Git (as expected).

## 3. The 2 absent entries — both genuinely absent

| Path | Plan's treatment | Live evidence | Counted as |
|---|---|---|---|
| `docs/history/memdio-issues.md` | **Marked absent twice**: `:89` ("`docs/history/memdio-issues.md` absent") and `:171` ("**No move**: `docs/history/memdio-issues.md` must remain absent (verified absent at capture)") | `test -e` fails; case-insensitive `find -ipath '*docs/history/memdio-issues.md'` over the whole worktree (including snapshot trees, excluding `.git`) → **no hit**. `docs/history/` holds only `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md` | ✅ marked + absent |
| `GEMINI.md` | **Not marked absent anywhere**: only `:39` (Q1 gate) and `:151` (C2 edit set, "`GEMINI.md` (edit/delete/banner)"); `grep -i 'absent'` over the plan returns **only** the two `docs/history` lines | No root file; no case variant; `git ls-files` has no `GEMINI.md`; `git log --all -- GEMINI.md AGENTS.md` → **0 commits**; `git rev-list --all --objects` → **0 objects**; `git check-ignore` → `.gitignore:200`; whole-worktree `find -iname '*gemini*'` returns only plan documents (including snapshot copies of those plan docs), no `GEMINI.md` | ⚠ absent but **unmarked** |

So "2 absent entries" is correct, but the marking split is **1 marked + 1 unmarked**, not 2 + 0.
The absence of `GEMINI.md` is recorded elsewhere, so nothing new is hidden: e.g.
`plans/phase6-c2-q1-gemini-options-fix-s24.md:14` ("both `GEMINI.md` and `AGENTS.md` were absent from
the filesystem, untracked, and ignored"), and the decision package's §1 rows. `AGENTS.md` is absent
too but is not one of the plan's 24 paths.

Other copies of the *root* tracker: `memdio-issues.md` exists at the root and, byte-identically, in
three snapshot trees (`source-snapshot-s24`, `source-snapshot-final-s24`, and the nested final tree) —
none under `docs/history/`, so the plan's absence claim holds. `memdio-issues.md` is 376 B, sha256
`dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f`, tracked and clean, exactly as
the plan's `:89` asserts.

## 4. Templates and URL example (outside the 24) — all correctly non-files

| Token | Live |
|---|---|
| `/tmp/opencode/p6-c2-q2-gate-$TS/full.log` (literal `$TS` form) | **absent**; no `p6-c2-q2-*` scratch dir exists |
| `/tmp/opencode/p6-c2-q2-status-<UTC>/status.before.md` | **absent** |
| `/memdio-issues.md` | root-relative **URL target example** in §3.3; not a filesystem path claim (`test -e` fails, as expected) |

## 5. Defects found

**D1 — the fix report's count table contradicts its own §4 and the live plan (medium).**
`work-p6-c2-q2-files-fix-s26.md:94–95` states "Absent and correctly marked absent | **2**
(`docs/history/memdio-issues.md`, `GEMINI.md`)" and "Absent but **not** marked absent | **0** (fixed in
this revision)". The same report's §4 (`:62–77`) says `GEMINI.md` "is absent … The Q2 plan never marks
it absent" and prescribes a one-parenthetical fix; the plan is untracked with mtime 11:49:29Z (older
than every s26 report), so no "fix in this revision" can have occurred. Live plan text confirms §4.
Correct split: **2 absent = 1 marked (`docs/history/memdio-issues.md`) + 1 unmarked (`GEMINI.md`)**.
This matters because it is the exact defect the report was written to disclose.

**D2 — wrong `docs/history/` file count (low).** `work-p6-c2-q2-path-count-s26.md:55` says
"`docs/history/` exists with **5** other archived plans". Live: **4** files. The s26 decision package
already has it right ("4 legacy plans", `work-p6-c2-decision-package-s26.md:55`).

**D3 — "complete and successful" overstates coverage (low).** `work-p6-c2-q2-facts-s26.md:40` says the
path verification is "complete and successful" but its §1 lists only 12 present paths and §2 only 1
absence — it omits `GEMINI.md` and 10 of the 22 present paths. Its individual rows are correct; the
completeness framing is not, and it does not reproduce the 24-path count at all.

**D4 — the path-count report cites the contradictory table (low).** `work-p6-c2-q2-path-count-s26.md:15`
says its interpretation "matches the count table in `work-p6-c2-q2-files-fix-s26.md:90–95`", but that
table (`:94–95`) states the 2-marked/0-unmarked split that the same path-count report's §2/§5 correctly
rejects. The citation should point at the fix report's §4, not §6.

No defect was found in the **counts themselves** (24 = 22 + 2), in any of the 22 presence checks, or in
either absence claim. `status.md` drift is expected for an append-only ledger, not an error.

## 6. Result

| Question | Live answer |
|---|---|
| Filesystem paths named by the Q2 plan | **24** (reproduces; 23 full strings + 1 bare `plans/`-namespace name) |
| Present | **22/22 exist**; 21/22 byte-exact to the recorded sizes; `status.md` has grown (append-only) |
| Absent | **2/2 absent** — `docs/history/memdio-issues.md`, `GEMINI.md` |
| Marked absent in the plan | **1 of 2** — only `docs/history/memdio-issues.md` (`:89`, `:171`) |
| `GEMINI.md` absence recorded elsewhere | yes — `phase6-c2-q1-gemini-options-fix-s24.md:14`, decision package; ignored by `.gitignore:200`; 0 commits/objects |
| Templates / URL outside the 24 | 2 templates + 1 URL example, all correctly non-files |
| Defects | D1 fix-report §6 self-contradiction (medium), D2 `docs/history` 5-vs-4 (low), D3 q2-facts completeness overstatement (low), D4 wrong citation (low) |

Read-only respected: only this report was written; no file edited, no Git mutation, no test or
benchmark run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree;
`status.md` is append-only and grows between captures.*