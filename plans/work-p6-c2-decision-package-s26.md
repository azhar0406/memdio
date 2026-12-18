# P6 C2 — decision package: Q1 / Q2 / Q5 current state and exact user decisions (s26)

**Task:** consolidate the current state of Q1 (`GEMINI.md`), Q2 (`memdio-issues.md`) and Q5
(`README.md` performance table) and the exact user decisions needed into one package with citations.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence or fixture
file was edited, created, moved or deleted; no Git mutation; no test, build, probe, benchmark or
network call. Commands used: `ls`, `stat`, `wc`, `sha256sum`, `grep`, `sed`, `git ls-files`,
`git grep`, `git log`, `git rev-list`, `git check-ignore`, `git status`, plus one read-only run of
`python3 scripts/check_relative_links.py` (output kept in `/home/node/tmp/opencode/p6c2-links-s26.out`).
**Capture:** 2026-12-17T13:57–14:02Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md` (a live ledger that grows continuously).

**Citations.** `exec :N` = `plans/phase6-execution-plan.md`; `precheck :N` =
`plans/phase6-chunk-precheck.md`; `merge :N` = `plans/phase6-docs-merge-map.md`; `consol :N` =
`plans/phase6-docs-consolidation-plan.md`; `opt1 :N` = `plans/phase6-c2-q1-gemini-options-fix-s24.md`;
`note1 :N` = `plans/work-p6-c2-q1-final-note-s24.md`; `opt2 :N` =
`plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md`; `note2 :N` =
`plans/work-p6-c2-q2-final-note-s24.md`; `opt5 :N` = `plans/phase6-c2-q5-perf-table-options-fix-s24.md`;
`note5 :N` = `plans/work-p6-c2-q5-final-note-s24.md`; `vote :N` =
`plans/phase6-c2-vote-prep-fix-s24.md`.

**No decision is made, selected, ranked or pre-authorized here.** Recommendations quoted below are
documented *advice* from the named sources, not rulings.

---

## 0. Decision mechanics (what a "user ruling" actually is here)

- The three questions are formally listed as user decisions in `exec :197–201` (items 1, 2, 5);
  all three gate chunk C2 (`precheck :12,30,43`). C2 may edit only `GEMINI.md`,
  `memdio-issues.md`, and `README.md` **L18–26** (`exec :155–158`).
- The durable record location is `decisions.md`: currently **206 lines / 30,585 bytes**, sha256
  `e0b8fdf79d1261bdeb9d9c657deb47fca20d70d06b3de097296f2e7b2c86da42`. It contains **zero** matches
  for `Q1`, `Q2`, `Q5`, `GEMINI`, `memdio-issues`, `UNVERIFIED` or `perf-table` (case-insensitive;
  independent audit `plans/work-p6-rulings-check-s26.md` found the same). **No Q1/Q2/Q5 user ruling
  exists.**
- A work note, review approval, "selected outcome" sentence, `status.md` log entry or checked box is
  **not** a user ruling. The sources say this explicitly for Q1 (`note1 :9–12`) and Q2
  (`note2 :67–80`), and Q5's own spec says it "never decides the question" (`opt5 :11–17`).
- Each ruling needs, after the choice: (a) a dated `decisions.md` entry naming the option and scope;
  and (b) supervisor/owner supersession of the still-operative "delete-or-banner / keep-or-move /
  verify-or-banner" wording in active planning files (outside C2). C2 itself cannot write either.

---

## 1. Live state snapshot (verified at capture; source of truth for the facts)

| Item | Live value | Evidence |
|---|---|---|
| `GEMINI.md` | **absent**; untracked; ignored by `.gitignore:200`; 0 commits and 0 objects in all refs | `test -e` fails; `git ls-files` empty; `git log --all -- GEMINI.md AGENTS.md` = 0; a scan of `git rev-list --all --objects` for `GEMINI.md` / `AGENTS.md` = 0; `git check-ignore -v` |
| `AGENTS.md` (the canonical pointer in `consol :420`) | **absent**; ignored by `.gitignore:199`; 0 objects in all refs | same commands |
| Root Markdown files | **8**: `PARITY.md`, `README.md`, `backlog.md`, `decisions.md`, `memdio-issues.md`, `phase5-report.md`, `rust-ai-tooling.md`, `status.md` | `ls -1 *.md` |
| `memdio-issues.md` | **present, tracked**, 376 B, 4 lines, blob `08bcf08580bf45231c4364aa0afb3d5df7a3a207`, sha256 `dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f`; single 2026-12-11 entry with an **open** CRC-mismatch follow-up ("not a blocker; flagged for a future store-integrity check") | `stat`, `wc`, `git ls-files -s`, `sha256sum`, file lines 1–4 |
| `docs/history/memdio-issues.md` | **absent**; `docs/history/` exists (4 legacy plans) | `test -e`, `ls docs/history` |
| `README.md` | **353 lines / 13,663 bytes**, sha256 `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`; **0** `UNVERIFIED` matches | `stat`, `wc`, `sha256sum`, `grep -c` |
| README perf section | L18 `## Performance`; L19 blank; L20–21 table header; L22–26 five rows `Store memory 67ms¹`, `Retrieve memory 15ms¹`, `Word search (FTS5) <1ms¹`, `Semantic search 150ms¹`, `MCP server cold start 127ms¹`; L27 blank (**outside** L18–26); L28 single-run provenance footnote | `sed -n '18,28p' README.md` |
| `decisions.md` | 206 L / 30,585 B / `e0b8fdf7…6da42`; **no Q1/Q2/Q5/GEMINI/memdio-issues/UNVERIFIED entry** | `grep -n -iE`, `wc`, `sha256sum` |
| Repo-wide link gate | **red**: 2,787 Markdown files, 890 relative links, `OK=531 WARN=0 FAIL=359`, **exit 2** | `python3 scripts/check_relative_links.py`, capture in `/home/node/tmp/opencode/p6c2-links-s26.out` |
| Reference counts | **unstable and plan-record-dominated**: 903 `plans/` files are tracked (commit `dfdef82`), so prose mentions of `GEMINI` now total ~694 lines / 91 tracked files (mostly `plans/` records; 1 `.gitignore`, 1 `status.md`, 1 archive). The stable fact is **0 Markdown links** to `GEMINI.md`/`AGENTS.md` and **0 real links** to `memdio-issues.md` (the 8 regex hits are quoted `grep` examples inside audits, not links). The earlier point-in-time inventories were 62 lines/15 files (Q1) and 36 lines/15 files (Q2) (`vote :178`, `vote :297`); refresh before use, do not treat as decision evidence. | `git grep`, `git ls-files` |

---

## 2. Q1 — `GEMINI.md`: retire/keep-absent vs bannered legacy pointer

**Exact question** (`exec :197`; `merge :47`; `consol :420`): `GEMINI.md` keep-or-move — **strict
delete/absence → single-pointer convention**, or **banner in-place as a secondary pointer**?

**Current reality.** The file does not exist and is ignored. Option A is therefore a **policy
record**, not a deletion: `git rm` is inapplicable and must not be run (`note1 :15–16`;
`vote :158–204`).

| Option | Exact action | Requirements / blockers | Consequences |
|---|---|---|---|
| **A — strict absence / retire** (`vote :158–204`; `note1 :17–21`) | No file operation. Record the ruling that `GEMINI.md` stays absent/retired; leave `.gitignore:200` in place. | Record write outside C2; owner-authorized supersession of active "delete or banner" text (`merge :47`, `exec :85,197`, `consol :249`, `precheck :12`); no `git rm`. | 0 root-file bytes change; no link churn (0 links); on-disk agent pointers remain **zero**, so `consol :420` ("exactly one agent pointer (`AGENTS.md`)") is **not met** — `AGENTS.md` creation is a separate item (`work-p6-c2-disposition-final-table-s24.md` §3 O1); `status.md:284` remains a historical claim that includes `GEMINI.md`. |
| **B — legacy banner stub** (`vote :204–254`) | Create `GEMINI.md` containing exactly `> **NOTE — legacy pointer.** Redirect: see AGENTS.md for the canonical single-agent convention.` (merge-map string, `merge :47`). | Tracking is separate: `.gitignore:200` keeps it ignored; un-ignoring or `git add -f` is outside C2. The redirect target `AGENTS.md` is itself absent (`consol :420` two-pointer state needs operator authorization). | One ignored one-line stub that cannot ship without a tracking decision; banner points at a non-existent file; no mass ref update (0 links). |

**Recommendation status (advice only).** `consol :125` and the s24 disposition analysis recommend **A**;
`note1 :9–12` keeps A as a recommendation and records Q1 as **OPEN/BLOCKED**, with no user ruling.
The consolidation success criterion (`consol :420`) is not satisfied by either option alone without an
`AGENTS.md` decision.

**What the user must decide (Q1):** choose **A** (retire the absent stub; state whether the pointer
policy is "strict single pointer pending `AGENTS.md`") or **B** (authorize creating the banner stub
and state its tracking policy, knowing `AGENTS.md` is absent). After either choice, the ruling must be
recorded and the active instructions superseded by their owners.

---

## 3. Q2 — `memdio-issues.md`: keep at root vs move to `docs/history/`

**Exact question** (`exec :198`; `merge :48`): keep at root as a **live tracker**, or `git mv` it to
`docs/history/` as **static archival content**?

**Current reality.** 376 B, four lines, tracked; one dated session entry with an **open** CRC-mismatch
follow-up for `memdio decode 35087515`; no later entries; destination `docs/history/memdio-issues.md`
does not exist while `docs/history/` exists; **0 real Markdown links** to it.

| Option | Exact action | Requirements / blockers | Consequences |
|---|---|---|---|
| **A — keep at root** (`vote :313–327`; `note2 :12–25`) | No file operation; no C2 byte changes. | Record the ruling; supersede the active "keep-root or move" text and the stale "8 refs" instruction (`exec :51,86,157,198`; `merge :48`; `consol :36,151,250,409`). | Root stays at 8 Markdown files; CRC follow-up stays visible; no archive-grade move; D-006 unaffected (keep is allowed). |
| **B — move to `docs/history/`** (`vote :329–347`) | `git mv memdio-issues.md docs/history/` (technically executable; history preserved). | Update active location/disposition lines in the four active docs; keep a discoverability pointer for the CRC item; D-006 satisfied (move, not delete); docs/history not frozen. | Root 8 → 7; future issue-filing location must be documented or the tracker is effectively hidden; 0 links means no dead links, but prose path mentions remain historical. |

**Status of the "selected" language.** `note2 :12–14` says "Selected outcome: Option A", and
`review-p6-c2-q2-final-note-s24.md:3` approves the note — but the same note records as **blocking
outside-C2 follow-ups** "record the keep-root ruling" and "supersede the conflicting active planning
instructions" (`note2 :67–80`). The newer execution-plan fix explicitly states "**Q2 remains an open
user decision**" (`phase6-c2-q2-execution-plan-draft-fix-s24.md:7`) and the s26 path audit calls Q2
"A recommended only" (`work-p6-c2-q2-path-count-s26.md` scope). `decisions.md` contains no Q2 entry.
So the user decision is **not** recorded, and the note's "selected" wording must not be cited as one.

**What the user must decide (Q2):** confirm **A — keep at root** (and that the CRC follow-up stays the
live tracker), or **B — move to `docs/history/`** (with a discoverability pointer for the CRC item).
Either way the ruling must be recorded and the active "keep or move" instructions superseded.

---

## 4. Q5 — `README.md` performance table: verify every number vs UNVERIFIED banner

**Exact question** (`exec :201`; `opt5 :1–17`): verify each of the five values against a **≥5-repeat
median+IQR report** (and replace numbers accordingly), or mark the table **"UNVERIFIED — needs Phase 4
benchmark data"**?

**Current reality.** The table is unchanged (five single-run values, L20–26; footnote L28); there is
**no** banner (`UNVERIFIED` count 0). None of the five rows has a qualifying source in the inspected
tree: 0 exact-literal hits in `phase4-results/` (153 files), 0 store/retrieve/FTS5/cold-start
measurements, and the six Phase 4 semantic medians (1.99–67.73 ms) are a different workload/harness
(`opt5 :95–115`). The existing Phase 4 artifacts are frozen and must stay byte-for-byte.

| Option | Exact action | Requirements / blockers | Consequences |
|---|---|---|---|
| **A — verify/replace** (`opt5 :95–216`) | For each row, name a ≥5-repeat report (host, n, median, IQR, date) and replace the value inside L18–26 (A1). A2 also edits the L28 footnote — **outside C2**, needs a written scope expansion. | **Blocked today: 0/5 rows have qualifying provenance.** Needs a separately authorized benchmark task (remote hosts only — `cao-ctl mac` / `a37`; no local benchmarks); must not reuse frozen codec/semantic numbers as README provenance; D-007 bans re-introducing the withdrawn `semantic speedup >= 1.3x` claim (`decisions.md:50–60`, `opt5 :62`). | Most work; values become traceable; any untraceable row blocks the option; new runs not authorized. |
| **B — UNVERIFIED banner** (`opt5 :217–264`) | Insert the exact 4-line blockquote **plus one blank line** (5 added lines) in `README.md` **after original L19 and before original L20** (inside L18–26): `> UNVERIFIED — these are single-run development figures; no qualifying` / `> provenance (host, n, date, IQR or raw artifact) was identified in the repo` / `> for any row. Phase 4 results report median+n measurements for different` / `> operations (codec/semantic micro-benchmarks) and do not source these figures.` Keep all five values and the L28 footnote byte-identical. | User ruling required; the edit itself is in C2 once ruled. After-table/L27 placement is **outside** L18–26 and blocked absent a written scope expansion. Expected diff `5 0`, 353 → 358 lines, new hash. | Immediate, honest, executable; numbers remain unverified; no new runs; no D-007 exposure; adds no relative links (link delta 0). |

**Approved-document status.** The exact edit is approved at the spec level: `opt5 :217–264` is
**APPROVED** by `plans/review-p6-c2-q5-perf-table-fix-s24.md:3`; the s26 execution-plan draft
`plans/phase6-c2-q5-execution-plan-draft-fix-s26.md` is **APPROVED** by
`plans/review-phase6-c2-q5-execution-plan-draft-fix-s26.md:3` (D2 confirms the 4-line text verbatim).
A newer `phase6-c2-q5-execution-plan-draft-fix3-s26.md` supersedes it per its own header but has **no
review yet**; it keeps the same text/placement, which I re-checked live against `README.md:18–28`.
The earlier one-line banner variant in `vote :431–448` is **not** the approved edit; the 4-line block
in `opt5` governs.

**Recommendation status (advice only).** B now, with A as a separate later benchmark task
(`note5 :26,74`; `opt5 :217`). Q5 remains **OPEN** with no user ruling in `decisions.md`.

**What the user must decide (Q5):** choose **B — insert the approved 4-line banner** (and confirm the
L19/L20 insertion and that L28 stays untouched), or **A — hold C2's README edit and authorize a
≥5-repeat median+IQR benchmark task** that first produces five qualifying sources (A1 in-window
rewrite; A2 requires an explicit scope expansion for the footnote).

---

## 5. Exact user decision sheet (nothing selected here)

| ID | User question | Options | Prerequisite | Record to create | What it unblocks |
|---|---|---|---|---|---|
| **UD-Q1** | Disposition of `GEMINI.md` | **A** retire/keep absent (no file op; policy record) · **B** create bannered legacy stub + tracking policy | none to rule | `decisions.md` entry naming A or B; then B1 record + B2 supersession by owners | Q1 gate of C2; C2 root-doc portion |
| **UD-Q2** | Disposition of `memdio-issues.md` | **A** keep at root as live tracker · **B** `git mv` to `docs/history/` + discoverability pointer | none to rule; B needs the CRC item kept discoverable | `decisions.md` entry naming A or B; then B3 supersession | Q2 gate of C2 |
| **UD-Q3** | `README.md` perf-table sourcing | **B** approved 4-line UNVERIFIED banner (in-window) · **A** verify/replace from a new ≥5-repeat median+IQR task (A2 footnote needs scope expansion) | B: none; A: authorized benchmark task on remote hosts | `decisions.md` entry naming B or A; B4 is the ruling itself | Q5 gate; the only C2 file-content edit |

**Outside the three choices but required for C2 completion (not user votes unless noted):**
- **B1/B3 ruling records** in `decisions.md` (owner: supervisor/decision-record owner, outside C2).
- **B2/B3 active-text supersession** (`exec :51,86,157,197–198`; `consol`; `merge :47–48`;
  `precheck`; `phase6-ops-docs.md`) — governing-plan/merge-map/precheck owners, outside C2.
- **B5 link gate**: the declared C2 verification (`missing=0`) cannot pass while the repo gate is red
  (`OK=531 WARN=0 FAIL=359`, exit 2). Closing or re-scoping it needs an authorized, reviewed change
  (the APPROVED C5 contingency audit, `work-phase6-c5-contingency-audit-fix2-s24.md` §0 /
  `review-phase6-c5-contingency-audit-fix2-s24.md:3`); do not silently relax it.
- **B6 publication**: still **NOT AUTHORIZED** (`decisions.md:62`); local-only docs work.
- **`AGENTS.md` pointer gap (O1)**: Q1=A leaves zero agent pointers and `consol :420` unmet; creating/
  tracking `AGENTS.md` is separate and needs its own authorization.

---

## 6. Evidence and review status of the documents used

| Document | Status | Role in this package |
|---|---|---|
| `plans/phase6-c2-rulings-brief.md` | analysis only, "no choice made" (`:1`) | s23 framing of Q1/Q2/Q5; live facts superseded by §1 here (e.g. GEMINI absence confirmed later) |
| `plans/phase6-c2-vote-prep-fix-s24.md` | **APPROVED** (`review-phase6-c2-vote-prep-fix-s24.md:3`) | exact option texts, counts, and barriers for all three; recommendations only |
| `plans/phase6-c2-q1-gemini-options-fix-s24.md` + `plans/work-p6-c2-q1-final-note-s24.md` | options-fix corrected after `CHANGES_REQUESTED`; final note **APPROVED** (`review-p6-c2-q1-final-note-s24.md:3`) | Q1 option detail; A is advice, Q1 OPEN/BLOCKED |
| `plans/phase6-c2-q1-execution-plan-draft-s25.md` | **unreviewed**, self-declared BLOCKED (`:1–5`); its §2 calls Option B "hard retirement including explicit pointer creation/tracking", whereas the approved note defines B as the banner stub and A as strict absence | not used as authority here |
| `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` | **APPROVED** (`review-phase6-c2-q2-memdio-issues-options-fix3-s24.md:3`) | Q2 A/B detail, 0-link / CRC facts |
| `plans/work-p6-c2-q2-final-note-s24.md` | **APPROVED** (`review-p6-c2-q2-final-note-s24.md:3`) — but its "selected outcome" is not a user ruling (`:67–80`) | Q2 recommendation and blocker list |
| `plans/phase6-c2-q2-execution-plan-draft-s24.md` / `...-fix-s24.md` | original **CHANGES_REQUESTED** (`review-phase6-c2-q2-execution-plan-draft-s24.md:3`); fix **unreviewed**, says Q2 open | shows no execution authorization exists |
| `plans/phase6-c2-q5-perf-table-options-fix-s24.md` | **APPROVED** (`review-p6-c2-q5-perf-table-fix-s24.md:3`) | approved Q5 spec: 4-line banner, in-window insertion, Option A blocked 0/5 |
| `plans/phase6-c2-q5-execution-plan-draft-s25.md` / `-fix-s26.md` / `-fix3-s26.md` | s25 **CHANGES_REQUESTED**; fix-s26 **APPROVED** (`review-...-fix-s26.md:3`); fix3 newer, **unreviewed** | exact edit mechanics; all agree on the approved text/placement |
| `plans/work-p6-c2-disposition-final-table-s24.md` / `plans/phase6-c2-disposition-analysis-fix3-s24.md` | final table is advisory; the underlying disposition analysis is **CHANGES_REQUESTED** (`review-phase6-c2-disposition-analysis-fix3-s24.md:3`) | cross-check only; every fact used here was re-verified live in §1 |
| `decisions.md` | 206 L / 30,585 B / `e0b8fdf7…`, no Q1/Q2/Q5 entry | confirms no user ruling exists |

---

## 7. Read-only statement

Only `plans/work-p6-c2-decision-package-s26.md` was written. No repo file was created, modified,
moved or deleted; no Git mutation; no test, build, probe, benchmark or network access. The only
external artifact is the read-only link-checker capture in `/home/node/tmp/opencode/`. All sizes,
hashes, statuses and citations were read live at 2026-12-17T13:57–14:02Z on a shared worktree that
other sessions are writing to continuously.
