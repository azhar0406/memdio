CHANGES_REQUESTED

# E6 Gate Execution Runbook — Readiness Review (R-now3)

- **Date:** 2026-12-11
- **Reviewer:** Reviewer Agent (planning-only; read-only audit, no source edits, no remote access, no credentials, no benchmarks, no commits)
- **Primary target:** `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` (68 lines, 3,875 bytes)
- **Verdict:** **CHANGES_REQUESTED** (3 blocking items `CR-1`–`CR-3`, 3 non-blocking items `CR-4`–`CR-6`)

---

## 1. Executive Summary & Verdict

**Verdict: CHANGES_REQUESTED.**

The core four-run CLI matrix in `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` (lines 15–49) is syntactically aligned with `memdio-rs/bench/run_bench.py` (1,011 lines, SHA256 `4d1573b1557cffc49689f04b996996507476c74ed5d21e5587e487f110c29913`): the flags (`--roundtrips`, `--semantic-memories`, `--out-dir`), explicit tolerance (`MEMDIO_ACCURACY_TOLERANCE=0.25`), distinct per-run output directories, and no-premature-PASS discipline all match the harness. Prior narrow audits (`e6-execution-runbook-check.md`, `e6-readiness-recheck-20261211.md`, `e6-review-20261211.md`) confirmed that CLI-level alignment.

However, evaluated as an **end-to-end executable runbook** under today's actual Phase-0 state (E3 = B recorded; E5 preflight completed and torn down), `e6-execution-runbook.md` is **not executable or unambiguous without changes**:

1. **CR-1 (BLOCKING) — Pass-criterion contradiction with recorded E3 = B and frozen `run_bench.py`:** `e6-execution-runbook.md:60` mandates `exit 0` **and** `gate.passed == true` for all four runs, and `e6-execution-runbook.md:7` still lists E3/scope as a future prerequisite. In reality, E3 = B is already recorded (`rebuild-readiness-checklist.md:28,51,311`; `plans/phase-plan.md:45`), and `memdio-rs/src/` has no Rust semantic scan (`grep` returned 0 matches for `cosine_scan_top_k|semantic`). Consequently, `run_bench.py:612–645, 770–805, 1007` deterministically sets `semantic_rust_measured = false`, `semantic_speedup = false`, `gate.passed = false`, and returns **exit code `1`** on all four runs. Running the runbook as written will fail every run with no written E3 = B acceptance rule.
2. **CR-2 (BLOCKING) — Missing host staging, Agent37 instance lifecycle, and Agent37 dependency installation:** `e6-execution-runbook.md:9,17,35` assumes `$WORK`, `$WORK/ext`, and Agent37 dependencies already exist. After E5 cleanup, Mac Mini `/tmp/e5mac` is removed (`e5-preflight-runbook.md:748–750`), E5's Agent37 instance `azzcys4nbh` is deleted (`HANDOFF-2026-12-11-supervisor-restart.md:57`; `status.md:135`), and the Agent37 `pip install` command from `rebuild-readiness-checklist.md:255–256` is absent from `e6-execution-runbook.md:33–49`.
3. **CR-3 (BLOCKING) — Comment-only exit-code capture, `set -e` hazard, and missing archive/pull commands:** `e6-execution-runbook.md:26,30,44,48` leave exit-code capture and archiving as comments (`# Capture exit code; archive as ...`). There is no `rc=$?` capture (under `set -e`, the guaranteed exit `1` on `short` aborts before `long` runs), no pinned local archive destination directory, and no host-to-local pull step before cleanup deletes `$WORK` and the Agent37 instance.
4. **CR-4 (NON-BLOCKING) — Proxy unset omitted from bash blocks:** Prose at `e6-execution-runbook.md:9` requires unsetting inherited proxy variables, but neither bash block (`L19–31`, `L37–49`) includes `unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy`.
5. **CR-5 (NON-BLOCKING) — Exit code `2` unenumerated:** `run_bench.py:949–950` returns exit code `2` (writing no report) if the Python backend fails to load; `e6-execution-runbook.md:60` mentions only exit `0` and exit `1`.
6. **CR-6 (NON-BLOCKING) — Unnamed completion-record artifact & Agent37 cleanup conflict with `qolohnofwe`:** `e6-execution-runbook.md:66` delegates cleanup to "the source checklist" without naming `rebuild-readiness-checklist.md` or a completion-record filename. That checklist's Agent37 cleanup (`rebuild-readiness-checklist.md:339–340`) requires `GET /v1/instances -> {"data":[]}`, which will fail while C-capture instance `qolohnofwe` remains running (`HANDOFF-2026-12-11-supervisor-restart.md:57`; `decisions.md:33`) unless `qolohnofwe` is deleted first or explicitly excluded.

**Advisory view on BOX 3.1(c) locale (`decisions.md` D-001 — user decides):** Recommend **Option (a)** — accept Mac Mini E5 Run 2 (`LC_ALL=C sort`) as a valid GREEN. Full rationale in §5.

---

## 2. Inventory of `e6-*` Files Checked

- **Repo root (`glob *e6*`):** **0 files found** — confirms Action D5 removed the root duplicate `e6-gate-run-checklist-draft.md` (`HANDOFF-2026-12-11-supervisor-restart.md:44`; `status.md:132`).
- **Task directory (`.cao-tasks/20261205-phase0-resume/`):** **8 files found and inspected:**

| File | Lines / Bytes | Role | Key observation |
|---|---:|---|---|
| `e6-execution-runbook.md` | 68 / 3,875 | Primary E6 runbook under review | CLI flags match harness, but missing setup/archiving and contradicts E3 = B (`L7, L60`). |
| `e6-gate-run-checklist-draft.md` | 20 / 2,047 | Draft checklist | Matches `e6-execution-runbook.md` invocations and names `postfix-SOURCE_HASHES.txt` + `postfix-preflight-{mac,a37}.txt` (`L16`). |
| `e6-execution-runbook-check.md` | 17 / 3,007 | 2026-12-10 CLI cross-check (PASS) | Checked flags/tolerance/exit code in isolation; minor citation drift (`L12` cites `run_bench.py` L1008 instead of L1007). |
| `e6-readiness-recheck-20261211.md` | 35 / 6,023 | 2026-12-11 CLI recheck (READY/PASS) | Re-confirmed harness SHA256 `4d1573b1...`; flagged exit code 2 and same-dir overwrite (`L24–27`); did not evaluate E3 = B vs. `gate.passed == true` or post-E5 staging. |
| `e6-readiness-review-20261211.md` | 39 / 4,508 | Independent review of recheck | Confirmed flags, tolerance, exit codes 0/1/2, and fixed output filenames (`L11–37`). |
| `e6-review-20261211.md` | 42 / 6,255 | Independent review of runbook (APPROVED) | Approved CLI contract; noted exit code 2 (`N1`) and comment-only archiving (`N2`) as non-blocking (`L35–38`); did not flag E3 = B exit-1 contradiction or post-E5 host setup gaps. |
| `e6-e5-ref-refresh.md` | 93 / 6,854 | E6 ↔ E5 Rev 3 ref check (PASS) | Confirmed E6 embeds no 18/19 counts or hash literals (`L32–36`). |
| `e6-rustyml-impact-check.md` | 122 / 6,757 | `rust.yml` drift impact check (PASS) | Confirmed 0 hits for `rust.yml`/MD5 in E6 and `run_bench.py` (`L23–35, L66–68`). |

---

## 3. Assessment of the Four-Run Plan: Executability & Unambiguity

### What IS verified and sound

1. **Harness CLI flags and values match `memdio-rs/bench/run_bench.py`:**
   - `run_bench.py:931–937` declares `--roundtrips` (int, default env `MEMDIO_BENCH_ROUNTRIPS` or 20), `--semantic-memories` (int, default 50), `--semantic-top-k` (int, default 5), and `--out-dir` (default `<bench>/results`).
   - `e6-execution-runbook.md:24–29` (Mac) and `L42–48` (Agent37) pass explicit `--roundtrips 20 --semantic-memories 20` (short) and `--roundtrips 200 --semantic-memories 200` (long) with four distinct `--out-dir` paths (`results/postfix-{mac,a37}-{short,long}`).
2. **Explicit tolerance `0.25` is enforced:**
   - Both host blocks export `MEMDIO_ACCURACY_TOLERANCE=0.25` (`e6-execution-runbook.md:21,39`).
   - `run_bench.py:674–687, 710–716, 965` confirms unset/blank/non-numeric/out-of-`[0,1]` values fail `tolerance_explicit` with no silent `0.0` default, and `0.25` parses as `explicit: true`.
3. **`unset MEMDIO_USE_RUST` hygiene is accurate:**
   - `e6-execution-runbook.md:9,22,40` labels `unset MEMDIO_USE_RUST` optional hygiene; `run_bench.py:162–187` confirms `_load_backend()` saves and restores `MEMDIO_USE_RUST` around each backend load.
4. **No overwrite of existing repo evidence:**
   - `run_bench.py:983–988` writes `bench_gate.json` and `bench_gate.md` inside `--out-dir`. Repo-wide `glob` for `*postfix-gate*` returned no matches; the four runbook `--out-dir` values are mutually distinct and do not touch `memdio-rs/bench/results/bench_gate.{json,md}`.
5. **No premature PASS claim and proper timing caveat:**
   - `e6-execution-runbook.md:3,68` explicitly states `NOT EXECUTED` and claims no PASS result; `L62` marks single-run timing fields descriptive-only and keeps ≥5 alternating repeats + median/IQR separate.

### Why the four-run plan is NOT unambiguously executable as written

| ID | Severity | Defect | Grounded evidence | Required change |
|---|---|---|---|---|
| **CR-1** | **BLOCKING** | **Pass-criterion contradiction with recorded E3 = B** | `e6-execution-runbook.md:7` still treats E3/scope as an open prerequisite; `L60` states: *"A run passes only when both its process exit code is `0` **and** its report has `gate.passed == true`... All four runs must independently meet the pass criteria before reporting E6 as passed."* Yet E3 = B is already recorded (`rebuild-readiness-checklist.md:28,51,311`; `plans/phase-plan.md:45`), `memdio-rs/src/` has 0 matches for `cosine_scan_top_k|semantic`, and `run_bench.py:638–645, 770–805, 1007` returns `semantic_rust_measured=false`, `semantic_speedup=false`, `gate.passed=false`, and **exit `1`** on every run. | Update `L7` to reflect recorded E3 = B (`e3-decision-request.md:33`). Split `L60` into: (i) raw harness contract (exit `0` iff `gate.passed == true`; exit `1` expected under E3 = B — never relabel exit `1` as raw `gate.passed == true`), and (ii) explicit Phase-0 E3 = B acceptance rule: report written, exit code `1` (not `2` or crash), `gate.checks` = `true` for `active_rust`, `tolerance_explicit`, `codec_measured`, `accuracy_python`, `accuracy_rust`, `semantic_python_measured`, `semantic.python.proxy == false`, and `gate.failures` contains **only** the two deferred Rust-semantic items (`semantic: real Rust measurement missing ...` and `semantic speedup >= 1.3x: data missing`, per `rebuild-readiness-checklist.md:326–331`). |
| **CR-2** | **BLOCKING** | **Missing per-host workspace staging, Agent37 provisioning, and Agent37 `pip install`** | `e6-execution-runbook.md:9,17,35` assumes `$WORK` and `$WORK/ext` are already staged and Agent37 deps are already installed. After E5 completion, Mac `/tmp/e5mac` is cleaned up (`e5-preflight-runbook.md:748–750`) and E5's Agent37 instance `azzcys4nbh` was deleted (`HANDOFF-2026-12-11-supervisor-restart.md:57`; `status.md:135`). Furthermore, `rebuild-readiness-checklist.md:255–256` explicitly installs `numpy scipy soundfile reedsolo fastembed sqliteai-vector` on Agent37 (`python3.11 -m pip install --break-system-packages --quiet ...`), which `e6-execution-runbook.md:33–49` omits completely. | Add explicit setup steps (or reference exact E5 staging/upload scripts `e5-preflight-runbook.md` §3 / `c-e5-a37-upload.py`) for: (a) creating fresh `$WORK` + `$WORK/ext` from the frozen source and verified wheels on Mac Mini, (b) creating a fresh isolated Agent37 instance, uploading the bundle, extracting the cp311 wheel into `$WORK/ext`, and running the `python3.11 -m pip install --break-system-packages --quiet numpy scipy soundfile reedsolo fastembed sqliteai-vector` command. Pin `$WORK` paths (e.g., `/tmp/e6mac`, `/tmp/e6a37`) so Mac (`$WORK`) and Agent37 (`$PWD`) are unambiguous. |
| **CR-3** | **BLOCKING** | **Non-executable exit-code capture, `set -e` abort hazard, and missing archive/pull commands** | `e6-execution-runbook.md:26,30,44,48` have only comments (`# Capture exit code; archive as postfix-gate-...`). Unlike `rebuild-readiness-checklist.md:241,246,261,266`, there is no `rc=$?` capture to `exit_code.txt`. Worse, if an operator runs with `set -e` (standard in `e5-preflight-runbook.md:736`), the deterministic exit `1` on `short` will abort before `long` executes. No local archive directory (`.cao-tasks/20261205-phase0-resume/`) or pull step (`pull_mac_file.py` / `pull_a37_file.py` / `scp`) is specified before cleanup deletes `$WORK` and the Agent37 instance. | Replace comments with executable shell commands that safely capture `rc` without aborting (`rc=0; ... || rc=$?`), write `results/postfix-<host>-<workload>/exit_code.txt`, archive `bench_gate.{json,md}` to a pinned local directory (`.cao-tasks/20261205-phase0-resume/postfix-gate-<host>-<workload>.{json,md}`), and pull all four pairs + `exit_code.txt` to the operator host **before** running host cleanup. Also warn that re-running into the same `--out-dir` overwrites `bench_gate.{json,md}` (`run_bench.py:985–988`). |
| **CR-4** | Non-blocking | **Proxy unset missing from bash blocks** | `e6-execution-runbook.md:9` states "unset inherited proxy variables", but neither bash block (`L19–31`, `L37–49`) contains the command. `rebuild-readiness-checklist.md:100` provides the exact line. | Add `unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy` at the top of both Mac Mini (`L20`) and Agent37 (`L38`) bash blocks. |
| **CR-5** | Non-blocking | **Harness exit code `2` unenumerated** | `run_bench.py:947–950` returns exit code `2` (without writing `bench_gate.json`) if the pure-Python backend cannot load. `e6-execution-runbook.md:60` mentions only exit `0` and exit `1`. | Update `L60` to state that exit `2` (Python-backend load error, no report written) or any non-zero exit outside the documented E3 = B rule is an unconditional failure. |
| **CR-6** | Non-blocking | **Unnamed completion-record file, unnamed source checklist, and Agent37 cleanup conflict with `qolohnofwe`** | `e6-execution-runbook.md:66` says "record ..." and "perform the per-host cleanup and isolated-instance deletion checks in the source checklist" without naming `rebuild-readiness-checklist.md` or a completion-record output file. Meanwhile, `rebuild-readiness-checklist.md:339–340` requires `GET /v1/instances -> {"data":[]}`, which will fail while C-capture instance `qolohnofwe` is still alive (`HANDOFF-2026-12-11-supervisor-restart.md:57`; `decisions.md:33`). Separately, `rebuild-readiness-checklist.md:106` carries a stale `run_bench.py` MD5 (`8cfba9ff...` vs. current `bd648092...` in `postfix-preflight-mac.txt:18`). | Pin the completion-record filename (e.g., `.cao-tasks/20261205-phase0-resume/e6-execution-result.md`), cite `rebuild-readiness-checklist.md` §8 explicitly, and clarify that Agent37 deletion verification checks `DELETE -> {"deleted":true}` and `GET /v1/instances/$E6_ID -> 404` for the E6 instance (noting `qolohnofwe` separately until the user approves deleting it). |

---

## 4. Missing Steps, Artifacts, and Pass-Criteria Summary

### Missing steps
1. Per-host workspace recreation (`$WORK`, `$WORK/ext`) from frozen source + verified wheels after E5 cleanup.
2. Agent37 fresh instance creation, bundle upload, and `python3.11 -m pip install --break-system-packages --quiet numpy scipy soundfile reedsolo fastembed sqliteai-vector`.
3. Explicit `unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy` inside both executable blocks.
4. `set -e`-safe exit-code capture (`rc=0; ... || rc=$?`) into `exit_code.txt` for each of the four runs.
5. Explicit host-to-local pull + archive-rename commands (`bench_gate.{json,md}` -> `postfix-gate-{mac,a37}-{short,long}.{json,md}`) into `.cao-tasks/20261205-phase0-resume/` **before** remote cleanup.
6. Concrete cleanup commands (Mac `$WORK` removal + `~/memdio` untouched check; Agent37 E6 instance deletion + 404 check, accounting for `qolohnofwe`).

### Missing or underspecified artifacts
1. **Archive directory** for the 4 report pairs (`postfix-gate-{mac,a37}-{short,long}.{json,md}`) is not specified in `e6-execution-runbook.md:53–58`.
2. **Per-run exit-code logs** (`exit_code.txt` per `rebuild-readiness-checklist.md:241,246,261,266`) are omitted.
3. **Completion-record file path** for the metadata required by `e6-execution-runbook.md:66` (host/interpreter, workload, tolerance, exit code, artifact filenames, `gate.passed`, wheel/source hashes, preflight links) is not named.
4. **Co-located provenance artifacts** (`postfix-SOURCE_HASHES.txt`, `postfix-preflight-mac.txt`, `postfix-preflight-a37.txt`) are referenced only generically at `L66` rather than by exact filename (contrast `e6-gate-run-checklist-draft.md:16`).

### Missing or contradictory pass criteria
1. **No E3 = B acceptance criterion** reconciling `gate.passed == false` / exit `1` (caused solely by the unimplemented Rust semantic scan) with the recorded E3 = B rescope (`e3-decision-request.md:33`; `rebuild-readiness-checklist.md:326–331`).
2. **No explicit `semantic.python.proxy == false` assertion** in `e6-execution-runbook.md:60` (required by `rebuild-readiness-checklist.md:209,328` and `e3-decision-request.md:33,37` to preserve proxy rejection).
3. **No enumeration of exit code `2`** (`run_bench.py:949–950`) or unexpected failure strings in `gate.failures`.

*(Note: `plans/phase-plan.md:61` also carries the stale strict wording `pass only if gate.passed == true, semantic speedup >= 1.3` despite recording E3 = B at `L45`; when E6 is updated for CR-1, Phase 1 planning docs should stay aligned.)*

---

## 5. Advisory View on BOX 3.1(c) Locale Question (`decisions.md` D-001)

> **Advisory only — the USER decides per `decisions.md:6–18` and `HANDOFF-2026-12-11-supervisor-restart.md:63–67`. Gate E remains HELD until the user rules.**

### What happened (grounded facts)
- In `e5-preflight-runbook.md:318–320` (Mac) and `L573–575` (Agent37), BOX 3.1(c) checks top-level entries in `$WORK/ext` using:
  ```bash
  tops=$(find "$WORK/ext" -mindepth 1 -maxdepth 1 | sort | sed "s|$WORK/ext/||" | tr '\n' ' ')
  [ "$tops" = "memdio_rs-0.1.0.dist-info memdio_rs_native " ]
  ```
- On Mac Mini Run 1 (`postfix-preflight-mac.txt:4–5, 36–39`), macOS's default host-locale `sort` collation ordered `memdio_rs_native` before `memdio_rs-0.1.0.dist-info`, failing with `unexpected ext/ entries: memdio_rs_native memdio_rs-0.1.0.dist-info`.
- On Mac Mini Run 2 (`postfix-preflight-mac.txt:5–8, 39–42`), `/tmp/e5mac` was deleted and recreated fresh, and `LC_ALL=C sort` was used in that single pipeline. Run 2 exited `0` with `ALL BOXES GREEN (3.0-3.7)`, 18/18 `ok md5`, 3/3 wheel SHA256s, and 32/32 pytest passed.
- On Agent37 (`postfix-preflight-a37.txt:4–6, 27–31, 210`), Debian 12's default C/POSIX collation ordered `-` (`0x2D`) before `_` (`0x5F`), so the identical check passed on Run 1.

### Advisory recommendation: **Option (a) — Accept Mac Run 2 (`LC_ALL=C sort`) as a valid GREEN**

1. **Check strength is strictly unchanged (and more deterministic):** The requirement in `rebuild-readiness-checklist.md:107` is set membership — `$WORK/ext` contains only `memdio_rs_native/{__init__.py,*.so}` and `memdio_rs-0.1.0.dist-info`. Using bare `sort` against an ASCII-ordered literal string was a classic shell-portability defect in `e5-preflight-runbook.md:318`. Setting `LC_ALL=C sort` forces byte-order collation identically to Debian/POSIX without relaxing set membership, count, or exact-name matching.
2. **Independent cryptographic and filesystem proofs already confirm exact contents:** Run 1's own error string printed the exact two expected directory names (`postfix-preflight-mac.txt:36–37`). Run 2 additionally verified the native wheel SHA256 (`1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3`, `L29, L79`), presence of `memdio_rs_native/__init__.py`, exact `.so` path (`memdio_rs_native.cpython-312-darwin.so`), count = `1`, and exact size `673432` B (`L30, L81`).
3. **Option (b) adds remote-host churn with zero new assurance:** Re-running BOX 3.1(c) on Mac Mini with a set-comparison script instead of `LC_ALL=C sort` would consume another remote session solely to re-confirm a two-element set already proven by both Run 1's error output and Run 2's full GREEN transcript.
4. **Process hygiene:** If the user selects Option (a), record the ruling in `decisions.md` D-001 and note `LC_ALL=C sort` as a future runbook portability fix (Phase 6 / next preflight cycle) rather than retroactively editing the executed E5 transcript.

---

## 6. What Could Not Be Verified (Read-Only / Planning-Only Limits)

Per planning-only rules (no remote access, no credentials, no benchmarks, no source edits), the following could **not** be verified locally:

1. **Mac Mini live state:** Existence/health of `/Users/qoneqttesting/memdio/.venv/bin/python`, installed packages in that venv, disk space in `/tmp`, and whether `/tmp/e5mac` / `/tmp/e5inbox` are currently absent (carried over from `postfix-preflight-mac.txt` and `e5-preflight-runbook.md:748–750`).
2. **Agent37 live state:** Reachability of the Agent37 API, current running instances (including whether `qolohnofwe` is still present/asleep), and package installability (`fastembed`, `sqliteai-vector`, HF Hub model download) at E6 runtime.
3. **Runtime execution of `run_bench.py`:** No benchmark or `pytest` was executed; all harness behavior claims are grounded strictly in static inspection of `memdio-rs/bench/run_bench.py` (SHA256 `4d1573b1557cffc49689f04b996996507476c74ed5d21e5587e487f110c29913`) and `memdio-rs/src/`.
4. **Wheel binary contents on disk:** Wheel SHA256s and `.so` sizes were verified from `postfix-preflight-mac.txt` and `postfix-preflight-a37.txt` transcripts, not by re-extracting local wheel archives.
