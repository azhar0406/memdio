# P6 C2 — path/citation check of `work-p6-c2-latest-state-s26.md`

**Task:** verify that `plans/work-p6-c2-latest-state-s26.md` loads only existing cited paths, and
spot-check the load-bearing facts behind those citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, decision,
evidence, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark.
**Capture:** 2026-12-17T14:28–14:30Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`.

**Citations.** `tgt :N` = `plans/work-p6-c2-latest-state-s26.md`; `brief :N` =
`plans/phase6-c2-rulings-brief.md`.


**Fix note:** this is a revised copy of `plans/work-p6-c2-latest-check-s26.md`, produced per
`plans/review-work-p6-c2-latest-check-s26.md` (Verdict: CHANGES_REQUESTED). Three changes are applied:
(1) every absent-GEMINI/AGENTS citation formerly attributed to `brief :166` is corrected to
`brief :167` (which, with `brief :32`, actually carries the absence statement; `:166` is the
cross-ruling note that the three rulings gate only C2 and C1/C3 may proceed in parallel); the
absence claim itself is unchanged; (2) the unsupported historical-impossibility clause ('the count
cannot have been 39') is replaced by the supported statement '36 files are present, all pre-cutoff;
the stated 39-count is not reproducible from the surviving tree' — the 39-vs-36 source discrepancy
is kept; (3) the snapshot-path count is clarified to 'two root glob matches / three recursive
directory trees'. The trailing-slash glob `phase5-results/source-snapshot*/` resolves to two root
directories (`source-snapshot-s24/`, `source-snapshot-final-s24/`); three trees only when the nested
`source-snapshot-s24` inside the final snapshot is also counted. All verified facts are unchanged.
---

## 0. Bottom line

**Every path the target report cites resolves to a real file or directory — with three explained
exceptions — and every line citation falls inside its file.** The three non-resolving names are:
`GEMINI.md` and `AGENTS.md` (both absent from the tree, and the report cites them as the *subject*
of the Q1 ruling, which the brief itself records as absent at `brief :167`), and the shorthand
`rulings-brief.md` (an alias for `plans/phase6-c2-rulings-brief.md`, unambiguous in context). Two
factual defects were found, neither affecting the report's conclusion: the review census count
("39 files") does not reproduce (36 live, all older than the stated cutoff), and the decision-package
citation `status.md:1403` points two lines above the actual entry (`status.md:1405`).

| Check | Method | Result |
|---|---|---|
| 33 distinct backticked path-ish citations resolve | script: strip `:lines`, try bare and `plans/` prefix, `os.path.exists` | **PASS** — 25 resolve to real content (22 exact paths + 3 glob/directory forms); 4 are abbreviated aliases; 2 are documented-absent root files; 2 are not paths (§2) |
| Line citations in range | compare each `:N` / `:N–M` to `wc -l` of the file | **PASS** — all in range (§3) |
| `plans/review-*c2*.md` census count of 39 | `find plans -maxdepth 1 -name 'review-*c2*.md'`; mtime filter ≤ 14:08:54 | **FAIL (count)** — 36 files live, 36 of them ≤ cutoff |
| README facts: 353 lines / 13,663 B / sha `0ecf3e35…` / mtime 2026-12-16 12:27:45Z / no `UNVERIFIED` | `wc`, `stat`, `sha256sum`, `grep -c` | **VERIFIED** (0 matches) |
| `decisions.md` 206 lines, no Q1/Q2/Q5 ruling | `wc -l`; `grep -n` for GEMINI, memdio-issues, Q5, perf-table | **VERIFIED** (no matches; tail is the C12 MSRV exception) |
| `status.md:1350` = 13:26Z Q1/Q2/Q5 search | `sed -n '1350p'` | **VERIFIED** |
| Decision package logged 14:03Z at `status.md:1403` | `sed -n '1400,1410p'` | **LINE OFF BY 2** — entry is at `:1405` |
| Eight review verdicts / mtimes named in §2–§4 | `stat` + line 3 of each review | **VERIFIED** (all eight) |
| `GEMINI.md` absent; `AGENTS.md` also absent | `ls` root | **VERIFIED** (both absent; `brief :167` says so) |
| Q1/Q2 execution-plan drafts unreviewed | `ls plans` filtered by `review.*execution-plan-draft` | **VERIFIED** — only the Q2 draft's CR review exists |
| Gate red: exit 2, FAIL=359 | `plans/work-p6-c1-gate-facts-s26.md:25–26` | **VERIFIED**; the cited "13:40Z" is a recheck time from `work-p6-c1-approval-status-s26.md:25`, while the facts doc's live capture is 13:54:23Z |

---

## 1. Method

I extracted every backticked token from the target report, kept those that look like filesystem
references (contain `/` or a file extension, or are the known root docs), de-duplicated them, and
tried each as written and with a `plans/` prefix. Separately I split each citation at `:` and
compared the requested line numbers with the file's actual length, and read the cited lines to
confirm the quoted content. Finally I re-derived the report's headline numbers (README identity,
`decisions.md` length, review census, review verdicts/mtimes) from the live tree.

## 2. Path resolution (all 33 citations)

Exactly resolved by `os.path.exists` (18 unique files): `decisions.md`; `status.md` (`:1350`, `:1403`; `plans/phase6-c2-q1-execution-plan-draft-s25.md`; `plans/phase6-c2-rulings-brief.md`;
`plans/phase6-c2-q5-perf-table-options-fix-s24.md`; `plans/phase6-execution-plan.md`;
`plans/review-phase6-c2-q1-gemini-options-s24.md`; `plans/review-p6-c2-q1-final-note-s24.md`;
`plans/review-phase6-c2-q2-memdio-issues-options-fix3-s24.md`;
`plans/review-p6-c2-q2-final-note-s24.md`; `plans/review-work-p6-c2-q2-fix3-prep-fix-s24.md`;
`plans/review-phase6-c2-q2-execution-plan-draft-s24.md`;
`plans/phase6-c2-q2-execution-plan-draft-fix-s24.md`;
`plans/review-phase6-c2-q5-execution-plan-draft-fix-s26.md`; `plans/work-p6-c2-q5-state-s26.md`;
`plans/work-p6-c2-live-verify-s25.md`; `plans/work-p6-c2-live-verify-check-s26.md`; `README.md`;
plus the three glob/directory forms that match live content:
`plans/review-*c2*.md`, `phase5-results/source-snapshot*/` (two root glob matches / three recursive directory trees),
`docs/releases/phase0/*` (directory exists and is cited as frozen).

Abbreviated but resolvable (4, all `rulings-brief.md:…` in §5 and §2 cross-references): the report
uses the short name `rulings-brief.md` where §2 used the full `plans/phase6-c2-rulings-brief.md`.
The file exists; a reader resolves it from context. Not a dangling path, but a notation
inconsistency worth normalising.

Non-existent names (2), both correctly framed by the report:

- `GEMINI.md` — absent (`ls` confirms). `tgt :13` says exactly that ("`GEMINI.md` absent (no-op
  removal)"), and `brief :167` records "`GEMINI.md` and `AGENTS.md` are absent".
- `AGENTS.md` — absent, also recorded at `brief :167`. The report mentions it only as the other
  half of the Q1 Option A wording ("keep only `AGENTS.md`") quoted from the brief at `brief :45–48`.
  So the report does not claim the file exists; but a reader checking the Q1 Option A sentence
  against the tree will find the file it names missing, which is a substantive Q1 fact the report
  states only indirectly through GEMINI.

Not paths (2): `v1797482289/…345/…336` (decision IDs, citation shorthand) and
`git mv memdio-issues.md docs/history/` (a command in the brief's Option B, not a path claim;
`memdio-issues.md` and `docs/history/` both exist).

## 3. Line citations in range

| Citation | File length | Verdict |
|---|---|---|
| `brief :39–52` (Q1 options) | 170 | in range; `:45–48` is the Option A "keep ONLY `AGENTS.md`" text |
| `brief :84–98` (Q2 options) | 170 | in range |
| `brief :119–136` (Q5 options) | 170 | in range; `:136` ends the Option B banner text |
| `brief :164–170` (cross-ruling notes) | 170 | in range; `:167` is the absent-GEMINI/AGENTS note (`:166` is the gate note) |
| `plans/phase6-c2-q1-execution-plan-draft-s25.md:4,17` | 45 | in range; quoted "BLOCKED (Pending explicit user ruling)" and "NO EXPLICIT USER RULING" both verbatim |
| `plans/phase6-c2-q5-perf-table-options-fix-s24.md:11–17,217` | 367 | in range; `:217` is "Option B — UNVERIFIED banner (recommendation; pending user decision)" |
| `plans/phase6-execution-plan.md:201` | 276 | in range; `:201` is item 5, "README.md perf-table source (L18–26) … or mark the table UNVERIFIED" — the user-decision bullet the report cites |
| `plans/work-p6-c2-live-verify-check-s26.md:21–29` | 29 | in range; the DEFECT-on-Q5 text is exactly there |
| `status.md:1350` | 1,469 | in range; 13:26Z "Searched decisions.md for Q1, Q2, Q5" |
| `status.md:1403` | 1,469 | **in range but wrong line**: `:1403` is a 14:02Z C14 entry; the 14:03Z decision package is at `:1405` |

All other line references in the report (`:3`, `:21–29`, etc.) point into review file headers that
were read and match.

## 4. Fact spot-checks (headline numbers)

- **README:** 353 lines, 13,663 B, sha256
  `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`, mtime 2026-12-16
  12:27:45.368Z, `grep -c UNVERIFIED` = 0. The report's §4 facts are exact, and the "banner not
  implemented" conclusion holds. The old `work-p6-c2-live-verify-s25.md:96–112` really does claim
  the banner is "implemented correctly" at "L27–30", so the DEFECT finding the report cites is
  real.
- **`decisions.md`:** 206 lines; no line mentions GEMINI, memdio-issues, Q5 or the perf table; the
  tail is the Phase 5 C12 MSRV exception (Decision A, `v1797491336`). "No Q1/Q2/Q5 ruling" holds.
- **Review verdicts/mtimes** — all eight match the report's table:

| Review | mtime (UTC) | Verdict |
|---|---|---|
| `review-phase6-c2-q1-gemini-options-s24.md` | 07:50:26 | CHANGES_REQUESTED |
| `review-p6-c2-q1-final-note-s24.md` | 09:09:39 | APPROVED |
| `review-phase6-c2-q2-memdio-issues-options-fix3-s24.md` | 08:54:40 | APPROVED |
| `review-p6-c2-q2-final-note-s24.md` | 08:47:50 | APPROVED |
| `review-work-p6-c2-q2-fix3-prep-fix-s24.md` | 11:40:41 | APPROVED |
| `review-phase6-c2-q2-execution-plan-draft-s24.md` | 11:43:49 | CHANGES_REQUESTED |
| `review-phase6-c2-q5-execution-plan-draft-s25.md` | 13:26:00 | CHANGES_REQUESTED |
| `review-phase6-c2-q5-execution-plan-draft-fix-s26.md` | 13:51:30 | APPROVED |

  The Q2 recheck approval is `plans/review-p6-c2-q2-memdio-issues-recheck-s24.md` (08:14:30,
  APPROVED), as cited. `plans/phase6-c2-q2-execution-plan-draft-fix-s24.md` exists (24,927 B, mtime
  11:49:29.455Z — the report rounds this to 11:49:29) and its `:7` does say "Q2 remains an **open
  user decision**". No review of it exists.
- **Unreviewed drafts:** only `review-phase6-c2-q2-execution-plan-draft-s24.md` exists under the
  `review-*q2-execution-plan-draft*` pattern; there is **no** review of
  `phase6-c2-q1-execution-plan-draft-s25.md` nor of the Q2 fix draft. The report's "still
  unreviewed" statements hold.
- **Gate:** `plans/work-p6-c1-gate-facts-s26.md:25–26` gives live 13:54:23Z, 2,759 markdown files,
  890 targets, 531 OK, 0 WARN, **359 FAIL, exit 2**. The report's "exit 2, FAIL=359" is right; its
  "at 13:40Z" comes from a recheck timestamp quoted in `work-p6-c1-approval-status-s26.md:25`, not
  from the facts doc's own capture time — a small provenance imprecision, not a false claim.

## 5. Discrepancies (all minor)

1. **Census count.** `tgt :84` says "39 files at 14:08:54Z" for `plans/review-*c2*.md`. Live:
   **36** such files, and all 36 have mtime ≤ 14:08:54Z (`find … ! -newermt` returns 36). The
   supported statement is: **36 files are present, all pre-cutoff; the stated 39-count is not
   reproducible from the surviving tree**. The five
   Phase-5 items the report separates do exist with the stated verdicts/mtimes
   (`review-p5-c1-c2-rerun-fix2-s24.md` APPROVED 07:50:56,
   `review-p5-c2-snapshot-evidence-s24.md` APPROVED 06:53:24,
   `review-work-p5-c2-byte-parity-s25.md` APPROVED 13:04:23,
   `review-p5-c2-ci-cells-plan-s24.md` CHANGES_REQUESTED 07:08:47,
   `review-p5-c1-c2-rerun-s23.md` CHANGES_REQUESTED 03:54:28). The discrepancy is the count only.
   (One same-family oddity: `plans/review-p5-c1-c2-snapshot-evidence-s24.md` exists as a 0-byte
   file — not cited by the target report.)
2. **`status.md:1403`** for the decision package: actual line is **1405** (14:03Z, developer
   e026df7b). `:1403` is the 14:02Z C14 entry.
3. **`rulings-brief.md`** shorthand vs the full `plans/phase6-c2-rulings-brief.md` used elsewhere.
4. **`AGENTS.md`** absence is only implied; the brief itself records it (`brief :167`), and Q1
   Option A's "keep only `AGENTS.md`" names a file that does not exist today.

None of these changes the report's answer: C2 is BLOCKED on user rulings for Q1/Q2/Q5, the Q5 fix
plan is APPROVED as analysis only, and the banner is not implemented.

## 6. Read-only statement

No file other than this report was written; no Git mutation, no network call, no test, build or
benchmark. Path and line checks used `ls`, `find`, `stat`, `wc`, `sed`, `grep`, `sha256sum` and a
read-only Python `os.path.exists` pass; review verdicts were read at line 3 of each file.
Caveat: the worktree is shared and concurrent agents keep adding plan/review files; the counts and
mtimes here are capture-bound (14:30–14:38Z).
