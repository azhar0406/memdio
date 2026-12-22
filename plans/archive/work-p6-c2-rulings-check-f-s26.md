# P6 C2 rulings brief — claim verification F (s26)

**Task:** verify the claims in `plans/phase6-c2-rulings-brief.md` against live files.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision, fixture or review file was edited, created, moved or deleted; no Git mutation; no build,
test or benchmark; no network. All commands were reads (`stat`, `wc`, `sha256sum`, `git log`,
`git show`, `git rev-parse`, `git hash-object`, `git grep`, `git ls-files`, `git status`, `ls`,
`find`, `grep`, `sed`, `nl`, `date -u`).
**Capture:** 2026-12-17T15:13–15:22Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; tracked tree differs from HEAD only by ` M status.md`
(shared worktree, status.md grows continuously).

**Citations.** `brief :N` = `plans/phase6-c2-rulings-brief.md`; `exec :N` =
`plans/phase6-execution-plan.md`; `cons :N` = `plans/phase6-docs-consolidation-plan.md`;
`mm :N` = `plans/phase6-docs-merge-map.md`; `pre :N` = `plans/phase6-chunk-precheck.md`;
`dec :N` = `decisions.md`.

Because the brief is dated 2026-12-16 18:25Z and `exec` and `mm` were edited afterwards (their
mtimes are now 2026-12-17 03:42Z and 03:31Z), line references are checked against the capture
baseline `64fae9b` as well as the live files; `64fae9b` is the commit that was HEAD when the brief
was written, and `cons`/`dec` early lines are unchanged.

---

## 0. Bottom line

**The brief's rulings work is sound.** Every question, option pair, recommendation, evidence item and
scope rule it presents is sourced correctly; the live-fact table matches the tree; and its own
"planning-input drift" warning is right. Of 30 checkable claims, **26 verify and 4 are partial**; no
claim is wrong outright and none is unverifiable. The four partials are count/label issues that do
not change any option: the brief carries the plan's "16 refs" / "8 refs" forward as if they were the
live corpus, it labels a docs move "D-007-safe" where D-007 is the E6 gate contract, and it quotes
the success criterion without its "OR two" branch.

| Claim | Verdict | Live fact |
|---|---|---|
| K1 Identity: 11,316 B, 170 L, sha256 `43bbb12e…`, tracked, committed | **VERIFIED** | 11,316 B, 170 L, sha256 `43bbb12ec15c…ec0273406`, blob `6edc1dea…` equals the worktree blob; commit `dfdef82` 2026-12-17 08:28:07Z; mtime 2026-12-16 18:25:38Z |
| K2 Chunk C2 "Root-docs maintainer" (Dev B) in `exec` §4 L155-158 (`brief :4`) | **VERIFIED** | `exec :155` "**Chunk C2 — Root-docs maintainer**", owner role Dev B; block spans 155–159 |
| K3 Owned file set and verification command (`brief :5–8`) | **VERIFIED** | `exec :157` names exactly `GEMINI.md` (edit/delete/banner), `memdio-issues.md` (edit/move), `README.md` (perf table, L18–26 only); `exec :158` names the link check with `missing=0`, `uv pip install -e . --dry-run` exit 0, and the `git grep` check |
| K4 Sources read and their line refs (`brief :10–14`) | **VERIFIED** | `exec :50–51,:85–87,:155–158,:197–201`; `cons :29,:31,:36,:101,:121–125,:149–151,:245–250,:336,:381,:407–409,:420,:444`; `mm` at `64fae9b` `:45–46,:52–56,:198–199,:209` (now +2 lines); `dec :44,:50–60,:64,:87` |
| K5 `GEMINI.md` absent, untracked, gitignored at `.gitignore:200` (`brief :22–23`) | **VERIFIED** | Absent; `git log --all` 0 commits; `.gitignore:199–200` lists `AGENTS.md`/`GEMINI.md` |
| K6 `AGENTS.md` absent at repo root (`brief :24`) | **VERIFIED** | Absent; 0 commits; also gitignored |
| K7 Root `.md` list of 8 (`brief :25`) | **VERIFIED** | `PARITY.md`, `README.md`, `backlog.md`, `decisions.md`, `memdio-issues.md`, `phase5-report.md`, `rust-ai-tooling.md`, `status.md` |
| K8 `memdio-issues.md` present, 376 B, tracked, dated log (`brief :26`) | **VERIFIED** | 376 B; tracked (`git ls-files`); content is `# memdio issues log` / `## 2026-12-11 (session 4)` with the worker `8de604c6` CRC-mismatch report and "Not a blocker; flagged for a future store-integrity check." |
| K9 README perf table L18-26, 5 rows, values, footnote L28 (`brief :27`) | **VERIFIED** | Heading L18, header L20–21, rows L22–26 (67ms, 15ms, <1ms, 150ms, 127ms), footnote L28 |
| K10 Phase 4 dirs `mac2/results/`, `mac/results/`, `composed2/results` exist (`brief :28`) | **VERIFIED** | All three are directories |
| K11 Plans' "Root `.md` (8)" snapshot cites `GEMINI.md` and `AGENTS.md` (`brief :31`) | **VERIFIED at capture** | `64fae9b:plans/phase6-execution-plan.md:25` reads "Root `.md` (8): `AGENTS.md`, … `GEMINI.md`, …"; the live line now reads "(6)" after the 2026-12-17 edit (drift, not error) |
| K12 "16 GEMINI refs" / "8 memdio-issues refs" are now mostly refs inside `plans/` records (`brief :34–35`) | **PARTIAL** | The 16 and 8 are the counts **inside the consolidation plan** (`exec :50–51`, `:85–86`); at capture the corpus held about 67 `GEMINI` occurrences in 15 files (13 under `plans/`) and `exec :72` records 158 `GEMINI` / 75 `memdio-issues` across all files; see D1 |
| K13 Q1 question cites `exec` §5 item 1 L197, `cons` §7 Q1 L407, `mm` L198 (`brief :41`) | **VERIFIED** | All three lines carry the GEMINI keep-or-move question; `mm:198` at `64fae9b` is the GEMINI 2c row |
| K14 Q1 Options A/B cite `cons` L121/L123 and `mm` L45 (`brief :44–50`) | **VERIFIED** | `cons:121` Option A (strict), `:123` Option B (lenient); `mm` `64fae9b:45` has `git rm GEMINI.md` plus the 16-ref edit list and the "(B) prepend > **NOTE — legacy pointer…" text |
| K15 Q1 recommendation: `cons` L125 Option A, byte-identical redundancy (`brief :52–54`) | **VERIFIED** | `cons:125` "**Recommendation:** Option A — strict single pointer convention. The `GEMINI.md` file is byte-identical redundant content per `HANDOFF-…` observations." |
| K16 Q1 live hits: `status.md` L284, `.gitignore` L200, 13 files under `plans/` (`brief :57–58`) | **VERIFIED** | `status.md:284` still lists `GEMINI.md` in the kept-root set; `.gitignore:200`; exactly 13 tracked `plans/` files mention `GEMINI` at `64fae9b` (now 122 — drift) |
| K17 Q1 `git rm` would fail today; success criterion `cons` L420 (`brief :59–64`) | **PARTIAL** | The `git rm` failure follows from 0 commits/absent file; `cons:420` actually reads "exactly one agent pointer (`AGENTS.md`) OR two (`AGENTS.md` + bannered `GEMINI.md` per operator decision)", so the one-pointer quote omits the branch the brief itself uses for B; see D3 |
| K18 Q2 question cites `exec` §5 item 2 L198, `cons` §7 Q3 L409, `mm` L199 (`brief :86`) | **VERIFIED** | All three carry the memdio-issues disposition question |
| K19 Q2 Options A/B and the 8-ref list (`brief :90–92`) | **PARTIAL** | `mm` `64fae9b:46`, `cons :151,:250`, and the ref locations `cons :36,:151,:250,:409` are right; the extra `exec :72` citation points at the across-all-files count (75), not the 8; see D1 |
| K20 Q2 evidence: dated log and `cons` L444 "did not read" (`brief :94–98`) | **VERIFIED** | File content as quoted; `cons:444` "Did not read `memdio-issues.md` to determine if it's static archival or live tracking — deferred to operator decision C1.6" |
| K21 Q2 "some lines describe it as untracked, now stale" (`brief :102`) | **VERIFIED** | `plans/phase-plan-r5.md:254` "(memdio-issues.md was added since; untracked)" and the r3-r4 siblings; it is tracked in `git ls-files` |
| K22 Q2 live refs list (`brief :113–115`) | **VERIFIED** | `phase-plan-r3:231,:339`, `phase-plan-r4:247`, `phase-plan-r5:254`, `review-phase-plan-r4-staleness-20261212:17,:75`, `review-r11-phase-plan-r3:25`, `review-r12-phase-plan-r4:65` all mention `memdio-issues` |
| K23 Q2 "`docs/history/` is not frozen … so D-007-safe" (`brief :105`) | **PARTIAL** | It is true that only `docs/releases/phase0/*` and the HANDOFF/archive records are frozen; but D-007 is the E6 gate contract, and "D-007-safe" occurs nowhere else in the repo; the freeze basis is D-006/D-011 plus `mm`'s freeze tables (`mm:66,:167–186`); see D2 |
| K24 Q5 question cites `exec` §5 item 5 L201, `cons` §7 Q2 L408, `mm` L56 (`brief :121`) | **VERIFIED** | All three carry the perf-table sourcing question; `mm` L56 at `64fae9b` is the README row (now L58) |
| K25 Q5 table text (L18 heading, L20-21 header, 5 rows, L28 footnote) (`brief :125–130`) | **VERIFIED** | Rows and values as stated; footnote L28 quoted with "…" for the composition clause |
| K26 Q5 Option A/B quotes (`brief :133–137`) | **VERIFIED** | `cons:246–247` C1.2/C1.3; `mm` `64fae9b:56` "replace each number with the median+IQR figure from a ≥5-repeat benchmark report" and the `> **UNVERIFIED** — needs Phase 4 benchmark data confirmed.` banner |
| K27 Q5 D-007: no 1.3x claim may be re-introduced (`brief :144`) | **VERIFIED** | `dec :50–52` and `:60`: the `semantic speedup >= 1.3x` check stays deferred out of Phase 0 under the ratified E3=B contract |
| K28 Q5 scope: C2 may edit L18-26 only; L28 is outside (`brief :152–154`) | **VERIFIED** | `exec :157` "perf-table edit at **L18–26 only** — the single `README…" |
| K29 `plans/readme-link-check-20261212.md`: no broken relative links in README (`brief :159`) | **VERIFIED** | File exists; `:7` "No broken or renamed repository references were found." |
| K30 Cross-ruling: only C2 is gated, C1 and C3 run in parallel (`brief :166`) | **VERIFIED** | `pre :30` "C2 is gated behind 3 user rulings (Q1 GEMINI, Q2 memdio-issues, Q5 perf-table). C1 and C3 can start immediately without waiting."; `pre :12` C2 row; "flag 1" is the first item of `pre` "Flagged issues" |

**Defect count:** 0 major, 3 minor (D1–D3), 0 notes that affect use.

## 1. The document under test

| Property | Value |
|---|---|
| Path | `plans/phase6-c2-rulings-brief.md` |
| Size / lines | 11,316 B / 170 lines |
| SHA-256 | `43bbb12ec15cc83b3402514fb093270dfe3d947ba5892c1c6eb8529ec0273406` |
| Git | tracked, clean; blob `6edc1deaaec3f2297e8108846fe58ea32a23ac53` at HEAD and in the worktree, committed `dfdef82` (2026-12-17 08:28:07Z) |
| mtime | 2026-12-16 18:25:38Z (matches its "Date: 2026-12-16") |
| Reviews | none — four reviews cite it only as a source: `review-phase6-c3-prep-fix-s24.md:15` lists it among read sources; `review-p6-c3-recount-fix-s24.md`, `review-phase6-c3-prep-s23.md` and `review-work-p6-c3-control-files-s25.md` reference it in passing |
| Stated mode | "ANALYSIS-ONLY (no edits, no choice)" (`brief :3`) |

## 2. Defects

| # | Severity | Defect | Evidence |
|---|---|---|---|
| D1 | **Minor** | The brief re-uses the plan's "16 GEMINI refs" and "8 memdio-issues refs" as if they described the live corpus, and cites `exec` L72 for them. Those numbers are the consolidation-plan edit lists (`exec :50–51`, `:85–86`); L72 records the across-all-files counts (158 `GEMINI`, 75 `memdio-issues`). At capture the tree held about 67 `GEMINI` occurrences in 15 files (13 under `plans/`), so "16 across files" understates the surface. The option lists themselves stay correctly scoped to `plans/phase6-docs-consolidation-plan.md` | `brief :34–35,:57–58,:70–72,:91–92`; `exec :50–51,:72,:85–86`; `git grep -o GEMINI 64fae9b` = 67 in 15 files |
| D2 | **Minor** | "the move target `docs/history/` is not frozen (only `docs/releases/phase0/*` is), so D-007-safe" mislabels the freeze basis: D-007 is the E6 gate contract (E3=B, `dec :50–52,:60`); the freeze/archive rule comes from D-006/D-011 and the merge-map freeze tables (`mm :66,:167–186`); "D-007-safe" appears nowhere else in the repo | `brief :105`; `dec :44–48,:50–52,:87–91`; `mm :66,:167–186` |
| D3 | **Minor** | The success criterion is quoted as "Root contains exactly one agent pointer (`AGENTS.md`)" and the line is used as the target for Option A. The actual `cons:420` line continues "OR two (`AGENTS.md` + bannered `GEMINI.md` per operator decision)", which is exactly the Option B state the brief describes later; the quote should carry both branches | `brief :63,:71`; `cons :420` |

No defect changes a question, an option, a recommendation or the gate: the brief keeps every user
decision open and correctly warns that the counts are inherited from the plans' earlier tree.

## 3. Detail on the load-bearing claims

### 3.1 Live-fact table

`GEMINI.md` and `AGENTS.md` are both absent and both have zero commits on any ref; `.gitignore:199–200`
carries the "per-tool agent instruction stubs" pair. The root holds the exact eight `.md` files listed.
`memdio-issues.md` is 376 B, tracked, and contains the single session-4 entry the brief describes,
including the CRC-mismatch note and the "Not a blocker" line. The README table and footnote match
line for line (heading L18, header L20–21, five rows L22–26, footnote L28), and all three Phase 4
directories exist.

### 3.2 Citation accuracy and version drift

The brief was written at 18:25Z on 2026-12-16. `exec` and `mm` were both edited later
(`exec` mtime 2026-12-17 03:42Z, `mm` 03:31Z), so live line numbers differ by up to two lines in
`mm` and by the `exec:25` rewrite (the "Root `.md` (8)" line is now "(6)" with `GEMINI.md` annotated
"absent/banner"). Against `64fae9b` — the HEAD the brief worked from — every citation in `brief :75`,
`:77–79`, `:113–115`, `:155–157` lands exactly: `mm :45–46`, `:52–56`, `:198–199`, `:209`;
`exec :50–51`, `:85–87`, `:155–158`, `:197–201`. The `cons` and early `dec` lines are unchanged and
match today. The only citation that does not resolve in either version is the `exec` L72 use noted
in D1 (in both versions L72 is the across-all-files count line).

### 3.3 The rulings themselves

- Q1: the question, both options and the "Option A recommended, not ruled" status are quoted
  accurately from `cons :121`, `:123`, `:125`, `mm` `:45` and `exec :197`. The live-hit list is
  exact (status L284, `.gitignore` L200, 13 `plans/` files at capture), and the `git rm` failure is
  the correct consequence of an untracked, absent file.
- Q2: `cons :36,:151,:250,:409`, `mm` `:46` and `exec :198` are cited correctly; the file's content
  supports either reading, and `cons :444` genuinely defers the static-vs-live call to the operator.
  The "untracked" staleness is real (`phase-plan-r5:254`).
- Q5: `exec :201`, `cons :408`, `mm` `:56`, `cons :246–247` and the banner text are exact; the
  L18–26-only scope is the plan's own rule (`exec :157`), so the brief's warning that L28 sits
  outside the C2 window is correct and useful. The D-007/E3=B no-1.3x constraint is stated fairly.

### 3.4 Gate coverage

`pre :30` confirms only C2 waits on the three rulings, with C1 and C3 free to start; `pre :12` is the
C2 row and the first item under "Flagged issues" is the C2 gate, which is the "flag 1" the brief
cites. No ruling in the brief touches `docs/releases/phase0/*`, and none re-introduces the 1.3x
speedup claim.

## 4. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git hash-object`, `git rev-parse`,
`git cat-file`, `git log`, `git show`, `git grep`, `git ls-files`, `git status`, `ls`, `find`,
`grep`, `sed`, `nl` and `date -u`. Caveats: (a) the worktree is shared and `status.md` (the only
tracked modification) keeps growing, so its line 284 citation was re-checked and still matches;
(b) `exec` and `mm` were edited after the brief, so their live line numbers drift while the
`64fae9b` baseline matches the brief; (c) three counts in D1 are approximate live figures at the
capture time, not authoritative replacements for the plans' own numbers.
