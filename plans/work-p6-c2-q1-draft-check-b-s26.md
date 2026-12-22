# P6 C2 Q1 execution-plan draft — claim verification B (s26)

**Task:** verify the claims in `plans/phase6-c2-q1-execution-plan-draft-s25.md` against live files.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision, fixture or review file was edited, created, moved or deleted; no Git mutation; no test,
build or benchmark; no network. The link checker and greps were run read-only with output redirected
to `/tmp` (outside the repo).
**Capture:** 2026-12-17T14:54–14:59Z (UTC from `date -u`). **Repo:** `/home/node/work/memdio`,
branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree
differs from HEAD only by ` M status.md`.

**Citations.** `draft :N` = `plans/phase6-c2-q1-execution-plan-draft-s25.md`; `fix :N` =
`plans/phase6-c2-q1-gemini-options-fix-s24.md`; `note :N` = `plans/work-p6-c2-q1-final-note-s24.md`;
`plan :N` = `plans/phase6-execution-plan.md`; `map :N` = `plans/phase6-docs-merge-map.md`;
`dec :N` = `decisions.md`.

---

## 0. Bottom line

**Of the draft's ten checkable factual claims, four hold live, one is partially right (an APPROVED
review is cited under the note's path), two are stale capture values presented as current, and three
are materially wrong (misattributed count, inverted option nomenclature, overstated readiness).** The draft (2,996 B, 45 lines, sha256
`032f27433ed461dd68e897270012b431d9260eae6430b116e135a5559921f4d4`, untracked, no commits, no
reviews) is a planning draft whose core direction — Q1 is blocked on a user ruling and `GEMINI.md` is
absent — is correct. Its counts and its "ready for deployment" conclusion are not.

| Claim | Verdict | Live fact |
|---|---|---|
| `GEMINI.md` absent (`draft :7`) | **VERIFIED** | `ls` → No such file or directory; `.gitignore:200` ignores `GEMINI.md` |
| "16 planned references … as tracked in the Q1 options plan" (`draft :8`) | **WRONG** | 16 is the merge-map/execution-plan planned target (`map :47`, `plan :197`), not a current count; the options plan lists ref counts as "(check for GEMINI refs)" TBD; live tracked mentions are 695 lines across 91 paths (was 64/15 at 07:55:30Z) |
| "prose mentions and not Markdown links" (`draft :8`) | **VERIFIED** | 0 of 695 tracked GEMINI lines contain `](`; the three Q1 plan/note documents contain 0 Markdown links |
| "Current strict-link check shows FAIL=344 overall" (`draft :9`) | **STALE** | 344 is the 2026-12-17T07:52Z capture (`note :84`); live 14:55Z: Scanned 3084 files, 890 links, `OK=531 WARN=0 FAIL=359`, exit 2 |
| "Q1 itself has zero target links … does not contribute to the failure" (`draft :9`) | **VERIFIED** | No `phase6-c2-q1*` path appears anywhere in the checker's 106 KB failure report |
| "Inventory: 64 lines / 15 paths (1 config, 27 active, 36 dated)" (`draft :10`) | **STALE** | That is the 07:55:30Z `git grep` capture (`fix :28,:74`); live re-run gives 695 lines / 91 paths |
| "Based on the approved final note (`plans/review-p6-c2-q1-final-note-s24.md`)" (`draft :13`) | **PARTIAL** | That path is the **review** of the note — APPROVED at `review…:3` (1,452 B, 09:09:39Z); the note itself is `plans/work-p6-c2-q1-final-note-s24.md` |
| "NO EXPLICIT USER RULING" (`draft :17`) | **VERIFIED** | `decisions.md` has 0 matches for `GEMINI`/`Q1`; note `:10,:79`; `status.md` entries at capture say "none found, matching PENDING" and "Q1 no-ruling/BLOCKED" |
| Option A "soft" / Option B "hard" + `.gitignore` changes under B (`draft :15–16`) | **WRONG** | Plan language: A = strict single-pointer / keep absent (no-op) and B = create a banner pointer (lenient); no `.gitignore` edit is required by either option (`fix :18–21,:48,:143`) |
| "ready for deployment once a formal user ruling … is obtained" (`draft :45`) | **WRONG** | C2's own verification requires `check_relative_links.py` → `missing=0` (`plan :158`), live red at 359 fails; D-003 forbids source changes/commits until lifted (`dec :26–30`); the draft itself is untracked and its status line says BLOCKED |

**Defect count:** 5 material (D1, D2, D3, D4, D5) and 2 minor (D6, D7) — §2.

## 1. The draft under test

| Property | Value |
|---|---|
| Path | `plans/phase6-c2-q1-execution-plan-draft-s25.md` |
| Size / lines | 2,996 B / 45 lines |
| SHA-256 | `032f27433ed461dd68e897270012b431d9260eae6430b116e135a5559921f4d4` |
| Git | **untracked** (`??`); `git log --` → 0 commits |
| Reviews | none (`grep -l` for the path across `plans/review-*.md` → no matches) |
| Stated status | `BLOCKED` (Pending explicit user ruling) (`draft :4`) |

## 2. Defects

| # | Severity | Defect | Evidence |
|---|---|---|---|
| D1 | **Major** | "Current strict-link check shows FAIL=344" presents a 07:52Z capture as current; live is FAIL=359 (890 links, OK=531, WARN=0, exit 2) | `draft :9`; `note :84`; live checker run |
| D2 | **Major** | "64 lines / 15 paths" tracked inventory is stale and presented as current; the same command now returns 695 lines / 91 paths, because plan documents were committed after the 07:55Z capture | `draft :10`; `fix :28,:74`; live `git grep` |
| D3 | **Major** | "16 planned references … as tracked in the Q1 options plan" misattributes the figure and treats a proposal-time estimate as a current project count | `draft :8`; `map :47`; `plan :197`; `fix :85`; `phase6-c2-q1-gemini-options-s24.md:35–43` |
| D4 | **Major** | Option nomenclature inverted: A is called "soft" retirement and B "hard" retirement with `.gitignore` policy changes, while the approved plan calls A the **strict** single-pointer/absent option and B a **banner pointer**, and requires no ignore-rule edit for either | `draft :15–16`; `note :19–20`; `fix :18–21,:48,:143` |
| D5 | **Major** | "Ready for deployment once a formal user ruling is obtained" omits the other live gates: C2's verification (`check_relative_links.py` → `missing=0`) is red, and D-003 still forbids source changes and commits | `draft :45`; `plan :158`; `dec :26–30`; live checker |
| D6 | Minor | Cites `plans/review-p6-c2-q1-final-note-s24.md` (the review, APPROVED) as if it were the final note; the note is `plans/work-p6-c2-q1-final-note-s24.md` | `draft :13`; `review…:3`; note path |
| D7 | Minor | Phase 1 step 3 ("verify current working tree matches the 64-line inventory", `draft :25`) is unexecutable as written because of D2 | `draft :25`; live count 695/91 |

The draft's own status (`BLOCKED`, `draft :4`) is consistent with the record; the conclusion's
"ready for deployment" phrasing is what D5 targets.

## 3. Claim-by-claim detail

### 3.1 `GEMINI.md` absent — VERIFIED

`ls -la GEMINI.md` → *No such file or directory*. `.gitignore:200` is the literal line `GEMINI.md`,
so the path is ignored as well as absent; `fix :14` records both `GEMINI.md` and `AGENTS.md` absent,
untracked and ignored at the 2026-12-17 inspection. `AGENTS.md` is likewise absent (not claimed by
the draft). The `find` sweep also lists five snapshot paths (three distinct files, one nested twice)
under `phase5-results/…/tree/` that mention GEMINI; the tracked query excludes `phase5-results/**`.

### 3.2 The "16 planned references" and the live inventory — WRONG / STALE

- `map :47` says, for option A, "update **16** refs in: `plans/phase6-docs-consolidation-plan.md`
  L31, L101, L121–L123; re-grep `GEMINI` after delete"; `plan :197` repeats "update **16** `GEMINI`
  refs". The 16 is a **planned** edit count from the proposal, not a measurement of the project.
- `fix :85` states the consolidation plan "describes **16 planned references** at the time of its
  proposal; current tracked query has 64 matching line[s]".
- The Q1 options documents themselves do not track 16: `phase6-c2-q1-gemini-options-s24.md:35–43`
  lists ref counts as "(check for GEMINI refs)" / TBD.
- Live tracked query at 14:55Z, verbatim `git grep -n 'GEMINI' -- ':!phase5-results/**'` →
  **695 lines / 91 paths** (`exit 0`). The 64/15 figure in `fix :28` and `note :36` was captured at
  2026-12-17T07:55:30Z, before the s24 plan set was committed in `dfdef82` (08:28:07Z), which added
  dozens of tracked `plans/` documents that discuss GEMINI. The classification 1 config + 27
  active/current-planning + 36 dated/history lines (`fix :74`) sums to 64 and is internally
  consistent at that capture, but it is not a current count.

### 3.3 Prose, not Markdown links — VERIFIED

Of the 695 live GEMINI-matching lines, **0** contain a Markdown link `](`. The three Q1 plan/note
documents contain **0** Markdown links each (`grep -o ']([^)]*)' | wc -l` = 0 for
`phase6-c2-q1-gemini-options-s24.md`, `…-options-fix-s24.md`, `work-p6-c2-q1-final-note-s24.md`).

### 3.4 The strict-link checker — STALE

Live command: `python3 scripts/check_relative_links.py --root . --strict --json /tmp/links.json`
(read-only; JSON written outside the repo):

> `Scanned 3084 Markdown files, 890 relative link(s).`
> `OK=531  WARN=0  FAIL=359`
> exit 2

The draft's 344 is the 2026-12-17T07:52Z run quoted at `note :84` (`OK=528 WARN=0 FAIL=344`, exit
2); `fix :221` labels that run a time-bound capture. `WARN=0`, so the `--strict` flag does not change
the FAIL count, and the C2 verification command (`plan :158`, `missing=0`) is red today.

### 3.5 "Q1 has zero target links" — VERIFIED

Both the checker's stdout (106,238 B) and its JSON (88,215 B, `"fail": 359`) contain **0** entries
whose path is a `phase6-c2-q1*` document; the Q1 documents define no Markdown link targets, so Q1
adds no FAIL. The repository-wide gate is nevertheless red (359 fails), exactly as the draft says.

### 3.6 "Approved final note" citation — PARTIAL

`plans/review-p6-c2-q1-final-note-s24.md` (1,452 B, 09:09:39Z) is the review of the note and is
**APPROVED** at `:3`; the note it approves is `plans/work-p6-c2-q1-final-note-s24.md` (13,105 B,
08:36:32Z). The draft's substance (recommendation only, no ruling) matches the note (`:4,:9–10`);
only the path label is wrong.

### 3.7 No user ruling — VERIFIED

`grep -n 'GEMINI\|Q1' decisions.md` → no matches. `note :10` says "Decision state: OPEN / BLOCKED";
`note :79` says "No user choice is recorded"; and the capture-time `status.md` entries say
"none found, matching PENDING" and "Q1 no-ruling/BLOCKED" (14:13Z developer entry). The draft's
"NO EXPLICIT USER RULING" is correct.

### 3.8 Option nomenclature — WRONG

`note :19–20` defines **A — strict single-pointer / absent GEMINI** ("Keep `GEMINI.md` absent;
record it as absent/already retired. No pointer-file operation") and **B — banner pointer**
("prepend a redirect banner"). `fix :18` says no pointer-file operation is needed for A, and
`fix :21,:48,:143` say `.gitignore` needs no edit under either option and that removing/changing an
ignore rule is a separate policy action. The draft instead calls A "soft", B "hard", and attaches
potential `.gitignore` policy changes to B.

### 3.9 Readiness — WRONG as stated

C2's verification line is `python3 scripts/check_relative_links.py` → `missing=0` (`plan :158`);
live FAIL=359. The D-003 hold still says "No source-code changes, no remote access, no benchmarks,
no commits" (`dec :26–30`), and C2 also needs the per-action authorizations the hold names. A user
Q1 ruling alone does not make the chunk deployable.

## 4. What the draft gets right

- Direction: Q1 is a user-gated, blocked decision; the recommendation is not a ruling (`draft :4,:17`).
- `GEMINI.md` is absent and no pointer operation is available on it (`draft :7`; `fix :18`).
- References are prose, not link targets; Q1 contributes zero link failures (`draft :8–9`).
- The three-part sequence (pre-execution capture, conditional execution, post-execution integrity +
  link delta) covers most of the note's required-work items — decision record, owner assignment,
  inventory refresh, content/hash verification, stop conditions (`note :66–88`) — though the note
  also requires an explicit accepted owner per path and content/hash comparison beyond `git status`,
  which the draft only partly reflects.

## 5. Read-only statement

No file other than this report was written inside the repo; no Git mutation, no network call, no
test, build or benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git log`, `git status`,
`git grep`, `grep`, `sed`, `nl`, `ls` and `date -u`; the link checker wrote its JSON to `/tmp`, outside
the repository. Caveats: (a) the worktree is shared and `status.md` is actively appended, so its
capture-time line numbers move — the cited status entries are quoted by content; (b) the tracked
GEMINI count depends on which plan documents are committed, so any future run must record the
tracked set and UTC timestamp; (c) the link checker result is capture-bound at 14:55Z.
