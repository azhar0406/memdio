# P6 C3 prep — claim verification F (s26)

**Task:** verify the claims in `plans/phase6-c3-prep-s23.md` against live files.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision, fixture or review file was edited, created, moved or deleted; no Git mutation; no build,
test or benchmark. The strict link checker was run on a read-only `git archive` export of `c1ec536`
under `/tmp`, and its JSON/report output and the derived move list were written under `/tmp/opencode`
and `/tmp/c1ec536` (outside the repo).
**Capture:** 2026-12-17T15:17–15:29Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; only ` M status.md` differs from HEAD.

**Citations.** `prep :N` = `plans/phase6-c3-prep-s23.md`; `exec :N` =
`plans/phase6-execution-plan.md`; `cons :N` = `plans/phase6-docs-consolidation-plan.md`;
`sum :N` = `plans/archive/CONSOLIDATION-SUMMARY.md`; `aud :N` = `plans/phase6-dryrun-path-audit.md`.

---

## 0. Bottom line

**Almost all of the prep's operational content reproduces**: the 203-row move snapshot is complete
(every named file exists, none of the 12 LIVE files is in it, the scope roll-up sums to 203), the
12-file LIVE set matches the `find` exclusions exactly, the link baselines reproduce, the three stale
markers are at the stated lines, and the one inbound link that a move would break is exactly the one
named. **One claim is wrong and one is overstated**: the prep says the 9-category archive tree "is
retired by Flag 4", but the governing execution plan still leaves the full 9-category layout as an
open user option (`exec :202`), and "Flag 4" is only the summary-path rename (`sum :27`). Of 29
checkable claims, **25 verify, 3 are partial and 1 is wrong**.

| Claim | Verdict | Live fact |
|---|---|---|
| K1 Identity: 22,601 B, 414 L, sha256 `a7dba379…`, tracked, committed | **VERIFIED** | 22,601 B, 414 L, sha256 `a7dba37963e0…5ab0300cb`, blob `e849b464…` equals the worktree blob; commit `dfdef82` 2026-12-17 08:28:07Z; mtime 2026-12-16 18:53:19Z |
| K2 Header: `phase5-parity` @ `64fae9b`, read-only prep (`prep :3–4`) | **VERIFIED** | `64fae9b` is the 2026-12-16 13:25:25Z commit on `phase5-parity`; no commit landed between it and `dfdef82`, so it was HEAD when the prep was written |
| K3 Snapshot "exact as of 2026-12-16", counts drifted 206 → 215 (`prep :13,:73`) | **PARTIAL** | 203 rows + 12 LIVE = 215 is internally consistent and corroborated (209 `plans/*.md` have mtime at or before 18:53Z; 6 files were modified later); but the s23 review measured 219 flat `.md` and found 4 current files absent from the table, so "exact" is a point-in-time label; see D2 |
| K4 The prep supersedes the stale 47-file inventory; dryrun audit flags 147 files (`prep :14`) | **VERIFIED** | `aud :58` records "194 files now vs 47 planned" (147 = 194 − 47), and `aud :92–94` says the manifest must be re-derived |
| K5 Leaf-move only into a flat `plans/archive/`, filenames preserved (`prep :22`) | **VERIFIED** | `sum :7` "Target archive: `plans/archive/` — leaf-move only; filenames preserved"; `exec :69` "preserving filenames" |
| K6 "The 9-category tree in `cons` §3.4 is retired by Flag 4" (`prep :22`) | **WRONG** | `exec :202` still offers "lean (index README + leaf-move archive) **or** the full `active/`+`archive/phase0/{9 categories}`"; `cons :411` keeps the 9-category structure as open question 5; "Flag 4" is the summary-path rename (`sum :27`) and does not retire the layout option; see D1 |
| K7 Move-not-delete, D-006 (`prep :23`) | **VERIFIED** | `decisions.md:44–48` records "9 superseded root artifacts **moved (not deleted)**" and the archive rule |
| K8 C3 owns `plans/README.md` + leaf moves; C5 owns the manifest and summary stub, already existing (`prep :24`) | **VERIFIED at capture** | `sum` existed (2,453 B, mtime 2026-12-16 18:21:25Z) and was untracked then; it is tracked now at `dfdef82` (drift note N1) |
| K9 Do-not-touch list (C1 legacy-plans, C2 root docs, C4 D5 row, C7 `docs/release/`) (`prep :25`) | **VERIFIED** | `exec :150–190` assigns exactly those file sets to C1/C2/C4/C7; `docs/release/` is absent and C7-owned |
| K10 `docs/releases/phase0/` frozen (`prep :26`) | **VERIFIED** | Nine files present; `mm :167–186` freeze tables and `exec :1d` keep the gate artifacts |
| K11 §2.1 regeneration command and its exclusion set (`prep :34–50`) | **VERIFIED** | The `find` command is executable as written; the exclusions are 9 names plus `stale-claims-*.md` and `readme-link-check-*.md` globs = the 12 LIVE files |
| K12 §2.2 LIVE set of 12 files (`prep :56–69`) | **VERIFIED** | The table has 12 rows; all 12 files exist; the exclusion set in §2.1 matches row for row |
| K13 Scope roll-up (1/3/18/9/3/38/106/8/12/5) (`prep :77–88`) | **VERIFIED** | Counted from the 203 rows: exactly those ten counts, total 203 |
| K14 §2.3 203 rows, every file exists, none is a LIVE file (`prep :90–296`) | **VERIFIED** | 203 rows; 203/203 exist under `plans/`; no LIVE name appears in the list |
| K15 "215 flat `plans/*.md` minus 12 live = 203" (`prep :73`) | **VERIFIED** | Arithmetically exact; reconstructing by mtime gives 209 at 18:53Z with 6 later-modified files, i.e. 215 at capture |
| K16 "47 approved core + ~156 new files" (`prep :298`) | **VERIFIED** | 203 − 47 = 156; the 47-core existence claim is the dryrun audit's finding (`aud :32–43`) |
| K17 Checker command `--root . --strict` (`prep :309`) | **VERIFIED** | `scripts/check_relative_links.py --help` shows `--root`, `--json`, `--strict`; exit 0/2 semantics as described |
| K18 Baseline 306 files, 218 links, `OK=132 WARN=0 FAIL=86`, 85 `.cao-tasks` + 1 typo (`prep :313`) | **PARTIAL** | At the `c1ec536` export: 281 files, 218 links, `OK=132 WARN=0 FAIL=86`, and the 86 fail as **85 `.cao-tasks/20261205-phase0-resume/` links + the exact `phase3-wheel极matrix.md` typo at L320**; the s23 review measured 314 files with the same 218/132/0/86. The failure decomposition is exact; only the "306" scan count is capture-bound; see D3 |
| K19 57 resolving `../` links across 9 moved files (`prep :332`) | **PARTIAL** | Same script today: 63 links across 12 files — the capture 9 are all named in the prep (`e6-acceptance-checklist`, `e6-verify-completion`, `phase3-abi3-decision`, `phase3-linux-targets`, `phase3-wheel-matrix`, `phase4-orchestration-spec`, `phase4-runbook-mac`, `release-cut-workflow`, `review-phase3-ci-matrix-analysis-20261212`) and three session-24 work files were added later; capture-bound |
| K20 Exactly one resolving link from a LIVE file into a moved file (`prep :340`) | **VERIFIED** | `cons :300` `./phase-plan-r4.md` is the only such link; a scan of all 12 LIVE files returns exactly that one |
| K21 Three stale markers at `phase-plan.md` L55, `stale-claims-recheck.md` L76, `phase3-linux-targets.md` L320 (`prep :345–347`) | **VERIFIED** | `phase-plan.md:55` "READY, NOT DELETED"; `stale-claims-recheck.md:76` "### 4. D5 Deletion Status — ACTIVE"; `phase3-linux-targets.md:320` contains `phase3-wheel极matrix.md` |
| K22 "63 files today (plan cites 49)" (`prep :351`) | **VERIFIED** | `exec :69` says "the 49 `phase-plan` refs"; at `64fae9b` 59 tracked `.md` files contain `phase-plan`, plus the then-untracked session files ≈ 63; today 564 (drift note N3) |
| K23 §3.5 post-move gate commands (`prep :355–361`) | **VERIFIED** | All commands are valid reads; `--strict` and `git diff --name-status` behave as described |
| K24 §4 manifest format and scope vocabulary (`prep :371–390`) | **VERIFIED** | Format line and ten tags match the §2.3 scope column exactly |
| K25 Summary stub lists 11 original migration rows + the Flag 4 rename (`prep :392`) | **VERIFIED** | `sum` has 11 numbered rows and a "## Rename (Flag 4)" section |
| K26 `phase6-user-gated-items.md` is in the move list; excluding it makes 202 (`prep :400`) | **VERIFIED** | `prep :174` lists it as `phase-specific`; 203 − 1 = 202 |
| K27 Baseline `FAIL=86` vs `exec` §8.6 target `FAIL=0` (`prep :403`) | **VERIFIED** | `exec :269–275` "### 8.6 Acceptance (Phase 6 target)" requires exit 0 with `FAIL=0 WARN=0` |
| K28 §6 grounding sections exist (`prep :410`) | **VERIFIED** | `exec` §1e/§2 rows 9–13/§3 checks 1–6/§4/§8.6; `aud` §1.2/§1.4/§2; `cons` §3.4 C3.5–C3.13/§4/§8 |
| K29 Review status of the prep | **VERIFIED** | `review-phase6-c3-prep-s23.md` = **CHANGES_REQUESTED** (7 RCs), still standing against this file; `review-phase6-c3-prep-fix-s24.md` APPROVED only the separate fix file `plans/phase6-c3-prep-fix-s24.md`; no APPROVED verdict names this file |

**Defect count:** 1 major (D1), 2 minor (D2–D3). Notes N1–N3 are capture drift.

## 1. The document under test

| Property | Value |
|---|---|
| Path | `plans/phase6-c3-prep-s23.md` |
| Size / lines | 22,601 B / 414 lines |
| SHA-256 | `a7dba37963e0e881e2b78973e5c4bcc527f10f33caa146caf3bfe4c5ab0300cb` |
| Git | tracked, clean; blob `e849b464b9ee8b9c5c9d6850726577250f343380` at HEAD and in the worktree; committed `dfdef82` 2026-12-17 08:28:07Z |
| mtime | 2026-12-16 18:53:19Z (matches its "Date: 2026-12-16") |
| Reviews | `review-phase6-c3-prep-s23.md` CHANGES_REQUESTED (7 RCs); the later APPROVED review targets `phase6-c3-prep-fix-s24.md`, a different file; four other reviews cite the prep as input |
| Stated mode | READ-ONLY prep, no moves/edits (`prep :3–12`) |

## 2. Defects

| # | Severity | Defect | Evidence |
|---|---|---|---|
| D1 | **Major** | §1.1 states that the 9-category archive tree in `cons` §3.4 "is retired by Flag 4". The governing execution plan still lists the full `active/`+`archive/phase0/{9 categories}` layout as an open user option, and the consolidation plan still asks the operator to choose it; "Flag 4" is only the rename of `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` to `plans/archive/CONSOLIDATION-SUMMARY.md`. The prep therefore treats a user-gated choice as closed | `prep :22`; `exec :202`; `cons :411`; `sum :27`; `mm :211–216` |
| D2 | **Minor** | The 203-row table is labelled "exact as of 2026-12-16". It is complete for the capture moment (all rows exist, no LIVE overlap, roll-up 203), but the same day's review measured 219 flat `.md` files and found four current files missing from the table, and the prep itself records the count climbing 206 → 215. The label overstates a census that concurrent agents were still extending | `prep :13,:73`; `review-phase6-c3-prep-s23.md` evidence paragraph; live `plans/*.md` = 1,724 |
| D3 | **Minor** | The §3.1 baseline is stated as "Scanned 306 Markdown files". The failure content is exact and reproducible (218 links, `OK=132 WARN=0 FAIL=86`, 85 `.cao-tasks` links + 1 typo), but the scanned-file count varies with untracked files: 281 at `c1ec536`, 314 in the s23 review, and 3,309 now. Presenting 306 as the baseline number invites a false "delta" comparison | `prep :313`; `c1ec536` export run; `review-phase6-c3-prep-s23.md` evidence |

D1 is the only defect that changes behaviour: an executor reading §1.1 could skip the open
restructure-depth question. The fix file `phase6-c3-prep-fix-s24.md` is the approved correction, but
this file still carries the statement and the open CHANGES_REQUESTED review.

## 3. Detail

### 3.1 Snapshot integrity

The 203-row table is complete and self-consistent: scope counts are 1 addenda, 3 analysis, 18
evidence, 9 gates, 3 phase-plans, 38 phase-specific, 106 review, 8 verification, 12 work, 5
workflows; all 203 names resolve under `plans/`; the 12 LIVE names are absent; and 203 + 12 = 215
matches the recorded flat-file total. Reconstructing the capture tree by mtime (209 files at or
before 18:53Z plus 6 modified later) supports 215. The s23 review's 219/4-absent observation is
later drift, which the prep itself anticipates.

### 3.2 Link baselines

The strict checker at the `c1ec536` export prints:

> Scanned 281 Markdown files, 218 relative link(s).
> OK=132  WARN=0  FAIL=86

The JSON report decomposes the 86 failures into 85 links whose target starts
`../.cao-tasks/20261205-phase0-resume/` and exactly 1 link at `phase3-linux-targets.md:320` with target
`phase3-wheel极matrix.md` — the prep's "85 + one typo" statement is exact. The `../` audit script
returns 63 links over 12 files today (capture: 57/9), with the capture's nine files all present. The
LIVE→moved scan returns exactly one link, `cons:300 → ./phase-plan-r4.md`.

### 3.3 Markers and grounding

`phase-plan.md:55` still says "READY, NOT DELETED"; `stale-claims-recheck.md:76` is "### 4. D5
Deletion Status — ACTIVE"; `phase3-linux-targets.md:320` still carries the `极` typo. The grounding
section points at real sections in `exec` (§1e, §2 rows 9–13, §3 checks 1–6, §4 C3/C5, §8.6), `aud`
(§1.2, §1.4, §2) and `cons` (§3.4 C3.5–C3.13, §4, §8). The summary stub holds the 11 original rows
and the Flag 4 rename section.

### 3.4 Capture drift (notes)

- **N1:** `plans/archive/CONSOLIDATION-SUMMARY.md` was an untracked stub at capture (mtime
  18:21:25Z); it is tracked now at `dfdef82`.
- **N2:** The `../` link audit and the `phase-plan` grep count drift upward with new `plans/*.md`
  files (57→63 links; 63→564 files), as the prep predicts.
- **N3:** `exec` and `mm` were edited after the prep; their live line numbers can differ while the
  `64fae9b` baseline matches.

## 4. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git hash-object`, `git rev-parse`, `git log`,
`git show`, `git grep`, `git ls-files`, `git status`, `git archive`, `find`, `ls`, `grep`, `sed`,
`nl`, `python3` (the repo's own read-only checker and a link scan) and `date -u`; the export, the
checker JSON and the derived list were written under `/tmp`. Caveats: (a) the worktree is shared and
`status.md` is the only tracked modification; (b) the prep's exact 18:53Z tree is only partly
reconstructable, so D2/D3 note rather than condemn the capture numbers; (c) the s23 review's own
figures (219 files, 314 scanned) are another same-day capture and are quoted as such.
