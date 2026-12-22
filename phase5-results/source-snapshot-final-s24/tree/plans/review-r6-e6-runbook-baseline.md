VERDICT: CHANGES_REQUESTED

# R6 — Independent baseline review: E6 execution runbook vs frozen harness

- **Reviewer:** replacement reviewer terminal (independent; no prior-round edits by me)
- **Date:** 2026-12-11
- **Task:** review `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` against `memdio-rs/bench/run_bench.py` — CLI flags/defaults, exit codes 0/1/2, tolerance handling, output paths, completion record, cleanup.
- **Scope note:** static review only. No benchmarks executed, no source modified. Only this file written.

## Baseline reviewed (sha256 + bytes)

| File | Bytes | Lines | SHA256 |
|---|---|---|---|
| `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | 9272 | 100 | `16cf7a5563e1c41701652a69212c5dcd043585f03155fa26a5df672e9b0b2b5d` |
| `memdio-rs/bench/run_bench.py` | 45081 | 1011 | `4d1573b1557cffc49689f04b996996507476c74ed5d21e5587e487f110c29913` |

Supporting evidence files (also hashed at review time):

| File | Bytes | SHA256 |
|---|---|---|
| `.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md` | 20237 | `76c474d5d928a6776eb06c232df3331b546c5488b5dd908a4d4c4b75cbbab740` |
| `.cao-tasks/20261205-phase0-resume/e3-decision-request.md` | — | `3bdd75cf0300934fd07b3db88319bcb55a5fc8cca19d9da270fa8a1daf2d4e3b` |
| `plans/review-e6-runbook.md` (prior round, cross-checked not trusted) | — | `83cca07e593624161c74783c75059d822c81402c3f96d6e343b3a39a4c8d20a2` |

Repo state: branch `phase0-ci-verify`, HEAD `62096dd0d60a3b132ad777492445878c83c8939d`; both primary files clean in `git status` (no uncommitted drift).

## Verified-correct claims (runbook ↔ harness)

These checks passed against the frozen harness; they need no change:

1. **CLI flags/defaults.** All four invocations pass `--roundtrips`, `--semantic-memories`, `--out-dir` explicitly (`e6-execution-runbook.md:25–30,44–49`). Harness defaults: `--roundtrips` = `int(MEMDIO_BENCH_ROUNTRIPS or "20")` (`run_bench.py:931–933`), `--semantic-memories` = 50 (`:934–935`), `--semantic-top-k` = 5 (`:936`), `--out-dir` = script-relative `results/` (`:937`). Explicit flags override every default, so the ambient `MEMDIO_BENCH_ROUNTRIPS` env cannot alter the runs; leaving `--semantic-top-k` at its default 5 matches checklist §4. Workloads 20/20 and 200/200 match `rebuild-readiness-checklist.md:240,245,260,265`.
2. **Exit 0 / exit 1 semantics.** `return 0 if report["gate"]["passed"] else 1` (`run_bench.py:1007`) — exactly as the runbook states (`e6-execution-runbook.md:62,68–69`). Report is written before the return (`:985–988`), so exit 0/1 from `main` always implies a written report.
3. **Exit 2 citation.** Python-backend load failure prints `harness error: cannot load Python backend: ...` to stderr and returns 2 with **no report** (`run_bench.py:946–950`); runbook cites `947–950` (`e6-execution-runbook.md:70`) — accurate. Argparse errors also exit 2 (standard `argparse`, `parser.parse_args` at `:938`); runbook line 74 correct.
4. **Tolerance handling.** `export MEMDIO_ACCURACY_TOLERANCE=0.25` in both blocks (`e6-execution-runbook.md:22,41`). `parse_tolerance` treats unset/blank/non-numeric/out-of-range as `explicit: False` → gate failure, never a silent 0.0 default (`run_bench.py:674–687`); 0.25 is numeric and within [0,1] → `explicit: True` (`:687`), recorded at `report["tolerance"]` (`:965`), enforced via `wrong > tolerance + 1e-9` (`:743`). Matches checklist §4 "do not rely on a default" (`rebuild-readiness-checklist.md:269`).
5. **`unset MEMDIO_USE_RUST` as optional hygiene.** Correct: `_load_backend` sets/pops the var itself per call and restores pre-call state (`run_bench.py:162–187`); an inherited value cannot leak between the Rust and Python detections. Runbook line 9 and both blocks (23, 42) are consistent with the code.
6. **Proxy-unset first line (CR-4 fix).** Present as first line of both bash blocks (`e6-execution-runbook.md:20,39`), matching prose line 9. Verified applied.
7. **Output paths and artifact names.** Each run writes `bench_gate.json` + `bench_gate.md` inside its `--out-dir` (`run_bench.py:983–988`); run IDs `postfix-{mac,a37}-{short,long}` and archive names `postfix-gate-*.{json,md}` (`e6-execution-runbook.md:26,30,45,49,57–60`) match checklist §4.3 table (`rebuild-readiness-checklist.md:275–278`) exactly.
8. **E3 = B rule content (CR-5 fix), check names and failure strings.** The six correctness checks named at `e6-execution-runbook.md:69` (`active_rust`, `tolerance_explicit`, `codec_measured`, `accuracy_python`, `accuracy_rust`, `semantic_python_measured` with `semantic.python.proxy == false`) match `evaluate_gate` key-for-key (`run_bench.py:703,713,723,747–749,775`; proxy rejection `:765–768`). The two deferred failure strings match verbatim templates: `semantic: real Rust measurement missing ({reason})` (`:790`) and `semantic speedup >= 1.3x: data missing` (`:801`, `REQUIRED_SPEEDUP = 1.3` at `:76`). `semantic.python` always carries an explicit `proxy` bool on every return path (`:547,555,570,574,598,608`), so the `proxy == false` requirement is well-defined. Checklist §7 citation "lines 326–331" is exact (`rebuild-readiness-checklist.md:326–331`).
9. **Missing-report-is-failure rule.** `e6-execution-runbook.md:75,78` correctly covers uncaught-exception exit 1 (traceback, no report) and signal/shell codes; consistent with the harness writing the report only at the end of `main` (`:985–988`).
10. **Completion record (CR-6 fix).** Pinned to `.cao-tasks/20261205-phase0-resume/e6-execution-result.md` (`e6-execution-runbook.md:84`); file does not exist yet — consistent with STATUS "NOT EXECUTED" (line 3). Required fields (host/interpreter, workload, tolerance, exit code, artifacts, `gate.passed`) are all obtainable from the report/console.
11. **Cleanup (CR-6 fix).** Runbook lines 86–91 match checklist §8 item-for-item (`rebuild-readiness-checklist.md:335–347`): Mac `$WORK` removal + `ls` fails + no `run_bench` process + `~/memdio` untouched; A37 `DELETE → {"deleted":true}` **and** `GET → 404`, `$E6_ID` absent from list `data` (not `data:[]`); `qolohnofwe` excluded pending user approval (`:343–344`); temp dirs removed, no credentials, prior artifacts preserved.
12. **Timing paragraph.** "At least five alternating repeats per host/workload, median plus IQR, separate from gate results" (`e6-execution-runbook.md:80`) matches checklist §5 (`rebuild-readiness-checklist.md:296–301`). Single-run fields are indeed descriptive: semantic `n_ops=4` (`SEMANTIC_QUERIES` has 4 entries, `run_bench.py:95–100`; `summarize` `:117–125`, `percentiles` p50/p95 `:106–114`).

## BLOCKING findings

### B-1 (carries prior CR-1, still open) — Pass criterion contradicts the recorded E3 = B decision and the frozen harness; E6 can never pass as written

- **Evidence:** `e6-execution-runbook.md:62`: "A run passes only when both its process exit code is `0` **and** its report has `gate.passed == true` … All four runs must independently meet the pass criteria before reporting E6 as passed." Line 7 still lists "E3 is recorded by the user" as a *future* start condition.
- **Reality:** E3 = B is already recorded (`rebuild-readiness-checklist.md:28` "RECORDED — B (2026-12-09)", `:51`; `plans/phase-plan.md:45`; `status.md:279`; rescope wording `e3-decision-request.md:33`). The crate exposes no semantic scan: `grep -rn cosine_scan_top_k memdio-rs/src/` → 0 matches. Therefore `measure_semantic_rust` returns `available: False` (`run_bench.py:638–645`), `evaluate_gate` sets `semantic_rust_measured=false` (`:776,784–790`) and `semantic_speedup=false` with "data missing" (`:798–801`), `passed = not failures` → `false` (`:824`), and `main` returns **1** (`:1007`) on all four runs even in a perfect environment.
- **Internal contradiction:** the CR-5 subsection (`e6-execution-runbook.md:69,78`) defines an E3 = B acceptance rule for exit-1 runs, but line 62's controlling pass criterion and "All four runs must independently meet the pass criteria" admit no exit-1 acceptance path. An operator following line 62 must report E6 FAILED after four textbook exit-1 runs; an operator following line 69 could report E6 accepted. Two mutually exclusive verdicts in one runbook.
- **Fix:** rewrite line 62 into (i) the raw harness contract (exit 0 iff `gate.passed == true`; under E3 = B exit 1 with the two deferred failures is the expected outcome, never relabeled as raw PASS) and (ii) the explicit E3 = B acceptance rule from line 69 as the operative E6 pass criterion; update line 7 to state E3 = B is already recorded (cite `rebuild-readiness-checklist.md:28,51`) rather than pending. Also align the stale strict wording in `plans/phase-plan.md:61` ("pass only if gate.passed == true, semantic speedup ≥ 1.3") in the same change window.

### B-2 (carries prior CR-2, still open) — No workspace staging, no Agent37 instance provisioning, no dependency install; `$WORK` never pinned

- **Evidence:** `e6-execution-runbook.md:9` assumes "the frozen source workspace and extracted rebuilt wheel in `$WORK/ext`" already exist; `:17` "From `$WORK`"; `:36` assumes "the rebuilt Linux wheel extracted in `ext` and the preflight dependencies available". `$WORK` is never assigned a concrete path anywhere in the runbook, and no `mkdir`/upload/extract/instance-create step exists.
- **Reality:** E5's workspaces were destroyed by E5 cleanup: Mac `/tmp/e5mac` removed (`e5-preflight-runbook.md:748–750`), E5 `$WORK` values were `/tmp/e5mac` and `/home/node/e5a37` (`e5-preflight-runbook.md:44`) and the E5 Agent37 instance was deleted. Nothing recreates them for E6. The Agent37 dependency install required for a real (non-proxy) Python semantic measurement — `python3.11 -m pip install --break-system-packages --quiet numpy scipy soundfile reedsolo fastembed sqliteai-vector` (`rebuild-readiness-checklist.md:255–256`) — is absent from the runbook's A37 block (`e6-execution-runbook.md:38–51`). Without `fastembed`/`sqlite_vector`, `measure_semantic_python` falls back to the cosine-scan probe (`run_bench.py:537–541,595–605`), `semantic.python.proxy=true`, `semantic_python_measured=false` (`:765–768,775`) — an extra failure outside the two deferred items, so even the E3 = B rule at line 69 would reject the run.
- **Fix:** add explicit staging steps or normative references (E5 staging pattern `e5-preflight-runbook.md:259–264`, upload helper `c-e5-a37-upload.py`): pin fresh `$WORK` paths per host (e.g. `/tmp/e6mac`, `/home/node/e6a37`), create the isolated A37 instance and capture `$E6_ID` (needed later by the cleanup checks at lines 89–90, which currently reference an undefined variable), upload/extract the verified wheels into `$WORK/ext`, and include the checklist §4.2 pip-install line verbatim in the A37 block.

### B-3 (carries prior CR-3, still open) — Exit-code capture and archiving are comments only; `set -e` abort hazard; no pull-before-cleanup step; overwrite hazard undocumented

- **Evidence:** `e6-execution-runbook.md:27,31,46,50` are comments (`# Capture exit code; archive as postfix-gate-…`), not commands. Contrast checklist §4, which has executable `rc=$?; echo … | tee results/<run>/exit_code.txt` after every run (`rebuild-readiness-checklist.md:241,246,261,266`).
- **Consequences, all verified against the harness:**
  - Under B-1's deterministic exit 1, an operator using `set -e`/`set -euo pipefail` (the stop-rule convention of the sibling E5 runbook, `e5-preflight-runbook.md:736`) aborts after `short`; `long` never runs. The runbook neither captures `rc` safely (`… || rc=$?`) nor warns about `set -e`.
  - No local archive destination is pinned for the eight `postfix-gate-*` files, and no host→operator pull step (`pull_mac_file.py` / `pull_a37_file.py` exist in `.cao-tasks/20261205-phase0-resume/`) is specified **before** the cleanup at lines 86–91 deletes `$WORK` and the A37 instance. Executed literally in order, the runbook destroys its own evidence.
  - Re-running into the same `--out-dir` silently overwrites `bench_gate.{json,md}` (`run_bench.py:984–988`, `mkdir(exist_ok=True)` + `write_text`); the runbook's "preserve prior artifacts" (line 84/91) does not warn that a retry clobbers the previous attempt's report in place.
- **Fix:** replace the four comments with executable capture (`rc=0; <cmd> || rc=$?; echo "… exit=$rc" | tee results/<run>/exit_code.txt`), pin the local archive directory (`.cao-tasks/20261205-phase0-resume/`), add an explicit pull-all-artifacts step ordered before any cleanup, and add a one-line overwrite warning for retries.

## NON-BLOCKING findings

### N-1 — "exactly three outcomes" overstates the harness contract (wording)

`e6-execution-runbook.md:66` says the harness "defines exactly three outcomes", but `main` can also terminate via uncaught exception with **no** report — notably `_require_native_binding` raises `_BindingError` when the Rust backend failed to activate (`run_bench.py:253–257` called unguarded from `measure_storage_codec_rust` `:359`, before the report dict is built at `:954`). The runbook itself enumerates this case at line 75, so the guidance is safe; only the "exactly three" framing is imprecise. Suggested wording: "three *normal* return codes (0/1/2); any other termination is an unconditional failure."

### N-2 — `gate.checks` enumeration at line 69 omits the two deferred keys without saying so

Line 69 lists six checks as "every correctness check in `gate.checks`"; the actual dict also contains `semantic_rust_measured` and `semantic_speedup` (`run_bench.py:776,799`), both false under E3 = B. The sentence is correct as scoped ("correctness"), but a literal reader diffing the report's `checks` against the list will find two unlisted keys. Add "(the remaining keys `semantic_rust_measured` / `semantic_speedup` are the deferred items and are expected false)".

### N-3 — Tolerance edge worth one sentence: `accuracy_*` keys can be absent

If `tolerance_explicit` were false, `evaluate_gate` skips the accuracy loop entirely (`run_bench.py:735–749`), so `accuracy_python`/`accuracy_rust` would be **missing** from `checks`, not false. With the mandated `0.25` export this cannot occur, but the E3 = B rule ("every correctness check … is true") should say "present and true" to be robust against a mis-staged environment.

### N-4 — Completion record: recommend also recording `backend.rust_reason` and the raw `gate.failures` list

Line 84's field list is sufficient for the verdict, but preserving `gate.failures` verbatim (and `backend.active`/`rust_reason`, `run_bench.py:959–964`) in `e6-execution-result.md` is what makes the "failures are exactly the two deferred items" test auditable after `$WORK` deletion. Cheap, additive.

### N-5 — Prior-review lineage note (informational)

The changelog (`e6-execution-runbook.md:95–100`) accurately describes the CR-4/CR-5/CR-6 fixes, and I verified all three are present in the reviewed bytes. CR-1/CR-2/CR-3 from `plans/review-e6-runbook.md` remain unapplied; B-1/B-2/B-3 above are my independent re-confirmations of them against the current file hashes, not mere carry-forward. One correction to the prior review's evidence: it cited `run_bench.py:612–645` for the deterministic FAIL; the full causal chain also includes `:776,798–801,824,1007` (cited in B-1 here).

## Summary

| ID | Severity | One-line |
|---|---|---|
| B-1 | BLOCKING | Line 62 pass criterion (exit 0 + `gate.passed==true`) is unreachable under recorded E3 = B and contradicts the runbook's own line 69/78 acceptance rule; line 7 treats E3 as unrecorded |
| B-2 | BLOCKING | No `$WORK` pinning/staging, no A37 instance creation (`$E6_ID` undefined), no pip-install of semantic deps → probe fallback fails even the E3 = B rule |
| B-3 | BLOCKING | Exit capture/archive are comments; `set -e` aborts before `long`; no pull-before-cleanup; same-out-dir retry overwrites reports |
| N-1 | NON-BLOCKING | "Exactly three outcomes" ignores uncaught `_BindingError` exit-1-no-report path (already enumerated at line 75) |
| N-2 | NON-BLOCKING | Line 69 check list should note the two deferred keys are expected false |
| N-3 | NON-BLOCKING | E3 = B rule should require correctness checks "present and true" (keys can be absent if tolerance not explicit) |
| N-4 | NON-BLOCKING | Record raw `gate.failures` + backend info in the completion record for post-cleanup auditability |
| N-5 | NON-BLOCKING | Lineage/citation correction vs prior review (informational) |

Everything the runbook asserts about flags/defaults, exit-code mechanics, tolerance parsing, output filenames, the CR-4/5/6 fixes, timing rules, and cleanup content is **accurate against the frozen harness and checklist at the hashes above**. The blocking issues are all about executability and the verdict contract, not about misstated harness behavior.

**Options for supervisor (no user question asked):** either (a) send B-1/B-2/B-3 back to the developer for an in-place fix round with changelog, then re-review; or (b) if E6 execution is imminent, have the developer apply the three fixes and the supervisor verify the diff against this report's evidence lines before authorizing runs. I recommend (a).

— Reviewer (replacement terminal), 2026-12-11. No source files modified; no benchmarks run.
