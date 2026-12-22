# P6-C2-VOTE-DETAIL-CHECK-J-S26 — verification of the C2 vote-prep detail file

**Task:** verify `plans/phase6-c2-vote-prep-s23-detail.md` (2,533 B; SHA-256
`4e75419746f02f35990baf80a386f05f77383999f3c99d3fe14a38077d91d27d`) against live files and write
this report. This is the redo: the previous attempt wrote
`plans/work-p6-c7-fix3-check-h-s26.md` and left the assigned file missing
(`review-work-p6-c2-vote-detail-check-j-s26.md`, CHANGES_REQUESTED).
**Answer:** the target is exactly the stated 2,533-byte file. Of its dated live claims, **eight
reproduce** (GEMINI absent and ignored at `.gitignore:200`; AGENTS absent; README table/rows and
L28 footnote; three Phase-4 result directories; C1/C3 parallel; root `.md` composition change;
frozen `docs/releases/phase0`; no 1.3x reintroduction) and **four do not hold as live today**:
the `memdio-issues.md` **376 B** figure matches only the HEAD blob (live working tree is **680 B**),
the two headline reference counts **158 / 75** are not reproducible in any current scope (the only
contemporaneous count on record is **61 / 35** tracked), the checker's **FAIL=86 / 85 `.cao-tasks`**
is now **FAIL=359 / 355 `.cao-tasks`** (exit 2 still true), and the Q1/Q2 option arithmetic inherits
the bad counts. The detail also omits that the prep it summarizes was **CHANGES_REQUESTED** and is
superseded by the **APPROVED** `phase6-c2-vote-prep-fix-s24.md`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network
call. The link checker was executed without `--json-out`, so it printed only to stdout and wrote
nothing.
**Capture:** **2026-12-17T21:26Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Scope and path resolution

| Path | Size / lines | Role |
|---|---|---|
| **`plans/phase6-c2-vote-prep-s23-detail.md`** | **2,533 B / 59** | **the verified target**: summary of the s23 vote prep |
| `plans/phase6-c2-vote-prep-s23.md` | 10,856 B / 201 | the prep the detail summarizes; reviewed **CHANGES_REQUESTED** |
| `plans/review-phase6-c2-vote-prep-s23.md` | 5,883 B | the CHANGES_REQUESTED review (mtime `03:39:13Z`) |
| `plans/phase6-c2-vote-prep-fix-s24.md` | 32,088 B / 522 | the corrected successor (mtime `06:49:13Z`) |
| `plans/review-phase6-c2-vote-prep-fix-s24.md` | 3,127 B | **APPROVED** review (mtime `07:51:47Z`) |
| `plans/work-p6-c2-vote-prep-check-j-s26.md` | 9,200 B | the parallel part-J check of the prep itself (15:31Z) |
| **`plans/work-p6-c2-vote-detail-check-j-s26.md`** | — | **this report** (previously missing) |

The detail is dated `2026-12-16` at line 16 and was born `2026-12-17 03:28:43.175Z`; it repeats the
prep's facts one minute after the prep was written (`03:27:52Z`).

## 1. Target identity (re-measured live)

| Property | Value |
|---|---|
| Path | `plans/phase6-c2-vote-prep-s23-detail.md` |
| Size | **2,533 bytes** (`wc -c` = `stat` size) |
| Lines | **59** (59 LF; L59 terminated; 0 CR) |
| SHA-256 | **`4e75419746f02f35990baf80a386f05f77383999f3c99d3fe14a38077d91d27d`** |
| MD5 | `a9fcffc8a897c80d88e554706acac0c9` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `a428294a998e8d67bcdb7fea92aee4bbc82eddf7`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-17 03:28:43.175047104Z` / `2026-12-17 03:28:43.176047104Z` / `644` |
| Layout | L1 title; L3–L8 task-created; L10–L12 no-edits; L14–L25 live facts and counts; L27–L39 Q1/Q2/Q5; L41–L46 cross-ruling; L48–L59 files referenced |

The task's identifiers agree: 2,533 bytes, SHA-256 `4e754197…`.

## 2. Claim-by-claim verification

| # | Claim in the detail | Live check | Verdict |
|---:|---|---|---|
| 1 | `:5` created `plans/phase6-c2-vote-prep-s23.md` | exists, 10,856 B / 201 lines, SHA-256 `6208ace4…`, tracked, clean | ✅ |
| 2 | `:12` no edits to README/GEMINI/memdio-issues, no git mutations | README tracked-clean; GEMINI absent; memdio-issues is modified **later** (`mtime 16:03:02Z`, a session-26 append, 13 h after this file) and its change postdates the detail; no evidence attributes any edit to the detail author | ⚠️ record-level, consistent but not independently attestable |
| 3 | `:17` GEMINI.md ABSENT, gitignored at `.gitignore` L200 | absent; `git check-ignore -v` → `.gitignore:200:GEMINI.md GEMINI.md`; untracked | ✅ |
| 4 | `:18` AGENTS.md ABSENT at repo root | absent; also ignored at `.gitignore:199` | ✅ |
| 5 | `:19` memdio-issues.md Present, **376 B**, tracked, dated log | **live working tree 680 B / 6 lines**, modified, SHA-256 `d6534d59…`; **HEAD blob is 376 B / 4 lines**, SHA-256 `dacc93c8…`; both carry `## 2026-12-11 (session 4)` and both are tracked | ⚠️ exact for HEAD, **stale for the live file** |
| 6 | `:20` README perf table L18-26 (5 rows), footnote L28 | `README.md:18` `## Performance`; L20–L21 header/separator; **rows L22–L26 = 67 / 15 / <1 / 150 / 127 ms (5 rows)**; L28 single-run/provenance footnote | ✅ (the L18 start is the heading, not a row) |
| 7 | `:21` Phase-4 dirs `mac2/results/`, `mac/results/`, `composed2/results` exist | all three present with 36 / 37 / 4 files | ✅ |
| 8 | `:24` GEMINI references **158 lines across files** (labelled live tree) | no current scope yields 158 — see §3 | ❌ unsupported / stale |
| 9 | `:25` memdio-issues references **75 lines across files** (labelled live tree) | no current scope yields 75 — see §3 | ❌ unsupported / stale |
| 10 | `:30` Q1-A Delete file, update **158 refs**, remove from .gitignore, single pointer | option matches the prep; but GEMINI is absent, untracked and ignored, so “delete” is not executable as written (the prep said restore first); the governing docs say **16** refs, not 158; a `.gitignore` edit is outside C2's declared file set | ⚠️ inherits defect + executable-detail gap |
| 11 | `:31` Q1-B Re-create with banner, 0 ref updates, .gitignore stays, **two pointers** | matches the prep; but “two pointers” presumes `AGENTS.md`, which is absent (detail itself says so at `:18`), so neither the one- nor two-pointer criterion is currently met | ⚠️ incomplete outcome |
| 12 | `:34` Q2-A keep: no change, 0 ref churn, root keeps .md | matches; `docs/history/` exists and is not frozen | ✅ |
| 13 | `:35` Q2-B `git mv`, update **75 refs**, cleaner root, archive move-not-delete | move mechanics and D-006 move-not-delete are right; 75 is unsupported and the governing docs say **8** refs | ⚠️ inherits defect |
| 14 | `:38` Q5-A trace each number to ≥5-repeat median+IQR, update footnote | option text matches; the footnote is **L28**, outside C2's L18–26 edit window, so “update footnote” needs operator scope expansion (the prep flagged it, the detail does not) | ⚠️ scope caveat omitted |
| 15 | `:39` Q5-B banner, no number changes, low risk, scope L18-26 | option text matches the prep and the merge map's alternative; no number change | ✅ |
| 16 | `:43` all three rulings gate only C2; C1/C3 parallel | `plans/phase6-chunk-precheck.md:30` “C2 is gated behind 3 user rulings … C1 and C3 can start immediately”; `:43` “C2 (Root-docs) — RUN GATED” | ✅ |
| 17 | `:44` plans' “8 root .md” snapshot no longer matches tree | live root has exactly **8** `.md` but different names — see §6 | ✅ composition differs |
| 18 | `:45` no ruling touches `docs/releases/phase0/*` (frozen) or re-introduces D-007 1.3x | `docs/releases/phase0` exists with 9 tracked files; D-007 text at `decisions.md:50–51`; none of the six option texts adds a 1.3x claim | ✅ (`:55` cites “L50–60”, which overshoots into D-008/D-005; D-007 itself is L50–51) |
| 19 | `:46` checker exits 2 (FAIL=86, 85 `.cao-tasks`) | live: **exit 2**, `Scanned 4743 Markdown files, 890 relative link(s). OK=531 WARN=0 FAIL=359`; **355** of the 359 are `.cao-tasks` | ⚠️ exit true, magnitudes stale |
| 20 | `:50–59` files/line references exist | every named file exists and every cited line is in range; several merge-map anchors land on table headers/separators instead of the rows — see §8 | ⚠️ anchors imprecise |

## 3. The 158 / 75 reference counts

The detail presents them as “live tree” facts (`:23`). Their provenance is the execution-plan census,
not a recounted live tree: `plans/phase6-execution-plan.md:72` reads `… GEMINI (all files) = **158**,
memdio-issues = **75** …`. The same plan's actionable rows say something else:

| Governing line | Text | Count |
|---|---|---|
| `phase6-execution-plan.md:85` | “If deleted, update **16** `GEMINI` refs” | 16 |
| `phase6-execution-plan.md:197` | “delete … update **16** `GEMINI` refs” | 16 |
| `phase6-docs-merge-map.md:47` | “(A) `git rm GEMINI.md`; update **16** refs” | 16 |
| `phase6-execution-plan.md:51/:86` | “**8** files reference it” / “**8** refs” | 8 |
| `phase6-docs-merge-map.md:48` | “update **8** refs” | 8 |

Current live measurements (capture `21:26Z`):

| Scope / command | GEMINI | memdio-issues |
|---|---:|---:|
| `git grep -n` (tracked worktree) | **1,651 lines / 232 files** | **1,164 / 249** |
| same, excluding `plans/` | 969 / 143 | 548 / 139 |
| `plans/` only | 682 / 89 | 616 / 110 |
| `grep -rn --exclude-dir=.git` (tracked + untracked) | **1,958 lines** | **1,955** |
| exact filename `GEMINI.md` / `memdio-issues.md` (tracked) | 1,035 / 189 | 660 / 214 |

No scope reproduces 158 or 75. The only contemporaneous independent count on record is the S23
review: **61 GEMINI lines / 15 files** and **35 memdio-issues lines / 15 files** tracked (an earlier
check 58/15 and 33/14). It explicitly required the 158/75 numbers to be replaced; the APPROVED
`phase6-c2-vote-prep-fix-s24.md` replaced them with exact `git grep` commands and measured **0
target-aware Markdown links**. The detail, written one minute after the rejected prep, repeats the
rejected figures and calls them live.

## 4. memdio-issues.md: 376 B is HEAD, not the live file

| Version | Size | Lines | SHA-256 | Content |
|---|---:|---:|---|---|
| `HEAD:memdio-issues.md` (`08bcf085…`) | **376 B** | 4 | `dacc93c80d54e85a…` | `## 2026-12-11 (session 4)` + two bullets (CRC mismatch, “Not a blocker…”) |
| working tree (mtime `16:03:02Z`) | **680 B** | 6 | `d6534d59c69033a2…` | the same session-4 block **plus** `## 2026-12-17 (session 26)` and a CRC-reports bullet |

So the detail's “376 B” is exactly the tracked HEAD blob and was exact for the s23 working tree, but
it is no longer a live-size statement: the working tree grew by a 2-line session-26 section 13 hours
after the detail was written. “Tracked” and “dated log / session 4 entry” remain true.

## 5. README table and Phase-4 directories

- `README.md` is 353 lines, 13,663 B, tracked-clean, SHA-256 `0ecf3e35…`. The performance block is
  heading L18, header L20, separator L21, **five data rows L22–L26**, footnote L28. The detail's
  “L18-26 (5 rows)” is the conventional shorthand; strictly the rows are L22–L26.
- The L28 footnote still says “single-run measurements from development. Provenance (host, n, date)
  not found in the repo” and points at `phase4-results/mac2/results/` and `composed2/`.
- `phase4-results/mac2/results/` (36 files), `phase4-results/mac/results/` (37), and
  `phase4-results/composed2/results/` (4) all exist; `composed2/` also holds `long/` and `short/`.

## 6. Root `.md` composition

Live root `.md` (exactly **8**): `PARITY.md`, `README.md`, `backlog.md`, `decisions.md`,
`memdio-issues.md`, `phase5-report.md`, `rust-ai-tooling.md`, `status.md`.

The plans' snapshot (`phase6-execution-plan.md:25`, “Root `.md` (6)”, listing eight names) and
`status.md:284` include `AGENTS.md` and `GEMINI.md` and do not include `PARITY.md` or
`phase5-report.md`. The detail's “no longer matches tree” (`:44`) is therefore right about
composition, even though the count is still eight — two snapshot names are absent and two live
names are new.

## 7. Link-checker claim

Live read-only run (no output file): exit **2**; `Scanned 4743 Markdown files, 890 relative link(s).
OK=531 WARN=0 FAIL=359`; **355** broken entries resolve under `.cao-tasks` (the dominant missing
`.cao-tasks/20261205-phase0-resume/*` targets). `.cao-tasks` itself exists, but the dated sub-tree in
those links does not. The detail's `FAIL=86, 85 .cao-tasks` is a dated magnitude (the S23-era number);
the exit code and the `.cao-tasks` dominance survive, the count is 4.2× stale. The judgment that it
“cannot be C2 exit gate until scoped” remains valid.

## 8. “Files Referenced” audit

Every file named at `:50–59` exists and every cited line number is within the file (execution plan
276 L, consolidation 452 L, merge map 303 L, precheck 48 L, link check 48 L, decisions 206 L,
`.gitignore` 203 L, `status.md` 2,342 L, README 353 L, memdio-issues 6 L). Topical spot checks:

| Cited | Live content | Note |
|---|---|---|
| `phase6-execution-plan.md:25,39,50,51,72,85,86,87,157,158,197,198,201,213` | root inventory, README row, GEMINI/memdio rows, census 158/75, C2 file set, verification command, Q1/Q2/Q5, DAG | all topical; **L85/L197 say 16 refs** and **L51/L86 say 8**, contradicting the 158/75 the detail adopts |
| `phase6-docs-consolidation-plan.md` L29…L444 | README/GEMINI/memdio inventory, options, C1 checklist, success criterion L420, “did not read” L444 | all topical |
| `phase6-docs-merge-map.md:45,46,52-56,198,199,209` | L45/L46 are header + separator, not rows; **the README banner row is L58**, outside L52–56; L198/L199 are header + separator with the gate rows at **L200–L202**; L209 is the C3.5 row | ⚠️ several anchors land on headers/separators; no quote is supplied to re-find them |
| `phase6-chunk-precheck.md` C2 row, flag 1 | C2 row at L12; flag 1 at L30 (“C2 is gated … C1 and C3 can start immediately”) | ✅ |
| `decisions.md` “D-007 L50-60” | D-007 is **L50–51**; L52 starts D-008, L55 D-005, L59 USER RULINGS | ⚠️ range overshoots |
| `.gitignore:200` | `GEMINI.md` (L199 `AGENTS.md`) | ✅ |
| `status.md:284` | root-set sentence naming AGENTS/GEMINI as kept | ✅ text exists, but it is itself stale |
| `README.md:18-26,28` | performance block + footnote | ✅ |
| `memdio-issues.md` (376 B, session 4) | HEAD exact; live 680 B | ⚠️ see §4 |

## 9. Supersession status

The detail is a faithful condensed copy of `phase6-c2-vote-prep-s23.md`, but that prep was
**CHANGES_REQUESTED** at `03:39:13Z` on five points (the 158/75 counts, Q1 executability/banner
misassignment, Q2 active-reference claims, Q5 scope, and the gate). The corrected
`phase6-c2-vote-prep-fix-s24.md` (`06:49:13Z`) was **APPROVED** at `07:51:47Z`. The detail mentions
none of this and therefore reads as current, while its numbers are the rejected ones. Anyone using
it as vote input would resurrect the exact claims the reviewer and fix retired.

## 10. Verdict

**The detail is reliable on the tree and unreliable on the numbers and on currency.**

- ✅ Accurate as a snapshot of composition: GEMINI/AGENTS absent and ignored, README block and
  footnote, three Phase-4 directories, C1/C3 parallelism, root `.md` mismatch, frozen phase0,
  no 1.3x reintroduction, checker exit 2.
- ❌ Not accurate as current live fact for: `memdio-issues.md` size (376 B HEAD vs 680 B live),
  the 158/75 reference counts (no reproducible scope; governing docs say 16/8), the checker
  FAIL magnitude (86/85 → 359/355), and the Q1/Q2 rewrite arithmetic built on those counts.
- ⚠️ Citation quality: merge-map anchors are off by one to two rows, D-007's range overshoots, and
  the detail omits the prep's CHANGES_REQUESTED/superseded status.

No files were changed to “fix” the target; this is a verification report only.

## 11. Method and read-only statement

- Commands: `ls`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `sed -n`, `nl`, `grep`, `git grep`,
  `git status --porcelain`, `git rev-parse`, `git ls-files`, `git check-ignore -v`, `git log`,
  `git show HEAD:…`, `git cat-file -s`, `find`, `diff`, `python3 scripts/check_relative_links.py`
  (stdout only, no `--json-out`, exit 2 captured).
- Counts were taken at `21:26Z`; `status.md` is still being appended to by other work (2,342 lines,
  671,808 B at capture), but every claim checked here is line- or file-anchored.
- The detail, its source prep, the fix, both reviews and the part-J check were read as files; no
  content was copied from another report without re-running the underlying check.

Only `plans/work-p6-c2-vote-detail-check-j-s26.md` was written. No source, plan, review, evidence,
index or fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p6-c2-vote-detail-check-j-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:26Z; sizes, hashes and link counts are capture-time,
and `status.md` was still growing.*