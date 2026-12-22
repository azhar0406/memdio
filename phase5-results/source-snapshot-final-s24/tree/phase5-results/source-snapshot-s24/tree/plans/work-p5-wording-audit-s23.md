# Phase 5 wording audit — overbroad / full-verification / stale claims

Date: 2026-12-16 UTC. Mode: read-only audit; only this report file was written.

Inputs audited (with line numbers as read on 2026-12-16):
- `phase5-report.md` (47 lines)
- `phase5-results/INDEX.md` (34 lines)
- `plans/phase5-exit-criteria.md` (29 lines)
- `plans/phase5-ci-evidence-plan.md` (87 lines)

Current evidence snapshot used to judge staleness: `phase5-results/` now contains
`c1-goldens-check.txt`, `c2-byte_parity-ubuntu.txt`, `c3-native-python-byte-parity.txt`,
`c8-red-leg-scratch-venv.txt`, `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`,
`c11-no-conditional-ecc-grep.txt`, `c12-rust-verification-loop.txt` (+ `c12-raw-*`),
`c14-phase4-schema-fixture.json`, `c15-parity-doc-set-equality.txt`, `local-evidence.md`,
`INDEX.md`. Still absent: `c2-byte_parity-macos.txt`, `c4`/`c5`/`c6`/`c7` cell files,
`c13-parity-ci-run.json`, `c16-divergence-review.md`. `c12` is present but not green
(clippy/machete/deny unavailable on pinned 1.79.0).

## Headline findings (overbroad or stale claims)

1. `phase5-report.md:26` and `:31` present local script steps as full acceptance
   evidence: "All 11 steps PASS" / "Criteria 1-11, 15: PASS locally (evidence in
   scripts/phase5_verify.sh output)". The plan makes `phase5-results/` files the
   evidence of record; script console output is not retained evidence, and criteria
   12/13/14/16 were outside that 11-step run.
2. `phase5-report.md:32` calls criterion 12 "CI-only on this machine". Criterion 12
   is **Local-only** (`plans/phase5-exit-criteria.md:16`), and `plans/phase5-ci-evidence-plan.md:35,81-82`
   says rust.yml has no clippy/machete/deny job, so CI cannot prove it either.
3. `phase5-report.md:34` cites `.cao-tasks/20261212-phase5/c14-report.md` as criterion-14
   evidence; that path does not exist. The acceptance evidence now exists at
   `phase5-results/c14-phase4-schema-fixture.json` (verdict PASS, four fixtures, seven
   checks each).
4. `phase5-report.md:42` says the final review found "only non-local criteria 12/13
   unproven". Criterion 12 is local-only, and the evidence index still lacks
   c2-macos, c4-c7, c13, c16 (and c12 is not green); the APPROVED status is a code
   review result, not a full exit-criteria pass.
5. `phase5-results/INDEX.md` is stale against the files now on disk: lines 11-13,
   18-21, 24-25, 30-32 still report c1/c2/c3/c8/c9/c10/c11/c15/c14 as MISSING, wrong
   command, or missing headers. It must be refreshed line-by-line (exact edits below).
6. `plans/phase5-ci-evidence-plan.md` contains plan-level stale statements that
   conflict with current repo/workflow and with the exit criteria: parity.yml as
   non-existent/dedicated `gate-red-leg` job, 90-day retention vs actual 7 days,
   `run_repeats.py aggregate` CLI invocation, and an S6/R3 exception example contrary
   to ruling A/no-exception.
7. `plans/phase5-exit-criteria.md:12` (criterion 8) says only "scratch venv without
   built wheel"; on this host the native locator scans repo `.venv` and
   `memdio-rs/target/wheels`, so a scratch venv alone still sees the built extension.
   The proof wording needs the isolation condition used by c8 evidence (scratch
   checkout/venv with no `.venv` or target wheels).

## Exact per-file:line edits

### `phase5-report.md`

- **Line 20:** `PARITY.md ... four filenames` — clarify as four parity-glob filenames
  (PARITY.md also mentions two non-parity test files; c15 output lists 6
  `tests/test_*.py` total). Replace "four filenames" with "four parity-glob filenames
  (+2 non-parity test filenames)".
- **Line 26:** replace "All 11 steps PASS: ..." with a qualified statement, e.g.
  "The 11-step local verification run passed on 2026-12-13; this is a local
  verification transcript, not the per-criterion acceptance evidence. Acceptance
  files/status are tracked in `phase5-results/INDEX.md`." Keep the individual
  command results as run results only. Also note criterion 8's expected exit is
  nonzero (red leg), not a conventional green pass.
- **Line 31:** replace "Criteria 1-11, 15: PASS locally (evidence in
  scripts/phase5_verify.sh output)." After remaining evidence lands, list the actual
  retained evidence files and split out pending items, e.g. "Criteria 1-11, 15:
  local runs PASS; retained evidence in `phase5-results/` (c1, c2-ubuntu, c3, c8,
  c9, c10, c11, c14, c15 present; c2-macos and c4-c7 pending)." Until then mark
  c4-c7/c2-macos/c11 pointer as pending, not PASS-with-evidence.
- **Line 32:** replace "so this criterion is CI-only on this machine." with
  "criterion 12 is Local-only and NOT PROVEN on this host: fmt --check and cargo test
  --locked pass; clippy, machete and deny are not installed for pinned 1.79.0;
  rust.yml has no lint job, so CI is not c12 proof either." Update only when the
  five-command loop is green.
- **Line 33:** after c13 lands, replace "NOT RUN" with run id, conclusion, 16 matrix
  legs/jobs green, and reference `phase5-results/c13-parity-ci-run.json`; until then
  keep NOT RUN / UNPROVEN.
- **Line 34:** replace "PASS substantively ... Evidence:
  `.cao-tasks/20261212-phase5/c14-report.md`." with "PASS locally per
  `phase5-results/c14-phase4-schema-fixture.json` (all four committed fixtures,
  seven checks each; no aggregate CLI subcommand; per-backend
  decode_errors_total)." Remove the non-existent `.cao-tasks` path.
- **Line 42:** replace "only non-local criteria 12/13 unproven" with an accurate
  review-vs-evidence distinction, e.g. "Final review APPROVED for implementation; it
  is not an exit-criteria pass. Open evidence items are tracked in
  `phase5-results/INDEX.md` (c12 local-only blocked pending tools/lint job; c13
  pending CI; remaining missing files c2-macos, c4-c7, c16)." After all evidence
  lands, state the remaining open item(s) explicitly.

### `phase5-results/INDEX.md`

- **Line 3:** add "Inventory snapshot is stale as of 2026-12-16 evening; refresh
  presence/status after evidence lands" (or update Date/status line once refreshed).
- **Line 5:** replace the untracked-file list with the current truth: only
  `local-evidence.md` is committed; `INDEX.md` and c1/c2-ubuntu/c3/c8/c9/c10/c11/
  c12/c14/c15 evidence files are untracked (plus c12-raw-*). Verify with
  `git ls-files` before committing.
- **Line 11 (c1):** currently MISSING -> **PRESENT** per
  `c1-goldens-check.txt` (exit 0, UTC header, command uses `uv run python`, not bare
  `python`; confirm equivalence or rerun verbatim criterion command and note it).
- **Line 12 (c2):** currently MISSING -> **PARTIAL**: `c2-byte_parity-ubuntu.txt`
  PRESENT, exit 0; `c2-byte_parity-macos.txt` still MISSING (needs macOS runner or
  recorded limitation).
- **Line 13 (c3):** currently MISSING -> **PRESENT**; exit 0, paired with c8 red leg
  (`c8-red-leg-scratch-venv.txt` now present).
- **Lines 14-17 (c4-c7):** remain **MISSING** until cell files land; then replace
  each MISSING with PRESENT and actual cell count (c4/c5/c6 16 each, c7 8) and note
  shared run/cross-reference. (See evidence-plan line 27 wording fix.)
- **Line 18 (c8):** currently MISSING -> **PRESENT**;
  `c8-red-leg-scratch-venv.txt` exit 1 (`3 passed, 8 errors`,
  NativeExtensionRequired / native import absent), paired with c3 path.
- **Line 19 (c9):** currently "PRESENT, NOT ACCEPTANCE-GRADE / wrong command /
  re-run needed" -> **PRESENT, ACCEPTANCE-GRADE**: rebuilt with exact inverted grep
  on the verbatim scope (no `tests/test_rust_dsp_cross_language.py`), header, exit 0,
  empty match set.
- **Line 20 (c10):** currently "Missing tool version/host/time header" -> update to
  **PRESENT, ACCEPTANCE-GRADE**; rebuilt file has command/version/host/UTC header,
  empty output, exit 0.
- **Line 21 (c11):** currently MISSING -> **PRESENT / PARTIAL**: command + header,
  exit 0, empty match set; required pointer to c4 files remains pending until c4
  lands (add pointer or note in c11 evidence then).
- **Line 22 (c12):** keep "PRESENT, NOT GREEN" until fmt+clippy+test+machete+deny
  all exit 0; replace with PRESENT/GREEN and per-tool split reference only after
  tools/lint job land.
- **Line 23 (c13):** keep MISSING/UNVERIFIABLE until CI record exists; then replace
  with PRESENT + run id + job-list dump path `phase5-results/c13-parity-ci-run.json`
  and CI artifact path.
- **Line 24 (c14):** currently MISSING -> **PRESENT**:
  `c14-phase4-schema-fixture.json` on disk; verified verdict PASS with seven checks
  for all four fixtures (confirm JSON content before finalizing note).
- **Line 25 (c15):** currently PRESENT with "verify it includes..." -> **PRESENT,
  ACCEPTANCE-GRADE**; file now includes both-direction set equality (`missing=[]`,
  `extra=[]`), forbidden-wording grep (exit 1 = no match), and required header.
- **Line 26 (c16):** keep MISSING until manual review evidence
  `c16-divergence-review.md` lands; then update PRESENT with decisions.md entry ids.
- **Line 30:** replace stale "Entirely missing (11): c1, c2, c3, c4, c5, c6, c7, c8,
  c11, c14, c16." After current evidence lands: "Entirely missing (5): c4, c5, c6,
  c7, c16; partial: c2 (missing macOS); missing CI: c13; not green: c12." After
  remaining evidence lands, update to the actual residual missing set (ideally
  "none").
- **Line 31:** keep c13 CI note until CI record; then replace with recorded run id
  and conclusion.
- **Line 32:** stale "Present but needs redo/header: c9 ... c10 and c15 ..." ->
  replace with "Rebuilt with required headers/commands: c9, c10, c11, c15 (all
  present/acceptance-grade except c11's pending c4 pointer)." Remove wrong-command
  claim.
- **Line 33:** keep c12 not-green note; update after tools installed/CI lint job.
- **Line 34:** producer statement "local runs on this host for 1-12, 14-16" is
  overbroad: c2-macos cannot be produced on this Linux host and c12 tools are
  missing. Replace with "local runs on this host for criteria where toolchain
  exists (1-12 except blocked c12 tools and c2-macos; 14-16); c2-macos needs a
  macOS runner/recorded limitation; c13 via parity.yml CI." Keep "no benchmarks".

### `plans/phase5-exit-criteria.md`

- **Line 12 (criterion 8):** add isolation requirement after "scratch venv without
  the built wheel": e.g. "using an isolated checkout/scratch copy with no repo
  `.venv` and no `memdio-rs/target/wheels` candidate, because `_parity_native.py`
  searches both; require nonzero exit and retain the failure output alongside the
  successful native run (c3 evidence)." This documents the method actually used by
  c8 evidence and prevents a false-green/red-leg that still finds the repo wheel.
- **Line 16 (criterion 12):** keep Local-only; optionally append "requires clippy,
  cargo-machete and cargo-deny for pinned 1.79.0 (or an added lint job, which would
  change producer)" to avoid the report's CI-only misstatement. No PASS claim here.
- **Line 17 (criterion 13):** clarify "all matrix legs/jobs" if parity.yml's 16
  matrix legs are what is meant; no stale PASS claim. (Current parity.yml has one
  `parity` job expanded to 16 matrix legs, with red-leg as a step, not 16 jobs.)
- **Line 18 (criterion 14):** authoritative and correct; no edit needed unless
  keeping consistency with evidence-plan line 37 fix (pure function, not CLI).

### `plans/phase5-ci-evidence-plan.md`

- **Lines 3-4:** stale "ci.yml (the only workflow that exists today; parity.yml does
  not exist yet — H6 creates it)". Replace with "Today `.github/workflows/` contains
  `ci.yml`, `parity.yml` (created by H6), and `rust.yml`; this plan records the
  original pre-H6 source context." Do not present parity.yml as not existing.
- **Lines 12-13:** says retention-days 90 convention; actual parity.yml lines 124/134
  use `retention-days: 7`. Either change the plan to record actual 7-day retention
  (and note divergence from the 90-day proposal), or change workflow later; do not
  claim 90 days is established.
- **Lines 14-15:** header requirements omit host OS and UTC timestamp (only command
  line, tool version, date), inconsistent with lines 73-75. Replace "(with command
  line, tool version, and date)" with "(with exact command line, tool version, host
  OS, and UTC timestamp)".
- **Line 27:** "(16 total across criteria 4/5/6/7)" is wrong/misleading: 16 cells
  each for c4/c5/c6 and 8 for c7 = 56 files under `phase5-results/` by the naming
  summary. Replace with "one file per matrix cell (16 for each of criteria 4, 5, 6;
  8 for criterion 7; 56 local files total)".
- **Line 30 (c7):** "one file, cross-referenced" conflicts with 8-cell naming in
  line 60; clarify one file per `{py,os}` cell (8), cross-referenced to c4/c5
  USE_RUST=0 cells.
- **Line 31 (c8):** claims "parity.yml dedicated job `gate-red-leg` (ubuntu, single
  Python)". Actual parity.yml has no dedicated `gate-red-leg` job; the red leg is a
  step named "Native-required gate (red leg)" inside the single `parity` matrix job,
  gated to `ubuntu-latest` + py3.11 + rust=0 (`.github/workflows/parity.yml:81-82`).
  Replace the CI-producer cell with that actual step, or add the dedicated job if
  the plan is to remain authoritative.
- **Line 36 (c13):** "all 16 jobs green" -> clarify "all 16 matrix legs (job
  `parity`) green"; `gh run view --json jobs` still required for no-target-drop.
  Also c13 evidence requires actual recorded run; no local PASS may be substituted.
- **Line 37 (c14):** says "exact `run_repeats.py aggregate` invocation" and flattened
  `decode_errors_total == 0`; directly contradicts exit-criteria line 18 ("no
  aggregate CLI subcommand"; use pure function `run_repeats.aggregate(round_docs)`
  or committed aggregate; check per-backend `accuracy.python.decode_errors_total`
  and `accuracy.rust.decode_errors_total`). Replace evidence description with the
  pure-function/fixture checks and all seven assertions.
- **Line 38 (c15):** says "comm-join output"; actual evidence/script uses Python
  set-equality with `missing=[]` / `extra=[]` plus forbidden-wording grep. Replace
  "comm-join output (must be empty both directions)" with "set-equality output
  (missing and extra both empty) + forbidden-wording grep (no match)".
- **Line 39 (c16):** cites "(e.g. S6/R3 exception per vote v1797096661 option B)".
  This is stale/contrary to decisions.md ruling A (H7+H8, no exception; option B
  was not selected). Replace the exception example with "any supervisor-approved
  decision-register entry in decisions.md (current ruling A approves H7/H8 with no
  exception; record zero unapproved exceptions)".
- **Lines 83-84 (gap 3):** says "No artifact retention convention exists in either
  workflow yet; parity.yml must establish it (90 days...)" — stale: parity.yml now
  uploads artifacts with `retention-days: 7` (failure and junit artifacts). Update
  to record actual 7-day retention and flag whether 90 days is still required; at
  minimum remove "no convention exists".
- **Lines 79-82 (gaps 1-2):** gap 1 (ci.yml without `MEMDIO_PARITY_REQUIRE` is not
  parity evidence) remains accurate; gap 2 (rust.yml lacks clippy/machete/deny) is
  accurate and reinforces that phase5-report.md:32's "CI-only" wording is wrong.

## Suggested order after remaining evidence lands

1. Refresh `phase5-results/INDEX.md` lines 3, 5, 11-26, 30-34 from actual files on
   disk (including c1/c2-ubuntu/c3/c8/c9/c10/c11/c14/c15 present now; c4-c7/c13/c16
   as they land), and commit the evidence bundle.
2. Update `phase5-report.md` lines 20, 26, 31-34, 42 to remove full-verification
   overclaims, fix c12 CI-only wording, replace the dead c14 `.cao-tasks` path, and
   separate review approval from exit-criteria status.
3. Apply the wording fixes to `plans/phase5-exit-criteria.md:12` (c8 isolation) and
   `plans/phase5-ci-evidence-plan.md:3-4, 12-15, 27, 30-31, 36-39, 79-84`.
4. Do not mark any criterion PASS until its required `phase5-results/` file exists
   with header/output/exit evidence; criteria 12 and 13 remain open until their
   required green loop/CI record exists.
