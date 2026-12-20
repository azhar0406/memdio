# P6 C1 execution-plan draft — claim verification H (s26)

**Task:** verify the claims in `plans/phase6-c1-execution-plan-draft-s24.md` against live files.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision, fixture or review file was edited, created, moved or deleted; no Git mutation; no build,
test or benchmark. The repo's own read-only link checker was run once with `--strict --json` and its
output/JSON were written under `/tmp/opencode`.
**Capture:** 2026-12-17T15:20–15:35Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; only ` M status.md` differs from HEAD.

**Citations.** `draft :N` = `plans/phase6-c1-execution-plan-draft-s24.md`; `exec :N` =
`plans/phase6-execution-plan.md`; `inv2 :N` = `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md`;
`chk :N` = `plans/phase6-c1-execution-checklist-s24.md`; `rv-draft` =
`plans/review-phase6-c1-execution-plan-draft-s24.md`; `rv-verify` =
`plans/review-work-p6-c1-current-checker-state-verify-s24.md`.

---

## 0. Bottom line

**The draft is factually sound.** Everything load-bearing reproduces: the C1 scope it takes from the
execution plan, the whole §2 pre-state table, all four source line counts, SHA-256 values and Git
blobs, the `mepio`→`memdio` typo, the six-link `docs/README.md` draft (byte-identical to its source),
the checker baseline (890 targets, `OK=531 WARN=0 FAIL=359`, exit 2, 101 live + 86 × 3 snapshot
layers, 88 unique resolved targets — all reproduced by a live re-run today), and the arithmetic of
the expected delta. Of 21 checkable claims, **18 verify, 2 are partial (capture-bound) and 1 is
minor-labelled**; no claim is wrong.

**Standing verdict:** the draft has its own review, `rv-draft`, **CHANGES_REQUESTED** (2026-12-17
11:50:44) with two required changes. **RC1 is a real (minor) wording defect** and is confirmed here.
**RC2's premise is false:** it says the approved verification report "records 337 files, not 2,331",
but that report records `Scanned 2331 Markdown files` at 10:20:26Z (`rv-verify :5`; the verification
artifact `:14`), and the string `337` occurs nowhere in the three files involved. The draft's row 1
is correct as written; RC2 should be withdrawn or re-aimed at the second row.

| Claim | Verdict | Live fact |
|---|---|---|
| K1 Identity: 24,372 B, 445 L, sha256 `4d45ea1b…`, tracked, committed | **VERIFIED** | 24,372 B, 445 L, sha256 `4d45ea1b31c6…19d0864f9`, blob `a90bd433…` equals the worktree blob; committed `3c78fc2` 2026-12-17 10:30:12Z; mtime 2026-12-17 10:26:42Z |
| K2 Capture: 10:25–10:26Z, HEAD `97c5c8c`, `phase5-parity`, Debian 12, x86_64 (`draft :8–10`) | **VERIFIED** | `97c5c8ca…` is the 2026-12-17 10:18:29Z commit, an ancestor of HEAD and HEAD at 10:25Z (next commit `3c78fc2` 10:30:12Z); `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, `uname -m` = x86_64 |
| K3 Sources read exist; checklist review APPROVED; checker-state verify APPROVED; path-audit recheck CHANGES_REQUESTED (`draft :12–25,:34–47`) | **VERIFIED** | All 15 named paths exist; `review-p6-c1-execution-checklist-s24.md:3` "**Verdict: APPROVED.**"; `review-work-p6-c1-current-checker-state-verify-s24.md:3` single line verdict = APPROVED; `review-p6-c1-checker-path-audit-fix2-recheck-s24.md:3` "**Verdict: CHANGES_REQUESTED.**" with the broken-only-proof and mention-count items (labelled 1./2., see D3) |
| K4 `chk :7` still says "Review verdict = CHANGES_REQUESTED" and is stale (`draft :34–36`) | **VERIFIED** | `chk :7` "> **Status:** Review verdict = CHANGES_REQUESTED. Do NOT execute until blockers below are resolved."; the checklist's own review is APPROVED |
| K5 The checklist misspells `IMPLEMENTATION_PLAN.md` (`draft :40–41`) | **VERIFIED** | `chk :104` contains `` `IMPLLEMENTATION_PLAN.md` `` once; the correct spelling appears 4 times elsewhere in the file |
| K6 C1 scope from `exec :149–153`: new `docs/README.md` + 4 leaf moves into `docs/history/legacy-plans/` (`draft :57–71`) | **VERIFIED** | `exec :149` heading "**Chunk C1 — Docs archivist**", `:150` owner "Dev A", `:151` exactly `docs/README.md` (new) + the four `docs/history/…` leaf moves, `:152` verification, `:153` "Dependencies: none" |
| K7 §2 pre-state table, eight rows (`draft :75–88`) | **VERIFIED** | `docs/history/` tracked = exactly the 4 files, no `legacy-plans/`, no hidden entries; `docs/README.md` and `plans/README.md` absent; `git status --porcelain -- docs/` and `git diff --cached -- docs/` empty; `docs/releases/phase0/` present with 9 tracked files and clean; root `README.md` has 1 external Markdown link and 0 relative targets; ` M status.md` only |
| K8 §2.1 source identity: line counts 67/77/1162/89, four SHA-256 values, four Git blobs (`draft :90–100`) | **VERIFIED** | `wc -l` = 67/77/1162/89; `sha256sum` = `325c190d…b5bfac343`, `0f373caa…1556025b`, `1990a375…29dc951a`, `83f0301e…1fb59d17c`; `git ls-files -s` blobs = `405fb63e…`, `10028c2b…`, `a02113c6…`, `a5b792a1…` — all eight values match character for character |
| K9 "`mepio-complete-plan.md` in the execution plan is a typo" (`draft :99–100`) | **VERIFIED** | `exec :59` and `exec :82` spell `mepio-complete-plan.md`; no `*mepio*` file exists in the tree |
| K10 §3/§4 line refs into inventory fix2: §6 386–489, §4 248–267, §8 541–585 (`draft :108–109,:189,:248`) | **VERIFIED** | `inv2 :386` and `:489` are the fences of the §6 preflight block; `:248`/`:267` the fences of the §4 README draft; `:541` the §8 fence and `:585` its closing text; the section headings are §4 (L243), §6 (L374), §8 (L531) |
| K11 Step 6 `docs/README.md` draft: exact content, 6 relative links, no `AGENTS.md`/`GEMINI.md` link (`draft :191–213`) | **VERIFIED** | `draft :192–209` is byte-identical to `inv2 :249–266` (18 lines, `diff` empty); the block contains exactly 6 relative Markdown links (4 legacy destinations + `../plans/phase-plan.md` + `../status.md`) and no AGENTS/GEMINI link |
| K12 Capture-time all-status scan: 0 hits for the four names or `docs/history` in 890 targets (`draft :120–122,:286–297`) | **VERIFIED at capture** | Live re-run: 0 of the 359 fail targets name any of the four files or `docs/history`; the review's independent scan records the same 890 targets and zero hits; every textual `](…MVP_PLAN.md)`-style hit in the tree is inside a fenced or 4-space-indented code block, which the checker does not parse |
| K13 Root `README.md`: 1 external URL, 0 relative targets (`draft :86,:276–279`) | **VERIFIED** | The only Markdown link in `README.md` is `](https://github.com/xiaowu0162/LongMemEval)`; the other four `http://` strings are bare `curl` examples in code, not link targets; checker findings for `README.md` = 0 |
| K14 The four moved files contain 10 `](#anchor)` self-anchors and no inbound Markdown links (`draft :286–291`) | **VERIFIED** | `grep -o '](#' docs/history/memdio-complete-plan.md` = 10 (table of contents, L6–15); no checker-parsed link anywhere targets the old or new names |
| K15 Old paths remain as backticked prose at `phase-plan.md:27,32` and `status.md:137` (`draft :292–297`) | **VERIFIED** | `plans/phase-plan.md:27` lists `` `docs/history/memdio-complete-plan.md` `` in a table cell and `:32` in a blockquote warning; `status.md:137` "Disambiguation recorded in the file: `docs/history/memdio-complete-plan.md` …"; none is a Markdown link |
| K16 §5.1 row 1: approved verify 2026-12-17T10:20:26Z, HEAD `97c5c8c`, 2331 scanned, 890 targets, 531 OK, 0 WARN, 359 FAIL, exit 2 (`draft :319`) | **VERIFIED** | `rv-verify :5` "2,192 → 2,331 scanned Markdown files; both have 890 links, OK=531, WARN=0, FAIL=359"; `work-p6-c1-current-checker-state-verify-s24.md:14–15` prints exactly "Scanned 2331 Markdown files, 890 relative link(s). / OK=531 WARN=0 FAIL=359" |
| K17 §5.1 row 2: this draft 10:25:53Z, 2344 scanned, same 890/531/0/359/exit 2 (`draft :320`) | **PARTIAL** | Capture-bound: no retained artifact carries the 2344 figure, and the scanner count has since moved (2,331 at 10:20Z → 2,338 during the approved verification's own rerun → 3,253 at 15:30Z today); the stable quantities (890/531/0/359/2) reproduce live |
| K18 Failure decomposition 101 live + 86 × 3 snapshot layers = 359; 88 unique missing targets, mostly never-tracked `.cao-tasks/…` plus one typo (`draft :325–331`) | **VERIFIED** | Live re-run today: 101 `plans/`, 86 `phase5-results/source-snapshot-s24/tree`, 86 `phase5-results/source-snapshot-final-s24/tree`, 86 in the nested `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/` layer = 359; unique resolved targets = exactly 88 (21 at the repo root, 63 snapshot variants, 4 occurrences of the `phase3-wheel极matrix.md` typo); draft's layer naming is loose — see D1 |
| K19 §5.2 expected delta: targets 890→896, OK 531→537, WARN 0, FAIL 359, exit 2, snapshot findings unchanged (258), scanned +1 (`draft :335–349`) | **VERIFIED** | Arithmetic exact (six new links, six new OK, fail/warn unchanged, 86 × 3 = 258) and consistent with the live totals |
| K20 §7 gates: execution approval, separate staging/commit approval, strict gate stays blocked, no push/tag/release (`draft :420–433`) | **VERIFIED** | `exec :152` requires `missing=0` and `exec §8.6` (L269–276) requires exit 0 with `FAIL=0 WARN=0`; the live checker exits 2 with `FAIL=359`, so the strict gate is indeed blocked |
| K21 The draft is a draft awaiting approval and is not an authorization (`draft :3–6,:31–33,:444–445`) | **VERIFIED** | Stated mode is planning-only; no `docs/` change exists live (`git status --porcelain -- docs/` empty, `legacy-plans/` and `docs/README.md` absent) |

**Defect count:** 0 major, 3 minor (D1–D3) in the draft; plus one correction to its review (D4).

## 1. The document under test

| Property | Value |
|---|---|
| Path | `plans/phase6-c1-execution-plan-draft-s24.md` |
| Size / lines | 24,372 B / 445 lines |
| SHA-256 | `4d45ea1b31c663288a65997fca27ca47169cb471dc3453823b07bfa19d0864f9` |
| Git | tracked, clean; blob `a90bd43350dcb1fd4650546a10bedcae0162ef22` at HEAD and in the worktree; committed `3c78fc2` 2026-12-17 10:30:12Z |
| mtime | 2026-12-17 10:26:42Z (matches its "Capture 10:25–10:26Z") |
| Reviews | `review-phase6-c1-execution-plan-draft-s24.md` **CHANGES_REQUESTED** (11:50:44, 2 RCs); `review-work-p6-c1-exec-plan-draft-verify-s24.md` CHANGES_REQUESTED but of the separate verification report; three other reviews cite the draft as a source only — `review-work-p6-c1-path-check-s26.md` (APPROVED, confirms §2.1 pairs), `review-work-p6-c1-exec-plan-link-audit-s25.md` and `review-work-p6-readme-link-count-s25.md` (both CHANGES_REQUESTED on other files) |
| Stated mode | PLANNING ONLY, no execution (`draft :3–6`) |

## 2. Defects

| # | Severity | Defect | Evidence |
|---|---|---|---|
| D1 | **Minor** | §5.1 names the three snapshot layers as `…/source-snapshot-s24/tree/plans`, `…/source-snapshot-final-s24/tree/plans` and "nested s24-inside-final". The counts are right, but the two outer layers are rooted at `…/tree` (not `…/tree/plans`) and the third is `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree`; the wording does not let an executor reproduce the grouping. This is the draft review's RC1 and it stands | `draft :325–328`; live JSON grouping 101/86/86/86; `rv-draft` RC1 |
| D2 | **Minor** | "88 unique missing targets" is only true for **resolved** paths (`srcdir + target`): the same 359 findings carry just 22 distinct target strings. My recomputation gives exactly 88 resolved paths, so the number reproduces once its scope is stated; as written it invites a 22-vs-88 dispute. This is part of the draft review's RC1 second half | `draft :328–329`; live JSON: 22 distinct `target`, 88 distinct resolved paths |
| D3 | **Minor** | The draft calls the path-audit recheck's two items "O1 broken-only proof; O2 mention-count arithmetic". The review labels them "1." and "2." and uses no O-numbers; the substance is right, the labels are the draft's own shorthand presented as the review's | `draft :42–45`; `review-p6-c1-checker-path-audit-fix2-recheck-s24.md:7–8` |

**D4 — correction to the draft's review, not to the draft.** `rv-draft` RC2 says the approved
verification report "records 337 files, not 2,331". It does not: `rv-verify :5` reads "2,192 → 2,331
scanned Markdown files; both have 890 links, OK=531, WARN=0, FAIL=359", and
`work-p6-c1-current-checker-state-verify-s24.md:14` prints "Scanned 2331 Markdown files, 890 relative
link(s)." The string `337` occurs in none of the four related files. The draft's row 1 is therefore
accurately attributed; only row 2 (D2/K17) lacks a retained artifact, which is a fair narrower
target for RC2.

No defect changes the plan's scope, its move steps, its gate position or its safety rules. Both open
required changes are wording/precision items, and one of them rests on a misreading.

## 3. Detail

### 3.1 Scope and pre-state

The scope line in the draft is a faithful copy of `exec :149–153` (owner "Docs archivist (Dev A)",
`docs/README.md` plus four `git mv` leaf moves, verification command, no dependencies), and the
"must not edit" list matches the ownership rule at `exec :147` and the C1-adjacent chunks. The §2
table's eight rows all hold live: exactly four tracked files under `docs/history/`, both destination
paths absent, `docs/` clean in worktree, index and index-vs-HEAD, the frozen release directory
present and clean (9 tracked files, no modified path), root `README.md` with no relative target, and
`status.md` dirty from unrelated work.

### 3.2 Source identity and the six-link README

The §2.1 table is exact in every column: 67/77/1162/89 lines, the four full SHA-256 values and the
four index blob IDs match `wc -l`, `sha256sum` and `git ls-files -s` character for character. The
Step 6 README body is byte-identical to `inv2 :249–266`, contains exactly six relative links (four
destinations plus `../plans/phase-plan.md` and `../status.md`), and links neither `AGENTS.md` nor
`GEMINI.md`.

### 3.3 Checker baseline (reproduced live today)

A single read-only strict run at 15:30Z returned:

> Scanned 3253 Markdown files, 890 relative link(s).
> OK=531  WARN=0  FAIL=359

exit 2, with the 359 failures grouping as 101 in `plans/`, 86 in `phase5-results/source-snapshot-s24/
tree`, 86 in `phase5-results/source-snapshot-final-s24/tree` and 86 in the nested
`…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/` layer, and with exactly 88
distinct resolved targets (21 root-level `.cao-tasks/…` paths, 63 snapshot variants, 4 occurrences of
the `phase3-wheel极matrix.md` typo). The stable quantities in both §5.1 rows are therefore still live
eight hours later; only the scanned-file count grows with concurrent writes (2,331 → 2,338 → 3,253),
which the draft itself warns about.

### 3.4 Expected delta and acceptance

The +6 targets / +6 OK / 0 WARN / 359 FAIL / exit 2 expectation follows arithmetically from adding
six resolved links, and the "no new live findings, no findings under `docs/`" acceptance matches the
identity-diff helper the draft ships. The strict global gate is genuinely blocked (`exec §8.6` wants
exit 0 with `FAIL=0 WARN=0`; the tree is at 359), so the draft's refusal to claim `missing=0` is
correct rather than evasive.

## 4. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git hash-object`, `git rev-parse`, `git log`,
`git ls-files`, `git status`, `git diff --cached`, `find`, `ls`, `grep`, `sed`, `nl`, `diff`,
`uname`, `/etc/os-release`, the repo's own read-only `scripts/check_relative_links.py` (one run, JSON
and stdout under `/tmp/opencode`) and `python3` over that JSON. Caveats: (a) the worktree is shared
and `status.md` is the only tracked modification; (b) scanned-file counts drift minute to minute, so
K17 is marked capture-bound rather than wrong; (c) the draft review's RC2 premise is contradicted by
the approved verification report and artifact, both quoted above.
