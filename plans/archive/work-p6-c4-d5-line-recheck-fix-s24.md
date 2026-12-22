# P6 C4 — D5 line recheck, fix (session 24)

**Mode:** READ-ONLY. No source file, evidence file, `plans/phase-plan.md`, or Git state was modified;
no `git add`/`commit`/`push`/`tag`; no benchmark, no network. The only write is this report.
**Branch:** `phase5-parity` @ `64fae9b`. **Captured:** 2026-12-17T08:03–08:04Z (all commands below run
in this window; `date -u` at report time: `2026-12-17T08:04:37Z`).
**Result: verification COMPLETE. The prep is accurate on all four D5 lines; drift = 0; no blocker is
valid.** The previous submission
(`plans/work-p6-c4-d5-line-recheck-s24.md`) reported two blockers that do not exist: (a) a combined
path `ops-docs/phase-plan` was never a real file and was never needed — the task named two separate
files; (b) file size is not a read limit, because every needed fact is on four single lines that were
read with `sed`/`grep`. This fix performs the requested line-by-line comparison.

---

## 0. What the review required, and how it is answered

| Review requirement (`plans/review-p6-c4-d5-line-recheck-s24.md`) | Answer |
|---|---|
| 1. Read `plans/phase6-ops-docs.md`, `plans/phase-plan.md`, `plans/phase6-c4-prep-s23.md`; no combined-path blocker | §2: all three read with targeted commands; no such path is claimed anywhere below |
| 2. Verbatim comparison of all four whole-word `D5` occurrences + governing addendum policy | §3 (four lines, full text), §4 (counts), §5 (policy L101/L126) |
| 3. Keep historical vs post-insertion coordinates; show actual commands/exits; size is not a blocker | §6 (coordinate map, simulation), §2 (exit codes), §0 (blockers withdrawn) |

---

## 1. Sources and sizes (why targeted reads are sufficient)

```
$ wc -l plans/phase-plan.md plans/phase6-ops-docs.md plans/phase6-c4-prep-s23.md
  185 plans/phase-plan.md
  252 plans/phase6-ops-docs.md
  410 plans/phase6-c4-prep-s23.md
  847 total                                                # exit 0
```

All three files exist and are readable. The D5 verification needs four lines of `phase-plan.md`,
two lines of `phase6-ops-docs.md`, and §1.2/§1.3 of the prep — all read with `grep`/`sed`/Python
offsets. **No read was skipped for size.**

| file | sha256 (capture) | mtime (UTC) | git state |
|---|---|---|---|
| `plans/phase-plan.md` | `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b` | 2026-12-16 12:27:45 | tracked (`git ls-files --error-unmatch` rc 0), clean vs HEAD |
| `plans/phase6-ops-docs.md` | `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630` | 2026-12-16 12:27:45 | tracked (rc 0), clean vs HEAD |
| `plans/phase6-c4-prep-s23.md` | `2682c9694a13b1ec8b9b9df1913a51c03850991ba0cebabc6ff4c070f8528e94` | 2026-12-17 03:52:26 | untracked (`??`), prep artifact |

`git status --short` for these three paths returns only `?? plans/phase6-c4-prep-s23.md`;
`git diff --numstat` for them is empty. So `phase-plan.md` has not changed since the prep was
written (its mtime precedes the prep's 03:52:26 by ~15 h).

---

## 2. Exact commands and exit statuses

All run from `/home/node/work/memdio`.

| # | command | exit | output |
|---|---|---|---|
| 1 | `grep -nw 'D5' plans/phase-plan.md` | **0** | exactly 4 lines: 55, 63, 75, 86 |
| 2 | `grep -n 'D5' plans/phase-plan.md` | **0** | 6 lines: adds 64, 87 (`MD5 recapture`) |
| 3 | `grep -c 'READY, NOT DELETED' plans/phase-plan.md` | **0** | `1` |
| 4 | `sed -n '55p;63p;75p;86p' plans/phase-plan.md` | **0** | the four lines, §3 |
| 5 | `grep -n 'D5 supersession' plans/phase-plan.md` | **1** | no output → addendum not yet inserted (expected: C4 is pre-execution) |
| 6 | `sed -n '101p;126p' plans/phase6-ops-docs.md` | **0** | both policy lines, §5 |
| 7 | `sed -n '159p' status.md` | **0** | D5 supervisor record, §7 |
| 8 | `sed -n '44,47p' decisions.md` | **0** | D-006 heading + move-not-delete body, §7 |
| 9 | `python3 -c "import os;[print(f,os.path.lexists(f)) for f in (...)]"` | **0** | five `False` values, §7 |
| 10 | `find . -name 'd5-deletion-readiness-20261211.md' -not -path './.git/*'` | **0** | 0 lines (absent) |
| 11 | `sha256sum plans/phase-plan.md plans/phase6-ops-docs.md plans/phase6-c4-prep-s23.md` | **0** | §1 |
| 12 | `grep -n '^## What is actually done\|^## Blocked on explicit user authorization\|^## Phase 0 exit criteria\|^# Phase 1' plans/phase-plan.md` | **0** | 40, 59, 73, 79 |
| 13 | `sed -n '57,59p' plans/phase-plan.md` | **0** | L57 table row, L58 blank, L59 `## Blocked …` |
| 14 | Python insertion simulation (§6.2) | **0** | `pre [55, 63, 75, 86]` → `sim [55, 77, 89, 100]` |

Command 5's exit **1** is the expected "no match", not a failure of the check: it proves the
supersession block has not been inserted, so the four historical lines are still in their original
positions.

---

## 3. The four whole-word `D5` lines — verbatim vs the prep

Full lines as they exist on disk (not truncated). `cat -A` on the same lines shows `$` at end
(no CRLF) and no trailing spaces; em dash is UTF-8 `E2 80 94`, arrow `E2 86 92`.

**L55** (row of the "What is actually done" table):
```
| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; `rm` commands prepared; review APPROVED | `d5-deletion-readiness-20261211.md` |
```
**L63** (row 1 of "Blocked on explicit user authorization"):
```
| 1 | **D5** — delete 3 byte-identical root duplicates: `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` | destructive, local | none | task-dir copies stay; irreversible → user-only |
```
**L75** (Phase 0 exit criterion):
```
E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. **Not met today.**
```
**L86** (Phase 1 work-order step 1):
```
1. D5 deletion (user-authorized) and D4 commit.
```

Comparison with `plans/phase6-c4-prep-s23.md` §1.2 (its lines 49–52):

| coord | prep classification | live match | note |
|---|---|---|---|
| L55 | assertion (the only `READY, NOT DELETED`) | **verbatim identical** | prep's only full-quote row |
| L63 | pending-action row (stale: action done) | **verbatim identical** | names the same three files |
| L75 | conditional / exit criterion, no D5-status assertion | **verbatim identical** | prep truncates the middle with `…`; full line matches |
| L86 | work-order step (historical plan text) | **verbatim identical** | — |

Prep §1.2 is therefore **accurate on text and coordinates**; the review's quoted excerpts match the
live file exactly, including the three-file list on L63 and the `**Not met today.**` on L75.

---

## 4. Occurrence counts (whole-word vs substring)

| pattern | count | lines | matches prep? |
|---|---|---|---|
| `grep -c 'READY, NOT DELETED'` | 1 | 55 | yes (§1.2: "the only") |
| `grep -nw 'D5'` | 4 | 55, 63, 75, 86 | yes (§1.2: 4) |
| `grep -n 'D5'` (substring) | 6 | above + 64, 87 | yes (§1.2: 6, the two `MD5 recapture` lines) |

Lines 64 and 87 are `C — Agent37 … MD5 recapture` and `C: … MD5 recapture`; they are **not** D5
statements, which is why the prep's fail-closed validator (prep §3, P5) uses the whole-word regex
`(?<![A-Za-z0-9])D5(?![A-Za-z0-9])`. Re-applying that regex independently returns exactly
`[55, 63, 75, 86]`.

---

## 5. Governing addendum policy — `plans/phase6-ops-docs.md`

**L101** (verbatim; prep §1 line 20 quotes it with `…`):
```
2. **Historical docs are never rewritten.** Append dated addenda or supersession banners — the established pattern (`postfix-SOURCE_HASHES.txt` L14 addendum; `stale-claims-sweep.md` L2 superseded banner; `final-gate-ledger-check.md` dated annotation per gate ledger item 10).
```
**L126** (verbatim):
```
6. **Phase-plan Phase 0 table superseded.** `plans/phase-plan.md` Phase 0 rows (D4 "uncommitted", D5 "READY, NOT DELETED", E5/E6 "NOT STARTED") contradict handoff §4; P11 inventory items 1–3 confirm. The phase-plan needs a dated supersession addendum, not a rewrite (it is the user's unapproved reconstruction).
```
Both are present at the cited coordinates and say what the prep claims: append a **dated
supersession**, do **not** rewrite the historical row. This is exactly the mechanism proposed in
prep §1.3, so the four lines must stay byte-identical (as they are) and the change is an insertion.

---

## 6. Line drift: historical vs post-insertion coordinates

### 6.1 Pre-insertion state (measured now)

- Four `D5` lines at 55/63/75/86 — **no drift** vs prep §1.2.
- Insertion point is real and unambiguous: L57 is the last row of the Phase 0 status table
  (`| Auth packet | … |`), L58 is blank, L59 is `## Blocked on explicit user authorization (do not start)`.
- The addendum is absent (`grep -n 'D5 supersession'` exit 1), so the file is still in its
  pre-execution state; nothing has shifted yet.

### 6.2 Post-insertion coordinates (simulated in memory, no write)

The prep's fenced block is 14 lines (prep lines 69–82). Inserting those 14 lines between L57 and
L58 (the only reading consistent with "after the table's last row, before the heading") shifts every
original line ≥58 by **+14**:

| statement | pre | post | check |
|---|---|---|---|
| L55 `READY, NOT DELETED` | 55 | **55** | before insertion point → unchanged |
| L57 `Auth packet` (last row) | 57 | **57** | unchanged |
| `## Blocked …` heading | 59 | **73** | 59 + 14 |
| L63 `D5 — delete 3 …` | 63 | **77** | 63 + 14 |
| L64 `MD5 recapture` | 64 | **78** | 64 + 14 |
| L75 `D5/D4/C resolved …` | 75 | **89** | 75 + 14 |
| L86 `1. D5 deletion …` | 86 | **100** | 86 + 14 |
| L87 `MD5 recapture` | 87 | **101** | 87 + 14 |

Independent simulation result: `pre [55, 63, 75, 86]` → `sim [55, 77, 89, 100]`, i.e. the same
shift; the heading lands on L73. This confirms the prep's statement that later D5 references shift
and must be identified by content, and it is why the prep's P5 validator matches text fragments
rather than numbers. (If implementation instead inserts after the blank L58, the shift is still +14;
the coordinate set is identical.)

---

## 7. Supporting evidence checked (all read-only)

`status.md:159` verbatim (fenced so the table below stays readable):
```
| **D5** | delete 3 duplicate root files | ✅ DONE — supervisor-verified: all 3 root files absent (`e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md`); all 3 task-dir copies intact (2197/2047/768 B) |
```

| item | live value | prep claim | verdict |
|---|---|---|---|
| `status.md:159` | the quote above (`sed -n '159p'`, exit 0) | tracked supervisor record | **accurate** |
| `decisions.md:44–47` | `## D-006 …` heading L44; body: "9 superseded root artifacts moved (not deleted) to `docs/history/artifacts-2026-12-11/`…" | supports move-not-delete, does **not** authorise deletion | **accurate** |
| three root duplicates | `e4-auth-runbook-path-consistency-review.md` False; `e6-gate-run-checklist-draft.md` False; `manifest-pending-recheck.md` False (`os.path.lexists`, exit 0) | "verified absent in this checkout" | **accurate** |
| `.cao-tasks/20261205-phase0-resume` | False | "also absent" | **accurate** |
| `d5-deletion-readiness-20261211.md` | `find` → 0 lines, exit 0 | "unavailable historical citation" | **accurate** |

Nothing in the prep is overstated: the deletion is evidenced by `status.md:159` (supervisor record)
plus the three absences, and no D5-specific `decisions.md` id is invented.

---

## 8. Verdict

| check | result |
|---|---|
| Four whole-word `D5` lines at 55/63/75/86 | **PASS** — 4/4, exact text |
| Prep §1.2 coordinates and text | **PASS** — no drift (phase-plan.md unchanged since prep; sha256 recorded) |
| Substring vs whole-word counts (6 vs 4) | **PASS** — L64/L87 are `MD5`, excluded correctly |
| Governing policy L101/L126 | **PASS** — dated addendum, no historical rewrite |
| Historical vs post-insertion coordinates | **PASS** — +14 shift; pre `[55,63,75,86]` → post `[55,77,89,100]` |
| Addendum absent (pre-execution state) | **PASS** — `grep 'D5 supersession'` exit 1 |
| Supporting evidence and absences | **PASS** — status.md:159, D-006, three files + `.cao-tasks` + pointer absent |
| Blockers | **none** — all reads used `grep`/`sed`/Python offsets on lines that exist |

**No drift and no defect was found in the prep's four-line D5 map.** C4 execution (inserting the
dated supersession block and the related execution-plan amendment) remains a separately approved
step per prep §9; it is not performed here.

---

## 9. Non-claims

- No file other than this report was written; `plans/phase-plan.md` and
  `plans/phase6-ops-docs.md` are byte-identical to their tracked HEAD state, and the prep is
  untracked and untouched.
- The post-insertion coordinates are a **simulation in memory**; no insertion was made.
- The link gate, C4 execution, and the `decisions.md` D5-id gap are outside this task and are not
  claimed resolved.
