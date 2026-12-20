# WORK — P6-C4 standalone validator (s39, rev 2) — Route A, review closure

- Rev 2 date: 2026-12-20T08:13:50Z (UTC). Session s39. HEAD `34e5801e3853b8640c4e6ff9136c6b0827808951`, branch `phase6-archive`, root `/home/node/work/memdio`.
- Role: independent validator maintainer, developer `3d3fc688` (route A, vote v1797750101). Rev 2 closes `plans/review-p6-c4-validator-s39.md` (CHANGES_REQUESTED, reviewer 16d2edf9), required changes 1–5.
- Writes confined to `plans/phase6-c4-validator/**` + this report. `plans/phase-plan.md` untouched: `git diff --exit-code` rc=0, sha256 still `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b` (13,200 B). The addendum was NOT applied.

## 1. Review closure map

| Req | Review finding | Closure in rev 2 |
|---|---|---|
| 1 | P6 accepted arbitrary marker-bearing/negated §4 prose | P6 now byte-compares the **exact reviewed §4 amendment region** (heading → next heading; 1,706 B, sha256 `d62256d54fac77ce5c452ad5cdc75e73ef50f7e7ed7f7864159896322446a6ed`, embedded constant with startup self-hash) **or** a decision ID parsed from the addendum and verified token-wise in the designated `--decisions` record. The frozen §4 carries the pending-insertion semantics verbatim ("Resolved by dated supersession addendum **pending insertion** in `plans/phase-plan.md` …"). New negative fixtures: `recheck_negated.md` (reviewer's exact negated sentence), `recheck_altered_replacement.md` (one-word change), rebuilt `recheck_wrong_section.md`; cases `p6_negated_markers`, `p6_altered_replacement`, `wrong_section_id`, `mapping_only_substring` all exit 1 with P6-only FAIL |
| 2 | `read_text()` universal-newline normalization bypassed byte compare | `read_doc()` now `read_bytes()` + strict UTF-8 decode (no newline translation; decode failure still exit 2 — case `not_utf8_input` on `plan_not_utf8.bin`). New cases: `bytes_crlf_addendum` (14 CRLF block lines → P4b only), `bytes_crlf_historical` (CRLF on frozen L55 → P5 only), `bytes_mixed_endings` (block line + historical line → P4b+P5). Builders assert no CR bytes in the frozen/live §4 inputs |
| 3 | P9 allowed intervening content between table and block | P9 now requires the **exact approved context**: `start == table_end + 1` (immediately after the Phase 0 table's last row), a single blank trailer line, and the `## Blocked on explicit user authorization` heading **immediately after** that blank (`end0 + 1 == hidx`). New cases: `p9_extra_blank_before`, `p9_intervening_content` (both P9-only FAIL); `misplaced_addendum`, `glued_no_trailer` retained |
| 4 | Regeneration contaminated fixtures; live expectation stale; EACCES case missing | Builder now derives all fixtures from **frozen isolated baselines** (`fixtures/pre_plan.md` sha-asserted `6249014…`, `fixtures/recheck_live.md` sha-asserted `d8cb406…`) and only **verifies** live inputs against them (build stops on drift). `live_direct_pre` expectation updated to the amended-live state (P6 passes → 9-name FAIL set). Added `access_eacces_mock` via `tests/mock_eacces.py` (patched `os.lstat` raises PermissionError on a duplicate path → ERROR, exit 2) beside the retained EISDIR/ENOTDIR cases |
| 5 | RC4 bundle incomplete/stale | `test-results-s39.json`/`.md` regenerated with full run bundle: root, branch, full HEAD, porcelain dirty/staged/untracked lists, every input's path/bytes/sha256 (live plan/recheck/decisions/checklist + validator + tests + all fixtures), per-case UTC start/end + command + cwd + stdout/stderr + exit, and lstat FS absence/error evidence (all 4 C4 paths `ENOENT(absent)` under `fs_clean` and under the repo root). Work-report hashes below are synchronized |

## 2. Exit-contract and predicate summary (unchanged contract, corrected predicates)

Exit `0` pass · `1` predicate failure (exact FAIL list) · `2` IO/usage/internal error. Absence = ENOENT only; EACCES/EISDIR/ENOTDIR/ETC → exit 2. `--execution-date` required, calendar-valid, must equal the addendum date (P4c/P4d); P4b whole-block byte compare vs frozen 14-line/1,360-B approved text `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`; P3/P5 frozen four-D5-line preservation; P6 exact §4 or verified decision reference; P7a whole-file ban + P7b `DIAG` attribution; P8a/b/c traceability + qualification + claim-vs-filesystem; P9 exact approved placement.

## 3. Acceptance evidence (exact commands; full output in `tests/test-results-s39.md`)

Runner: `python3 plans/phase6-c4-validator/tests/run_tests.py` → **35/35 PASS, runner exit 0** (UTC 2026-12-20T08:13:49Z–08:13:50Z).

| Acceptance run | Result |
|---|---|
| simulated **pre-addendum** copy (`pre_plan.md` + frozen pre-amendment `recheck_live.md`) | exit **1** (fail closed), FAIL set = P4a,P4b,P4c,P4d,P6,P8a×3,P8b,P9 (10) |
| simulated **post-addendum** copy (`post_plan.md` + reviewed-amended recheck) | exit **0**, 20 PASS lines, `RESULT: PASS` |
| live tree direct (`--root .`, addendum absent, recheck §4 already amended) | exit **1**, FAIL set = P4a,P4b,P4c,P4d,P8a×3,P8b,P9 (9; P6 correctly passes) |
| mock EACCES on duplicate path | exit **2**, `ERROR cannot stat … Permission denied (mock EACCES …)` |

Commands: `python3 plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --plan plans/phase6-c4-validator/tests/fixtures/{pre|post}_plan.md --recheck …/{recheck_live|recheck_amended}.md --decisions …/decisions_ok.md --root …/fs_clean` (unabbreviated forms + stdout/stderr per case in the results report).

## 4. Case matrix (35, all PASS; expected exit / exact FAIL set)

0-exit: positive_post_addendum · positive_decision_id · version_flag. 2-exit: usage_missing_date_arg · usage_impossible_exec_date · usage_unknown_flag · missing_plan_file · missing_recheck_file · missing_decisions_file · not_utf8_input · access_err_plan_is_dir · access_err_root_is_file · access_eacces_mock · tampered_selfhash. 1-exit: pre_addendum_sim(10) · live_direct_pre(9) · duplicates_present(P1 e6,P2,P8c) · dangling_symlink(P1 e4,P8c) · altered_addendum(P4b) · duplicate_addendum(9-name cascade) · malformed_date(P4b,P4c,P4d) · stale_date(P4d) · misplaced_addendum(P9) · glued_no_trailer(P9) · p9_extra_blank_before(P9) · p9_intervening_content(P9) · fifth_d5_line(P5) · copies_remain_plan(P7a+DIAG) · mapping_only_substring(P6) · wrong_section_id(P6) · p6_negated_markers(P6) · p6_altered_replacement(P6) · bytes_crlf_addendum(P4b) · bytes_crlf_historical(P5) · bytes_mixed_endings(P4b,P5).

## 5. Synchronized hashes (sha256; complete list incl. all fixtures in test-results-s39.json `inputs`)

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `validator.py` | 13,643 | `431cd7199a8815d204baffb4b63612e4eac8725766b65bdbcd3be5d4c364f592` |
| `tests/validator_template.py.tmpl` | 9,716 | `ca80101c98b9e65e1679e2a0ae124eaf4a9efa38c763b5c64e5acab003ca4938` |
| `tests/build_s39.py` | 7,245 | `10dbc2651bce5a0e088a4453eeb002b61730275a26965f77dbb2bb2d8f4440a2` |
| `tests/run_tests.py` | 15,914 | `ee5e5c47672e84f37ae972c427c37819d50b9e1e4a59e146c78b7f23d373fbce` |
| `tests/mock_eacces.py` | 977 | `997c9545ebcb96db87d05939d4cf150d97da5411ee4e700a440d0e8a2c3fbc93` |
| `tests/test-results-s39.json` | — | `ae5fad0dc1e23d3d79f3f0200b7b7a1294fa6a397b51480053226a3672211f9a` |
| `tests/test-results-s39.md` | — | `1138216ede3a0c09a39d7febb13d88171f512c4c150ffb2b39da58fb296dbf99` |

Live inputs (recorded in the bundle): plan `6249014830…3ebee8b`; recheck (amended upstream, unedited by this stream) `260e6b63a9ae564892d195d4140c75d7fa23820286442ef775e241d8775cf594` (20,874 B); decisions.md `3150c0eece2624bf558027dc5e29a7f01cd406e97959b55786758e39cf0f04d1`; checklist-fix `e7ade60d3552d350b7aeab06d8595f7b507d4dafbbdfb8db5f6bc03a8897d8f2`. Working tree at run time: 0 staged, 8 unstaged, 27 untracked (full `git status --porcelain` in the JSON). Python 3.11.2.

## 6. Notes for the re-review

- Frozen §4 fixture `recheck_amended.md` is byte-identical to the live independently-owned §4 amendment (builder reconstruction assert: frozen baseline + reviewed §4 == live recheck, bytes `260e6b63…`); if the amendment changes again, `build_s39.py` stops and demands re-snapshot + re-review.
- Root-runs mean real DAC EACCES isn't reproducible for the harness user; the mock driver exercises the validator's own errno-discrimination path (`PermissionError` → exit 2), complementing the real-errno EISDIR/ENOTDIR cases.
- For C4 signoff the validator must be run with `--root .` from the repo root; `live_direct_pre` records today's fail-closed state. Validator preparation is NOT acceptance: independent re-review + supervisor acceptance remain outstanding per consolidated-fix2 Gate 4.
