# P5-C15-APPROVAL-STATUS-S26 — Criterion 15 approval status and latest review verdicts (revised / fix)

**Task:** Record criterion 15 approval status and latest review verdicts with citations.

**Fix note:** this is a revised copy of `plans/work-p5-c15-approval-status-s26.md`, produced per
`plans/review-work-p5-c15-approval-status-s26.md` (Verdict: CHANGES_REQUESTED). Its single required
change is applied: the §3 prose tally is corrected from "**4 APPROVED** and **6 CHANGES_REQUESTED**"
to "**3 APPROVED** and **7 CHANGES_REQUESTED**", matching the report's own §3 table (3 APPROVED rows,
7 CHANGES_REQUESTED rows) and the 10 pre-capture reviews enumerated live by the review. **All other
verified facts are unchanged** and were re-checked read-only at 2026-12-17T17:12Z UTC (HEAD
`e1b9066`): the 3 APPROVED reviews are `review-p5-c9101115-audit-s23.md` (04:00:57),
`review-p5-c10-c11-c15-verify-fix-s24.md` (07:44:44) and
`review-work-p5-c9-c10-c15-status-fix-s24.md` (09:53:59); the other 7 rows are CHANGES_REQUESTED.
At fix time the tracked changes were ` M memdio-issues.md` and ` M status.md`, neither made by this
task (concurrent agent / pre-existing).

**Mode:** READ-ONLY. Only this revised report file was written. No source, test, evidence, review,
plan, index, decision or fixture file was edited; no Git mutation; no test, build, benchmark or
network call. Reads used `cat`, `nl`, `sed`, `grep`, `head`, `ls`, `stat`, `wc`, `sha256sum`, `git status`,
`git log`, `git ls-files`.
**Capture:** 2026-12-17T14:17–14:19Z UTC · worktree `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). The only tracked
working-tree change at original capture was the pre-existing ` M status.md`. Untracked `plans/*-s26*.md` files are
concurrent session output. All facts are point-in-time observations.

---

## 0. Bottom line

**Criterion 15 is `PASS (local)` and APPROVED at the criterion level** by the s23 evidence audit
(`plans/review-p5-c9101115-audit-s23.md:3-9`, restated APPROVED
`plans/review-work-p5-c9-c10-c15-status-fix-s24.md:3`). Its evidence file is tracked, clean and
complete (2,342 B, header with commands/versions/host/UTC and both exit records), and it is a
bound approval (`plans/work-p5-report-draft-s26.md:61,71-72`;
`plans/work-p5-evidence-map-s26.md:56`).

The **latest reviews are all CHANGES_REQUESTED**, but they concern later *status/verification
reports*, not the criterion evidence itself; the latest supporting reports (the s26 fixes) are
**unreviewed**. The INDEX row and the exit table still call the header incomplete — **that is
stale**: the header is complete (G7 in `plans/work-p5-exit-table-s26.md:81,224`).

| Question | Answer | Citation |
|---|---|---|
| Criterion 15 text | "**Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no \"approximate parity\" wording. **Local-only.**" | `plans/phase5-exit-criteria.md:19` |
| Criterion status | **PASS (local)** | `plans/work-p5-exit-table-s26.md:81`; `plans/work-p5-report-draft-s26.md:61` |
| Evidence approval | **APPROVED** — `review-p5-c9101115-audit-s23.md` (04:00Z) names the file and re-ran reads; restated `review-work-p5-c9-c10-c15-status-fix-s24.md` (09:53Z APPROVED) | `plans/review-p5-c9101115-audit-s23.md:3-9`; `plans/work-p5-evidence-map-s26.md:56` |
| Latest review verdict | **CHANGES_REQUESTED** — `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` (14:06:43Z), C15 set check must be error-aware | `plans/review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md:3-11` |
| Latest APPROVED review | `review-p5-c9101115-audit-s23.md` (04:00Z) / `review-p5-c10-c11-c15-verify-fix-s24.md` (07:44Z) / `review-work-p5-c9-c10-c15-status-fix-s24.md` (09:53Z) | §3 |
| Latest s26 fix reports | `work-p5-c10-c15-verify-fix-s26.md` (14:00Z) and `work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` (14:10Z) address every required change; **unreviewed** | §3, §4 |
| User decision | None open — C15 is local-only; no decision or exception is needed to accept the local PASS | `plans/phase5-exit-criteria.md:19`; `plans/work-p5-gate-decision-needs-s26.md` |

---

## 1. Evidence of record (live measurement 14:18Z)

`phase5-results/c15-parity-doc-set-equality.txt` is the **only** C15 evidence file on disk
(`ls phase5-results/*c15*` returns just this one; no `-final-s24`, s25 or s26 variant).

| Field | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size / lines | **2,342 B** / **41 lines** |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git state | **tracked and clean** (`git status --porcelain` empty); committed in `dfdef82` (2026-12-17T08:28:07Z); file mtime 2026-12-16T18:45:20Z |
| Command 1 (L1–20) | Python set comparison via `.venv/bin/python -c`: `listed` (all `tests/test_*.py` in `PARITY.md`) filtered to the parity glob vs `glob.glob('tests/test_*parity*.py')`; prints `missing`/`extra`; exits 1 on mismatch |
| Command 2 (L21–22) | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| Header (L23–25) | Tool version Python 3.11.2 (.venv), GNU grep 3.8, GNU bash 5.2.15(1); Host OS Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64; UTC `2026-12-16T18:45:12Z`; working dir stated on L1 |
| Output (L27–34) | listed parity-glob = actual on disk = `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`; `missing []`, `extra []`, `SET EQUALITY: PASS`; `Exit code 1: 0` |
| Output (L36–38) | forbidden-wording grep output `(no output — empty match set)`; `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| Verdict (L40–41) | PASS — equal in both directions; no "approximate parity" wording |
| Source pin in header | None visible in L1–25 (commands, versions, host, UTC present; no HEAD/commit/snapshot line) |

These measurements match the approved reviews and the s26 checks: 2,342 bytes/41 lines
`plans/work-p5-c15-lastline-s26.md:14-22`; header content and exit records
`plans/work-p5-c15-cmd-exit-s26.md:13-20`; file row
`plans/review-work-p5-c10-c15-status-s25.md:69-71`.

**Scope nuance:** `_parity_native.py` is a support module referenced at `PARITY.md:124`, does not
match `tests/test_*parity*.py` (leading underscore), and is not counted in the C15 set
(`plans/review-work-p5-c15-files-s26.md:10-12`). `test_codec_determinism.py` and
`test_rust_dsp_cross_language.py` appear in `PARITY.md` but not under the parity glob, so they are
not `extra` (`plans/review-p5-c10-c11-c15-verify-fix-s24.md:28-30`).

---

## 2. Approval status and nuances

1. **Criterion-level evidence approval stands.** `plans/review-p5-c9101115-audit-s23.md` verdict
   **APPROVED**: reviewed c9/c10/c11/c15 evidence files; c15 header has exact command, versions,
   Debian 12, UTC, exit 0, forbidden grep; the filename-set result reproduces
   (`:3-9`). Restated APPROVED by `plans/review-work-p5-c9-c10-c15-status-fix-s24.md:3-10`
   (s24 status fix) and treated as PASS in `plans/review-p5-c10-c11-c15-verify-fix-s24.md:22-23`.
   It is a **bound approval** in `plans/work-p5-report-draft-s26.md:71-72` and
   `plans/work-p5-evidence-map-s26.md:56,133-135`.
2. **INDEX is stale and wrong about C15.** `phase5-results/INDEX.md:25` says **PRESENT,
   INCOMPLETE HEADER**, "Untracked", "Missing tool version/host/UTC header" (also `:42,51,70,80`).
   Live facts contradict all three: the file is tracked since `dfdef82`, and L23–25 carry tool
   versions, host OS and UTC. `plans/work-p5-exit-table-s26.md:81,224` already flags this as **G7**
   ("INDEX says header incomplete — it is complete"), and `plans/work-p5-report-draft-s26.md:126`
   lists the INDEX rows among those that are wrong (C9–C11/C15 headers) and must not be used as the
   source.
3. **Provenance nuance (not a C15 command failure).** `PARITY.md` was last changed by `df4d6f9`
   (2026-12-13T01:03:19+05:30); `tests/` was last changed by `dfdef82` (2026-12-17T08:28:07Z),
   after the 2026-12-16T18:45Z evidence capture. "Inputs unchanged since evidence capture" is
   therefore false for `tests/` contents; the filename set did not change and the C15 result is
   unaffected (`plans/review-work-p5-c10-c15-status-s25.md:14-40`; `plans/work-p5-c10-c15-verify-fix-s26.md:17-19`).
4. **C15 checks were re-verified at `e1b9066`.** The s25 status review independently reproduced the
   set equality (exit 0, four names each side), both forbidden-wording greps (exit 1), and the
   evidence bytes at `e1b9066` (`plans/review-work-p5-c10-c15-status-s25.md:60-75`); the s25
   recheck review verified the 4-name set (`plans/review-work-p5-c9-c10-c11-c15-recheck-s25.md:11-13`);
   the s26 verify report and fixes re-ran the commands live (`plans/work-p5-c10-c15-verify-fix-s26.md:48-67`;
   `plans/work-p5-c15-doc-set-s26.md:1-35`; `plans/work-p5-c15-set-facts-s26.md:9-17`). The s26
   reports are unreviewed, but the commands reproduce. The report draft's "No HEAD re-execution"
   list (`plans/work-p5-report-draft-s26.md:121`) names C4–C9, not C15.
5. **Not a hard exit blocker.** C15 is among the 11 bound approvals; the open hard blockers at
   `e1b9066` are C13 and C16, with C12 unapproved (`plans/work-p5-exit-table-s26.md:55-59,79,102,116-131`).
6. **User decision:** none needed or open for C15; it is local-only and no gate-decision item
   attaches to it (`plans/work-p5-gate-decision-needs-s26.md:4`).

---

## 3. Latest review verdicts (C15-scoped reviews on disk: 10 files)

Live count: **10** C15/criteria-9-15-scoped review files. **3 APPROVED** and **7
CHANGES_REQUESTED**; none of the s26 C15 reports is reviewed.

| Review file | Time (UTC) | Subject | Verdict | Scope / key finding |
|---|---|---|---|---|
| `plans/review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | 14:06:43 | `work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | **CHANGES_REQUESTED** | C15: make the set check error-aware — `diff` sees only its process-substitution outputs, so exit 0 does not prove `ls`/`grep`/`xargs` succeeded (`:7-8`); prior escaping/C10/C15-raw/C11 corrections substantially addressed (`:11-13`) |
| `plans/review-work-p5-c10-c15-verify-s26.md` | 13:53:17 | `work-p5-c10-c15-verify-s26.md` | **CHANGES_REQUESTED** | 4 required: record both forbidden-wording commands separately; use the exact s25 set-equality command; correct commit attribution for "unchanged since capture"; complete command inventory (`:9-15`). Confirmed: 4-file glob, shell diff exit 0, Python PASS, greps exit 1 (`:19-21`) |
| `plans/review-work-p5-c15-files-s26.md` | 13:40:58 | `work-p5-c15-files-s26.md` | **CHANGES_REQUESTED** | 2 required: "Files Verified" size table wrong on 6 of 7 files; wrong line citation for `_parity_native.py` (`:14-28`). Note: headline "5/5 claimed files exist" correct (`:30-32`) |
| `plans/review-work-p5-c9-c10-c11-c15-recheck-s25.md` | 13:09:18 | `work-p5-c9-c10-c11-c15-recheck-s25.md` | **CHANGES_REQUESTED** | 3 required: executable commands/exit convention; correct C15 cited command/output (line:filename records, duplicate handling); correct C11 status rationale (`:5-13`) |
| `plans/review-work-p5-c10-c15-status-s25.md` | 12:54:59 | `work-p5-c10-c15-status-s25.md` | **CHANGES_REQUESTED** | 1 required (RC-1): correct `PARITY.md` provenance and narrow the unchanged-since-capture claim (`:12-40`). Independently reproduced C15 checks; "PASS (local) for C15 remains correct" (`:60-75`) |
| `plans/review-work-p5-c9-c10-c15-status-fix-s24.md` | 09:53:59 | `work-p5-c9-c10-c15-status-fix-s24.md` | **APPROVED** | All three required corrections addressed; C15 yields four matching paths and no forbidden wording (`:3-11`) |
| `plans/review-work-p5-c9-c10-c15-status-s24.md` | 09:45:45 | `work-p5-c9-c10-c15-status-s24.md` | **CHANGES_REQUESTED** | Recorded exits/read-only checks reproduce, but report has incorrect claims (`:1-3`) |
| `plans/review-p5-c10-c11-c15-verify-fix-s24.md` | 07:44:44 | `work-p5-c10-c11-c15-verify-fix-s24.md` | **APPROVED** | C11 conditionally PASS; **C10 and C15 PASS**; C15 set equality re-run `missing [] extra []`, 4 files, forbidden grep exit 1 (`:3-30`) |
| `plans/review-p5-c10-c11-c15-verify-s23.md` | 04:11:50 | `work-p5-c10-c11-c15-verify-s23.md` | **CHANGES_REQUESTED** | Grep and filename-set results reproduce, but report overstates criteria (`:1-3`) |
| `plans/review-p5-c9101115-audit-s23.md` | 04:00:57 | `work-p5-c9101115-audit-s23.md` and the c9/c10/c11/c15 evidence files | **APPROVED** | The **criterion-15 evidence approval**: names `c15-parity-doc-set-equality.txt`, verifies header and set result (`:3-9`) |

**Latest required changes** are therefore only on the *reporting chain*: an error-aware C15 set
check (`review ... recheck-fix-s25:7-8`) and, before that, the four `work-p5-c10-c15-verify-s26`
report defects (`review-work-p5-c10-c15-verify-s26.md:9-15`). Both are addressed in s26 fix
reports that remain unreviewed.

---

## 4. Latest C15 reports and their review state

| Report | Time (UTC) | State | Key content / gap |
|---|---|---|---|
| `plans/work-p5-c10-c15-verify-s26.md` | 13:02? (see `ls`) | Reviewed **CHANGES_REQUESTED** 13:53 | 4 required report changes (`plans/review-work-p5-c10-c15-verify-s26.md:9-15`) |
| `plans/work-p5-c15-lastline-s26.md` | 13:23:02 | **Unreviewed** | File identity 2,342 B / 41 L / sha `5d62a968…`; exit markers (`:14-22`) |
| `plans/work-p5-c15-files-s26.md` | 13:02:20? | Reviewed **CHANGES_REQUESTED** 13:40 | Wrong size table, wrong `_parity_native.py` line citation |
| `plans/work-p5-c15-doc-set-s26.md` | 13:43:43 | **Unreviewed** | Verbatim Python set-equality re-run at `e1b9066`; PASS |
| `plans/work-p5-c15-file-ls-s26.md` | 13:44:15 | **Unreviewed** | Root `PARITY.md` and parity test file listing with sizes |
| `plans/work-p5-c10-c15-verify-fix-s26.md` | 14:00:48 | **Unreviewed** | Applies all 4 required changes from the 13:53 review; re-verified live at `e1b9066`: both commands recorded, exact s25 command, commit attribution split (`PARITY.md` `df4d6f9`; `tests/` `dfdef82`), full command inventory; both criteria PASS locally (`:17-19,32-46,176-184`) |
| `plans/work-p5-c15-set-facts-s26.md` | 14:09:29 | **Unreviewed** | Live set equality: empty diff exit 0, 4 names each side; duplicate-sensitivity control; bash required (`:9-17`) |
| `plans/work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` | 14:10:24 | **Unreviewed** | Answers the 14:06 review: error-aware C15 comparison (checks `PARITY.md` readable, glob nonempty, files readable, producer statuses, empty-set check before trusting `diff`); C15 PASS with producer statuses checked (`:9-62`) |
| `plans/work-p5-c15-cmd-exit-s26.md` | 14:14:08 | **Unreviewed** | Verifies L34 `Exit code 1: 0` and L38 `Exit code 2: 1 (...)` accurate (`:13-20`) |

No `review-work-p5-c10-c15-verify-fix-s26.md`, `review-work-p5-c15-cmd-exit-s26.md`,
`review-work-p5-c15-set-facts-s26.md`, `review-work-p5-c15-file-ls-s26.md`,
`review-work-p5-c15-lastline-s26.md`, `review-work-p5-c15-doc-set-s26.md` or
`review-work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` exists at 14:19Z. The evidence-map row
(`plans/work-p5-evidence-map-s26.md:56`) still lists the 12:54/13:09 CHANGES_REQUESTED reviews as
"latest" and has not incorporated the 14:06 verdict; that is a staleness note, not a status change.

---

## 5. What remains for C15 (no user action)

1. **Review the s26 fixes:** `work-p5-c10-c15-verify-fix-s26.md` and the error-aware
   `work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` are the two pending reports responding to the
   latest required changes (`plans/review-work-p5-c10-c15-verify-s26.md:9-15`;
   `plans/review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md:7-8`). No criterion-evidence change is
   needed.
2. **Correct stale INDEX wording (G7):** `phase5-results/INDEX.md:25,42,51,70,80` still says
   untracked / incomplete header; live file is tracked and has tool version, host, UTC
   (`plans/work-p5-exit-table-s26.md:81,224`; `plans/work-p5-report-draft-s26.md:126`).
3. **No user decision** is open for C15; nothing in the gate-decision list names it.
4. **Not a hard blocker:** C15 is PASS/APPROVED and bound; the exit blockers are elsewhere
   (C13, C16, C12 sign-off).

---

## 6. Read-only statement

Only `plans/work-p5-c15-approval-status-fix-s26.md` was written (this revised copy). No source,
test, evidence, review, plan, index, decision or fixture file was modified; no Git-mutating command,
test, build, benchmark or network call was performed. The only tracked working-tree change observed
remains the pre-existing ` M status.md` (plus concurrent ` M memdio-issues.md` at fix time); neither
was made by this task. All states are point-in-time observations at 2026-12-17T14:17–14:19Z UTC
(original capture). This report records status; it approves nothing.
