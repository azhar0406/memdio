# P6 dry-run path audit — claim verification E (s26)

**Task:** verify the claims in `plans/phase6-dryrun-path-audit.md` against live files.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision, fixture or review file was edited, created, moved or deleted; no Git mutation; no build,
test or benchmark; no network. Every command was a read (`stat`, `wc`, `sha256sum`, `git log`,
`git show`, `git ls-tree`, `git rev-parse`, `git cat-file`, `git grep`, `git status`, `ls`, `find`,
`grep`, `sed`, `nl`, `date -u`).
**Capture:** 2026-12-17T15:09–15:14Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; tracked tree differs from HEAD only by ` M status.md`
(the worktree is shared and status.md grows continuously).

**Citations.** `aud :N` = `plans/phase6-dryrun-path-audit.md`; `plan :N` =
`plans/phase6-docs-consolidation-plan.md`; `dry :N` = `plans/phase6-consolidation-dryrun.md`;
`dec :N` = `decisions.md`; `ops :N` = `plans/phase6-ops-docs.md`.

---

## 0. Bottom line

**The audit's substantive findings hold.** Its vanished paths were never tracked, every C3 source file
still exists at its listed `plans/<name>.md` path, the plan/`docs/` inconsistencies it names are real,
`docs/releases/phase0/` is intact, and C1–C5 remain unexecuted. Of 27 checkable claims, **21 verify, 6
are partial** (mostly capture-bound counts or off-by-a-line references), **0 are wrong and 0 are
unverifiable**. No material defect was found: nothing in the audit would misdirect an execution pass.

| Claim | Verdict | Live fact |
|---|---|---|
| K1 Identity: 10,067 B, 116 L, sha256 `87cf234e…`, tracked, committed | **VERIFIED** | 10,067 B, 116 L, sha256 `87cf234e47a0…a6799774`, blob `6ee3bfbb…` equals the worktree blob; commit `dfdef82` 2026-12-17 08:28:07Z; mtime 2026-12-16 18:26:09Z |
| K2 Header: `phase5-parity` @ `64fae9b`, main @ `a4712d0` (`aud :3`) | **VERIFIED** | `64fae9b` is a commit (2026-12-16 13:25:25Z) on `phase5-parity`/`origin/phase5-parity` and an ancestor of HEAD; `main` = `a4712d0` (2026-12-12 22:44:49 +0530) |
| K3 Sources: dryrun and consolidation plan, both dated 2026-12-12 (`aud :4–5`) | **VERIFIED** | `dry` 6,627 B committed `7aa7bee` 2026-12-12 18:49:13 +0530; `plan` 22,873 B committed `753805d` 2026-12-12 14:12:10 +0530; contents unchanged since |
| K4 `GEMINI.md` gone, 132 B, never tracked, explicit `.gitignore` entry (`aud :15`) | **VERIFIED** | Absent; `git log --all` count 0; `.gitignore:200` `GEMINI.md`; size 132 B is the plan's own recording (`plan :31`) |
| K5 `AGENTS.md` gone, 453 B, "KEEP ONLY THIS", 13 tracked refs at capture (`aud :16`) | **VERIFIED** | Absent; 0 commits on any ref; `.gitignore:199`; `plan :32` records 453 B and "YES (KEEP ONLY THIS)"; exactly 13 tracked files matched `AGENTS.md` at `64fae9b` (now 57 — drift) |
| K6 `HANDOFF-2026-12-11-supervisor-restart.md` gone, never tracked (`aud :17`) | **VERIFIED** | Absent; 0 commits; still cited by `plan :360` and `plan :432` |
| K7 `docs/history/artifacts-2026-12-11/` 10 files gone, never tracked (`aud :18`) | **VERIFIED** | Directory absent; 0 commits; the plan tree lists exactly the same 10 names (`plan :48–58`); D-006 records 9 artifacts plus `INDEX.md` (`dec :46–47`) |
| K8 `.cao-tasks/20261205-phase0-resume/…` gone; `.cao-tasks` gitignored; only `verification/` remains (`aud :19`) | **VERIFIED** | Path absent; `.gitignore:174` ignores `.cao-tasks/`; `ls .cao-tasks` returns only `verification/` |
| K9 Root files: README 13.7 KB, rust-ai-tooling 6.2 KB, memdio-issues 376 B; status/backlog/decisions present (`aud :23–24`) | **VERIFIED** | 13,663 B; 6,369 B; 376 B; all three state files present |
| K10 Submodule READMEs present (`aud :25`) | **VERIFIED** | `memdio-rs/README.md` 2,760 B, `memorybench-provider/README.md` 1,417 B, `integrations/README.md` 2,651 B |
| K11 `docs/history/` legacy plans still top-level, no `legacy-plans/` (`aud :26–28`) | **VERIFIED** | Exactly the four named files at the top level; `docs/history/legacy-plans` absent |
| K12 `docs/releases/phase0/` = 9 files (4 md/json pairs + provenance); plan's "5 .md + 5 .json" already wrong (`aud :29–31`) | **VERIFIED** | 9 files: `postfix-gate-{a37,mac}-{long,short}.{md,json}` + `provenance.md` = 5 md + 4 json; `plan :64` says "5 .md + 5 .json pairs" |
| K13 All C3-enumerated files still exist at `plans/<name>.md` (`aud :32–43`) | **VERIFIED** | All 46 files named in the audit exist; see D3 for the "47" label |
| K14 `status.md` cites `plans/review-*`: 29 refs, ">= 20" (`aud :44–45`) | **VERIFIED** | 29 lines in `64fae9b:status.md` contain `plans/review-` (32 occurrences, 27 distinct paths); now 112 occurrences / 105 distinct |
| K15 `decisions.md` cites `review-phase-plan-r2` and `review-verification-d-c` once each (`aud :45–46`) | **VERIFIED** | 1 each at `64fae9b` and today |
| K16 `memdio-rs/bench/run_repeats.py` has 5 `docs/releases` refs (`aud :46–47`) | **VERIFIED** | 5 occurrences |
| K17 README perf table is now sourced by a footnote citing `phase4-results/mac2/results/` and `phase4-results/composed2/`, both existing (`aud :48–51`) | **PARTIAL** | Footnote at `README.md:28` cites both and both dirs exist, but the audit's line arithmetic is wrong: the table is L20–26 and the footnote L28, not "L18–24"; see D1 |
| K18 Root `.md` = 8, `PARITY.md`/`phase5-report.md` added (`aud :57`) | **VERIFIED** | 8 root `.md` including both named files; `plan :41` says 19 |
| K19 `plans/`: 195 entries, 194 `.md`, 100 `review-*.md`, 2.42 MB, 190 tracked (`aud :58`) | **PARTIAL** | 190 tracked entries and 100 `review-*.md` reproduce exactly; `195/194/2.42 MB` do not (best reconstruction at 18:26Z: 191 files, 190 `.md`, 2.21 MB); see D4 |
| K20 `docs/`: 84.6 KB, 9 `.md` = the tracked set (`aud :59`) | **PARTIAL** | 9 `.md` on disk and 9 tracked reproduce; the byte figure is capture-bound (now 108 KB) |
| K21 `status.md` 971 L, `backlog.md` 118, `decisions.md` 162, all three tracked (`aud :60`) | **PARTIAL** | `backlog` 118 and `decisions` 162 match `64fae9b` exactly and all three are tracked; `status` was 840 L at `64fae9b` and 1,012 at `dfdef82`, so 971 is only the uncommitted 18:26 state and is not reproducible |
| K22 `phase-plan-r2.md` listed twice for C3, at `plan` L215 and L224 (`aud :64–66`) | **PARTIAL** | The duplicate is real (`plan :214` under `phase-plans/`, `plan :224` under `phase-specific/`), but L215 is `phase-plan-r3.md`; see D2 |
| K23 C5.7/dryrun target `plans/archive/phase0/…` vs actual untracked `plans/archive/…`; `active/`, `docs/README.md`, `plans/README.md`, manifest absent (`aud :67–71`) | **PARTIAL** | All five absences verified (`plan :342`, `plan :424`, `plan :254`, `plan :332`); the summary was indeed untracked at capture (mtime 2026-12-16 18:21:25Z) but is tracked now at `dfdef82`; see D5 |
| K24 `phase6-ops-docs.md` §3.1 introduces `docs/release/` (singular), distinct from `docs/releases/` (`aud :72–75`) | **VERIFIED** | `ops :80–88` names `docs/release/` as the canonical home; `docs/release/` is absent and `docs/releases/phase0/` is present |
| K25 Live chain: execution plan modified 2026-12-16 18:23 declares the consolidation plan "EXECUTABLE NOW (chunks 1–6)"; merge-map, precheck, its review, rulings brief and archive summary form the chain; several uncommitted (`aud :79–88`) | **VERIFIED** | `plan` text at `phase6-execution-plan.md:16`; all five chain files exist; the M/?? set was committed at `dfdef82` (or reverted), so the capture state is consistent; the file mtime is now 2026-12-17 03:42:31Z |
| K26 §2.3 D-006: 9 archived root artifacts untracked and gone (`aud :99–102`) | **VERIFIED** | `dec :46–47` "9 superseded root artifacts moved (not deleted) … with INDEX.md"; directory absent and untracked |
| K27 §3: no `active/`, no `archive/phase0/`, no `legacy-plans/`, no `docs/README.md`, no manifest; C3 sources intact; 147 extra `plans/` files (`aud :108–116`) | **VERIFIED** | Every absence confirmed; 147 = 194 − 47 arithmetic matches the audit's own §1.3 |

**Defect count:** 0 major, 3 minor (D1–D3), 2 capture-bound notes (D4–D5).

## 1. The document under test

| Property | Value |
|---|---|
| Path | `plans/phase6-dryrun-path-audit.md` |
| Size / lines | 10,067 B / 116 lines |
| SHA-256 | `87cf234e47a012942bd50b71170337b286746408536ba7e72a32d81ba6799774` |
| Git | tracked, clean; blob `6ee3bfbbb9c5c880674484eb9e772f07dea492a3`, committed at `dfdef82` (2026-12-17 08:28:07Z), identical at HEAD |
| mtime | 2026-12-16 18:26:09Z (matches its "Date: 2026-12-16") |
| Reviews | none — `plans/review-p6-c1-checker-path-audit-fix-s24.md:43` cites it as one of eight plain-text mentions of four names, not a review of this file |
| Stated method | `ls`/`find`, `git ls-files`, `git log --all`, `git grep`, `git status` (`aud :6–7`) |

## 2. Defects

| # | Severity | Defect | Evidence |
|---|---|---|---|
| D1 | **Minor** | The README item gives wrong line numbers: it says the table "shifted to L18–24" and that "L18–26 is now the perf table plus a footnote". The table is L20–26 (heading L18, footnote L28); `README.md` is unchanged since 2026-12-16 12:27:45Z and identical at `64fae9b` and HEAD, so this is not capture drift. The substance — the table is now sourced and the plan's "unsourced" framing is stale — still holds | `aud :48–51`; `README.md:18–28`; `git diff 64fae9b -- README.md` (empty) |
| D2 | **Minor** | §1.4.1 places the duplicate at `plan` L215; L215 is `phase-plan-r3.md`. The duplicate is real but sits at L214 (`phase-plans/`) and L224 (`phase-specific/`) | `aud :64–66`; `plan :214,:224`; `plan :296,:301` (C3.11/C3.12) |
| D3 | **Minor** | "all 47 enumerated" overstates its own list: the parenthetical names 46 files, and the plan's §3.4 tree enumerates 42 paths (41 unique, since `phase-plan-r2` is listed twice). "47" is the independent count from `plan :166`, not the size of the enumeration. Every named file exists, so the operative claim is unaffected | `aud :32–43`; `plan :166,:213–226`; existence check 46/46 |
| D4 | **Note** | `plans/` and `status.md` figures are capture-bound and not exactly reproducible: 190 tracked entries and 100 `review-*.md` re-derive, but 195 entries / 194 `.md` / 2.42 MB do not (mtime-bounded reconstruction at 18:26Z: 191 files, 190 `.md`, 2.21 MB), and 971 `status.md` lines is between the 840 at `64fae9b` and 1,012 at `dfdef82`. Consistent with an active uncommitted session, not with a wrong baseline | `aud :58–60`; `git ls-tree 64fae9b plans/`; `find plans -maxdepth 1 -type f ! -newermt '2026-12-16 18:26:09'`; `git show dfdef82:status.md` |
| D5 | **Note** | Two status statements have since been overtaken by the `dfdef82` commit: `plans/archive/CONSOLIDATION-SUMMARY.md` is now tracked (was "untracked, 2026-12-16"), and the M/?? set at `aud :84–88` is now clean or committed (`phase6-execution-plan.md`, `phase6-docs-merge-map.md`, `phase6-c2-rulings-brief.md`, the summary at `dfdef82`; `phase6-chunk-precheck.md` and its review back at `7aa7bee`/`cdf908d`). The audit is explicitly dated, so this is drift, not error | `aud :67–71,:84–88`; `git log --all -- <paths>`; `git status --porcelain` |

None of D1–D3 changes an action: the audit's recommendations (refresh the manifest, treat the
GEMINI/AGENTS chapter as dead, recover D-006 bytes from the Mac, freeze `docs/releases/phase0/`) are
unaffected. D4–D5 are timestamps of a moving shared worktree.

## 3. Detail on the load-bearing findings

### 3.1 Vanished paths (§1.1) — all real, all never tracked

`git log --all -- <path>` returns zero commits for `GEMINI.md`, `AGENTS.md`,
`HANDOFF-2026-12-11-supervisor-restart.md` and `docs/history/artifacts-2026-12-11`; none of them
exists on disk. `.gitignore:199–200` carries the explicit "per-tool agent instruction stubs" pair.
`.cao-tasks/` is ignored at `.gitignore:174` and now holds only `verification/`. The 10 artifact
names in `aud :18` match the plan's tree one for one (`plan :48–58`), and D-006 confirms the count
("9 superseded root artifacts … with INDEX.md", `dec :46–47`).

### 3.2 Surviving paths and the C3 inventory (§1.2)

- Root sizes are exact: README 13,663 B, `rust-ai-tooling.md` 6,369 B, `memdio-issues.md` 376 B.
- `docs/history/` still holds the four legacy plans at the top level; `legacy-plans/` does not exist.
- `docs/releases/phase0/` holds the exact nine paths the plan tree prints, and the plan's own prose
  header ("5 .md + 5 .json pairs") is wrong as the audit says: 5 md (four gate reports plus
  `provenance.md`) and 4 json.
- All 46 files named in `aud :33–42` exist under `plans/<name>.md`; the C3 move has not been applied.
- `status.md` at `64fae9b` has 29 lines citing `plans/review-`; `decisions.md` cites
  `review-phase-plan-r2` and `review-verification-d-c` once each; `run_repeats.py` has five
  `docs/releases` references.
- README's footnote does cite `phase4-results/mac2/results/` and `phase4-results/composed2/`, and both
  directories exist; only the L18–24/L18–26 arithmetic is wrong (D1).

### 3.3 Counts (§1.3)

Root `.md` = 8 (`PARITY.md` and `phase5-report.md` are the two additions the audit names).
`docs/` = 9 `.md`, the tracked set. `backlog.md` 118 lines and `decisions.md` 162 lines match
`64fae9b` exactly; all three state files are tracked. `plans/` has 190 tracked entries at `64fae9b`
and 100 `review-*.md` files carry an mtime at or before the audit's capture. The remaining figures
drift (D4) and today are far larger: 1,680 entries, 1,678 `.md`, 514 `review-*.md`, 18 MB, and
1,557 `status.md` lines.

### 3.4 Plan-internal problems (§1.4)

- `phase-plan-r2.md` is genuinely listed twice for C3 (`plan :214` and `plan :224`), and the two
  destinations are `phase-plans/` (C3.11, `plan :296`) and `phase-specific/` (C3.12, `plan :301`).
- The C5.7 target `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (`plan :342`, `plan :424`) does not
  exist; the actual summary is `plans/archive/CONSOLIDATION-SUMMARY.md`, created 2026-12-16
  18:21:25Z, whose "Rename (Flag 4)" section rebases exactly as the audit describes — flat
  `plans/archive/`, filenames preserved. `plans/active/`, `docs/README.md` (`plan :254`),
  `plans/README.md` (`plan :319`) and `plans/reference-manifest.txt` (`plan :332`) are all absent.
- `phase6-ops-docs.md:80` does introduce `docs/release/` as the canonical home while
  `docs/releases/phase0/` is the evidence of record; the naming collision is real.

### 3.5 The live chain (§1.5) and the closing sections

`phase6-execution-plan.md:16` carries the "EXECUTABLE NOW — this plan executes it (chunks 1–6)" text
(the same line existed at `64fae9b`, so the audit's point is the declaration, not who wrote it). All
five chain files exist. The uncommitted set the audit lists was resolved by `dfdef82` or by
restoring the earlier blobs, which is why the worktree is clean apart from `status.md` today. §2.3's
D-006 gap and §3's absence list both verify against `decisions.md` and the live tree.

## 4. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git hash-object`, `git rev-parse`,
`git cat-file`, `git ls-tree`, `git log`, `git show`, `git grep`, `git diff --stat`, `git status`,
`ls`, `find`, `grep`, `sed`, `nl` and `date -u`. Caveats: (a) the worktree is shared, so live counts
grow minute by minute and `status.md` is the only tracked modification; (b) the audit's uncommitted
2026-12-16 state is partly unreconstructable, so D4/D5 note rather than condemn; (c) no mtime can
prove what a file looked like at 18:26Z on 2026-12-16 beyond the surviving evidence above.
