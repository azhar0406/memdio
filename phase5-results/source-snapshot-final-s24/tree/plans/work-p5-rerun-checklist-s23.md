# Phase 5 Rerun Checklist — S23 (Corrected)

**Purpose:** Safe, reproducible reruns and evidence capture for Phase 5 criteria. This version supersedes earlier instructions in this file. It incorporates `plans/review-p5-rerun-checklist-s23.md`; do not use the old fixed scratch paths, single-cell-as-matrix assumptions, c14 script, c12 optional-tool wording, or `gh run list --limit 1` instructions.

**Scope:** Criteria c1–c8, c12–c14 and c16 in `plans/phase5-exit-criteria.md`; c9–c11/c15 dependencies are noted where relevant. Planning is read-only. The commands below are future procedures: test commands, native builds, CI queries, scratch creation and evidence writes are explicit state-changing actions and require the normal task authorization. No command in this checklist commits, stages, resets, cleans, or deletes source/evidence. Never delete a shared/fixed scratch directory.

## 0. Gate and stable-input snapshot

Do not call a rerun an acceptance result merely because `git status` exits zero or a HEAD SHA is available. First capture and review the full input state, including tracked modifications and untracked criterion inputs. Inputs include, as applicable: `.github/workflows/parity.yml`; `memdio-rs/src/`, `memdio-rs/tests/`, `memdio-rs/Cargo.toml`, `Cargo.lock`, toolchain/config and `deny.toml`; `memdio/`, `memdio_rs/`, `tests/`, test helpers/locators; `pyproject.toml`, dependency/lock files; `PARITY.md`; golden vectors; Phase 4 fixtures and round files; and the exact executable/test scripts.

Read-only snapshot commands from repository root:

```bash
git rev-parse HEAD
git status --porcelain=v1 --untracked-files=all
# Inspect relevant tracked diffs; do not assume a clean tree.
git diff -- .github/workflows/parity.yml memdio-rs memdio memdio_rs tests pyproject.toml uv.lock PARITY.md decisions.md phase4-results
# Hash present criterion inputs (review and extend the path list for the change under test).
python3 - <<'PY'
from pathlib import Path
import hashlib
roots = [".github/workflows/parity.yml", "memdio-rs/src", "memdio-rs/tests",
         "memdio-rs/Cargo.toml", "memdio-rs/Cargo.lock", "memdio-rs/rust-toolchain.toml",
         "deny.toml", "memdio", "memdio_rs", "tests", "pyproject.toml", "uv.lock",
         "PARITY.md", "decisions.md", "phase4-results"]
for root in roots:
    p = Path(root)
    paths = [p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file()) if p.exists() else []
    for f in paths:
        if any(part in {".git", ".venv", "target", "__pycache__"} for part in f.parts):
            continue
        print(hashlib.sha256(f.read_bytes()).hexdigest(), f.as_posix())
PY
```

Record the review-approved input snapshot (HEAD plus modified/untracked paths and hashes), interpreter/toolchain, and before/after hash/status comparison in each evidence artifact. If relevant inputs change during a run, invalidate that run and repeat against the reviewed snapshot. A dirty tree is not automatically disqualifying, but its exact state must be reviewed and recorded; do not claim a commit alone identifies dirty inputs. Do not stage or commit evidence.

Check available interpreter/build tools with `uv --version`, `.venv/bin/python --version`, `.venv/bin/python -m pytest --version`, `rustc --version`, `cargo --version`, and `maturin --version` (or `.venv/bin/maturin --version`). Record actual versions, host, UTC start/end, exact command, working directory and exit code. Do not copy old test counts as expected invariants; preserve actual output.

## 1. Safe evidence capture (all local criteria)

Do not overwrite existing evidence. Review old evidence first; create a new versioned/dated filename or obtain explicit authorization to replace it. Capture stdout **and** stderr and preserve the command exit code, including on failure. Example for a plain-text command (substitute a unique output name and the exact command):

```bash
set -u
OUT="phase5-results/c1-goldens-check-20261217T000000Z.txt" # choose a fresh unique name
mkdir -p phase5-results
TMP="$(mktemp phase5-results/.c1-capture.XXXXXX)"
START="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
CMD='uv run python memdio-rs/tests/gen_parity_goldens.py --check'
printf 'UTC start: %s\nHost: ' "$START" > "$TMP"
uname -srmo >> "$TMP"
printf 'Command: %s\nWorking directory: %s\n' "$CMD" "$PWD" >> "$TMP"
uv run python memdio-rs/tests/gen_parity_goldens.py --check >> "$TMP" 2>&1
RC=$?
END="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
printf 'UTC end: %s\nExit code: %s\n' "$END" "$RC" >> "$TMP"
# Link creation is no-clobber: if OUT exists, it fails and preserves the old file.
if ! ln "$TMP" "$OUT"; then echo "Evidence destination exists; choose a new name: $OUT" >&2; exit 2; fi
rm "$TMP" # only the unique temporary file just created by this invocation
printf 'Captured %s (command exit %s)\n' "$OUT" "$RC"
exit "$RC"
```

The `rm` above removes only the unique temp file owned by this command, never a fixed/shared path. Add tool versions, interpreter, reviewed snapshot identity, criterion verdict and any warnings to the capture before publishing it. For matrix runs use a distinct filename for each actual `(OS, Python, MEMDIO_USE_RUST)` tuple; never label a local cell as another host/version. For JSON evidence use a producer that emits valid JSON including metadata/results/exit status; do not prepend a text header to JSON. Keep raw logs alongside summarized JSON where useful. Update `phase5-results/INDEX.md` only after reviewing output, metadata, exit code and non-overwrite status; do not claim files are committed.

## 2. Native build setup and paired c3/c8 state

A native-dependent positive run must use the selected interpreter's environment. After reviewing and authorizing a build, from repository root:

```bash
. .venv/bin/activate
python --version
python -m maturin --version
(cd memdio-rs && python -m maturin develop --locked)
python -c 'import memdio_rs_native; print(memdio_rs_native.__file__)'
python - <<'PY'
from tests._parity_native import find_extension
p = find_extension()
print(f"tests._parity_native.find_extension() -> {p!r}")
assert p is not None
PY
MEMDIO_PARITY_REQUIRE=1 python -m pytest -q tests/test_native_python_byte_parity.py
```

Record the actual extension path, interpreter executable/version and build command. Rebuild when Rust implementation, Cargo manifest/lockfile, build config, Python/native binding, or interpreter/ABI changes. A test-only edit does not inherently require a native rebuild, unless it changes the build inputs or observed extension is stale. A rebuilt extension does not establish other matrix cells.

## 3. c1–c3 and c4–c7 matrix runs

- **c1:** run `uv run python memdio-rs/tests/gen_parity_goldens.py --check` from root. It must exit 0 with no drift. Check is non-generating; do not run generator write mode as part of this checklist.
- **c2:** run `(cd memdio-rs && cargo test --locked --test byte_parity)` on the actual host. Store exact host-specific evidence. A Debian/Linux run is not macOS evidence.
- **c3:** with the correct native extension built and import/locator verified, run `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`. Exit 0 required; retain output, skips and warnings as observed.
- **c4/c5/c6/c7:** one local `.venv` invocation proves only that interpreter/host/environment tuple. It does not establish 16 (or 8) OS/Python/rust-mode cells. The expected evidence names are per tuple. Matrix coverage requires the actual matching hosted CI job/artifact or a separately authorized run on that tuple; do not manufacture filenames for unrun cells.

For a local cell, record the real `python -c 'import sys; print(sys.executable, sys.version)'`, OS, and the explicit value of `MEMDIO_USE_RUST`. Run the appropriate command with these environment settings:

```bash
# c4: run once per actual environment; repeat separately for each supported tuple.
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
# c5:
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
# c6:
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
# c7: only the specified opt-out matrix/determinism proof; it is not proof that
# no other test/helper imported or directly loaded native code.
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
```

Set `MEMDIO_USE_RUST` for every cell rather than infer it from an environment default. For the hosted matrix, inspect `.github/workflows/parity.yml` and retain per-job artifacts. Confirm the actual interpreter guard and OS/matrix labels. A `USE_RUST=0` value alone does not prove native code was unused: direct native parity tests may deliberately load it. For a fallback claim use the loader-contract assertions/logs (`tests/test_loader_pipeline_parity.py`) and identify which backend each asserted path exercised. Record skips and fail the criterion if required tests are skipped or expected cell evidence is absent. Expected pattern: c4/c5/c6 each have 2 rust modes × 4 Python minors × 2 OS = 16 actual cell records; c7 has 1 opt-out mode × 4 minors × 2 OS = 8. CI results can substantiate the corresponding target cells, but retain/refer to their exact run/job artifacts and distinguish them from local-only proof requirements in the exit plan.

## 4. c8 isolated native-required negative control

Do not use fixed `/tmp/opencode/p5-c8-*` paths or unconditional `rm -rf`. Create a fresh unique scratch root and home with `mktemp -d /tmp/opencode/p5-c8-s23.XXXXXX`; record it. Copy the full relevant repository configuration and test inputs (including `pyproject.toml`, pytest config, `memdio/`, `memdio_rs/`, all `tests/` helpers and fixtures, and parity vectors); exclude `.git`, `.venv`, Python caches, all `target/` directories, wheels, and installed native extensions. Hash the copied inputs and compare to the reviewed source snapshot. Do not use a repo-wide copied target or wheel. Create a fresh venv with the intended Python and install only the Python test/runtime dependencies needed (`pytest`, `numpy`, `reedsolo`, plus package dependencies if collection requires them); do not build/install the Rust wheel in this red-leg environment.

Sanitize discovery variables on **every** probe and pytest invocation: `env -u PYTHONPATH -u PYTHONHOME -u PYTHONUSERBASE -u VIRTUAL_ENV -u MEMDIO_USE_RUST PYTHONNOUSERSITE=1 HOME="$RED_HOME" PATH="$RED_VENV/bin:/usr/bin:/bin"`. From scratch repo root:

1. Prove `sys.executable` is the scratch interpreter; `importlib.util.find_spec('memdio_rs_native') is None`; `tests._parity_native.find_extension() is None`; and `load_native()` / `require_native()` raises the expected `NativeExtensionRequired` when `MEMDIO_PARITY_REQUIRE=1`. Save output.
2. Run a targeted native-dependent positive-control test with the required flag, e.g. `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5`. It must fail specifically with `NativeExtensionRequired`/“compiled memdio_rs_native extension not found”, not an unrelated collection/import error.
3. Run the whole `tests/test_native_python_byte_parity.py` with `MEMDIO_PARITY_REQUIRE=1`; require nonzero and confirm the failure reason is the expected native-required error. Separately run the relevant test without the require flag and confirm it is skipped by the gate (not an arbitrary error); report the skip. Do not accept any arbitrary nonzero as proof.
4. Pair the negative result with c3 green evidence for the same reviewed source snapshot and interpreter-compatible native build.

The scratch copy/venv creation and dependency install are state-changing; keep them unique and retain logs. Do not clean up automatically. Any cleanup requires separate authorization and may remove only the uniquely named scratch directory created by this run after verifying its exact path.

## 5. c12 Rust verification — all five gates required

Criterion 12 is green **only if all five independent commands exit 0**: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, and `cargo deny check`. No optional tools, skipped steps, partial passes, or “continue despite failure” acceptance. Record each command, exact exit code, stdout/stderr, versions, host and UTC interval. Run sequentially in `memdio-rs`; if a step fails, still capture all later checks separately if safe, but overall c12 remains FAIL/BLOCKED until every required command passes.

Before the run, inspect wrapper environment/config and confirm no concurrent Cargo/rustc build is running. `RUSTC_WRAPPER` can route compilation through an external daemon/cache; a `Broken pipe` is an infrastructure failure, not a Rust diagnostic. Re-run sequentially without concurrent builds, capture the wrapper configuration, and if necessary retry once with the wrapper explicitly bypassed (`RUSTC_WRAPPER= CARGO_BUILD_JOBS=1 cargo clippy ...`) as a diagnostic. Do not hide a real lint: if clippy now reports source warnings, record paths/messages and report them before any source edit. Do not edit source as part of this checklist. Do not alter global Cargo config or kill a daemon without authorization.

Install/availability actions (`rustup component add`, `cargo install`) change toolchain state and require explicit authorization; preferably use the pinned toolchain's required components/tools already provisioned. Before acceptance, verify their `--version` and that commands resolve under the intended toolchain. Capture every command separately with no-clobber evidence handling as in §1. Gate summary:

| Step | Exact command (from `memdio-rs/`) | Required |
|---|---|---|
| fmt | `cargo fmt --check` | exit 0 |
| clippy | `cargo clippy --all-targets -- -D warnings` | exit 0, no warnings |
| tests | `cargo test --locked` | exit 0, retain actual test summary |
| dependencies | `cargo machete` | exit 0 |
| policy | `cargo deny check` | exit 0 |

The current observed retry is **not green**: clippy reports source lints when the Kache rustc wrapper is bypassed, and `cargo deny check` currently rejects `deny.toml`'s `"MIT/Apache-2.0"` license expression as invalid. Record actual rerun findings; do not change source/config under this checklist or report c12 green until the causes are resolved in an authorized task and the full loop reruns cleanly.

## 6. c13 exact-run CI evidence gate

`gh run list --limit 1` is not sufficient. First establish the reviewed immutable target SHA and expected workflow file/hash. Require authenticated `gh`; if unavailable, unauthenticated, run missing, or artifacts inaccessible, c13 is BLOCKED, not green. From repo root:

```bash
gh auth status
gh run list --workflow parity.yml --commit "$EXPECTED_SHA" --json databaseId,headSha,event,status,conclusion,workflowName,url,attempt,createdAt --limit 100
```

Select a run whose `headSha` equals the reviewed `EXPECTED_SHA`, workflow is Parity, and status is completed. Do not silently select another branch/SHA or the newest unrelated run. Fetch full run and job metadata for that run ID:

```bash
gh run view "$RUN_ID" --json databaseId,headSha,event,status,conclusion,workflowName,url,attempt,createdAt,jobs
```

Save the raw JSON to a fresh unique file and validate it with a JSON parser. Retain run ID, exact SHA, workflow name, event, URL, attempt, status/conclusion and every job's name, matrix labels, status/conclusion, URL/steps as available. Compare observed jobs against exactly these 16 unique targets: OS `{ubuntu-latest, macos-latest}` × Python `{3.11,3.12,3.13,3.14}` × rust `{0,1}`. Require exactly one completed successful job per target, no missing/duplicate/failed/cancelled/in-progress target, and no extra job used as a substitute. The red-leg is a step in the designated matrix job, not an extra matrix cell; inspect its logs/step outcome where required. Confirm workflow file at the run SHA implements the expected matrix and guards.

Download the run's uploaded job artifacts/logs with `gh run download "$RUN_ID"` into a fresh unique directory, inspect names and job results, and preserve the resulting inventory under a non-overwriting `phase5-results/ci/<RUN_ID>/` location only after authorization. Build `c13-parity-ci-run.json` as valid JSON containing run metadata, expected and observed target sets, exact job results, artifact inventory, validation verdict, command/tool versions, host and UTC metadata. If the JSON schema cannot embed metadata, place a text sidecar adjacent to the JSON; never put a plain text header before JSON. A run conclusion alone or green check mark is not enough.

## 7. c14 Phase 4 fixture schema and CLI contract

Do not use the nonexistent `aggregate` CLI subcommand or top-level `accuracy` path. The current fixtures store accuracy at `workloads.<short|long>.accuracy`; the four exact inputs are:

- `phase4-results/mac2/results/short/postfix-parity-mac.json`
- `phase4-results/mac2/results/long/postfix-parity-mac.json`
- `phase4-results/a37/results/short/postfix-parity-a37.json`
- `phase4-results/a37/results/long/postfix-parity-a37.json`

Use the direct committed-fixture proof below (no reaggregation). From repository root, capture the output of this exact Python heredoc to a fresh non-existing `phase5-results/c14-phase4-schema-fixture-<UTC>.json`; the script emits valid JSON including command, interpreter, host, UTC, each path/result, exit status and overall verdict. It checks both workload records and absence of flat `accuracy.decode_errors_total`, plus the CLI contract that `run_repeats.py --help` offers options and no `aggregate` subcommand. Any failed assertion yields exit 1 and JSON failure evidence, not a misleading text pass.

```bash
uv run python - <<'PY'
import datetime, json, platform, subprocess, sys
from pathlib import Path
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
paths = [
    ("phase4-results/mac2/results/short/postfix-parity-mac.json", "short"),
    ("phase4-results/mac2/results/long/postfix-parity-mac.json", "long"),
    ("phase4-results/a37/results/short/postfix-parity-a37.json", "short"),
    ("phase4-results/a37/results/long/postfix-parity-a37.json", "long"),
]
results, failures = [], []
for name, workload in paths:
    checks = {}
    try:
        data = json.loads(Path(name).read_text())
        acc = data["workloads"][workload]["accuracy"]
        checks = {
            "python_status_PASS": acc["python"]["status"] == "PASS",
            "rust_status_PASS": acc["rust"]["status"] == "PASS",
            "wrong_fraction_max_zero": acc["wrong_fraction_max"] == 0.0,
            "known_divergences_empty": acc["known_divergences"] == [],
            "python_decode_errors_zero": acc["python"]["decode_errors_total"] == 0,
            "rust_decode_errors_zero": acc["rust"]["decode_errors_total"] == 0,
            "flat_decode_errors_total_absent": "decode_errors_total" not in acc,
        }
    except Exception as exc:
        checks = {"parse_or_schema_error": f"{type(exc).__name__}: {exc}"}
    failed = [k for k, v in checks.items() if v is not True]
    if failed:
        failures.append({"path": name, "failed": failed})
    results.append({"path": name, "workload": workload, "checks": checks,
                    "verdict": "PASS" if not failed else "FAIL"})
help_run = subprocess.run([sys.executable, "memdio-rs/bench/run_repeats.py", "--help"],
                          text=True, capture_output=True)
help_text = help_run.stdout + help_run.stderr
cli = {"command": f"{sys.executable} memdio-rs/bench/run_repeats.py --help",
       "exit_code": help_run.returncode,
       "help_mentions_aggregate_subcommand": "aggregate" in help_text.lower(),
       "verdict": "PASS" if help_run.returncode == 0 and "aggregate" not in help_text.lower() else "FAIL"}
if cli["verdict"] != "PASS":
    failures.append({"path": "memdio-rs/bench/run_repeats.py --help", "failed": ["CLI contract"]})
end = datetime.datetime.now(datetime.timezone.utc).isoformat()
out = {"criterion": 14, "command": "uv run python - <<'PY' (c14 direct fixture schema check)",
       "python": sys.version, "executable": sys.executable, "host": platform.platform(),
       "utc_start": start, "utc_end": end, "fixtures": results, "cli_contract": cli,
       "failures": failures, "exit_code": 1 if failures else 0,
       "verdict": "FAIL" if failures else "PASS"}
print(json.dumps(out, indent=2, sort_keys=True))
sys.exit(out["exit_code"])
PY
```

Preserve the script's stdout as JSON and stderr separately; capture exit status without losing it (see §1). Review that the saved artifact parses as JSON. This direct-fixture approach does not claim reaggregation equality. If a future authorized c14 check instead calls `run_repeats.aggregate(round_docs)`, it must compare the regenerated `accuracy` block exactly to the committed aggregate block in addition to the six field checks and flat-field absence. There is no `aggregate` CLI command.

## 8. c16 manual divergence review

Review the shipped Python/native paths and relevant decisions for the exact stable source snapshot. Record paths reviewed, intentional differences, rationale, approved `decisions.md` entry IDs, and evidence references. A missing decision/evidence reference, unreviewed dirty input, or unresolved divergence is not green. Capture a dated review note; do not alter source/decisions in this step.

## 9. Conservative dependency map after changes

Reassess dependencies from actual diff and test inputs; this map is a floor, not permission to skip affected evidence. Any source/fixture/config/workflow/dependency change invalidates prior evidence that consumes it. Rebuild the native extension when any native build input or ABI/interpreter changes; rerun c3 and affected native-dependent tests. Rerun a fresh matching CI run for any workflow, matrix, source, test, dependency, fixture, or build change that affects c13.

| Changed input | Minimum affected evidence to reassess/rerun |
|---|---|
| Golden generator or golden vectors | c1; c2/c3/c4/c5/c6/c7/c8 and c13 if parity outputs, fixtures, or CI inputs may change. Recheck determinism hashes. |
| Rust source, bindings, Cargo manifest/lock, Rust build config/toolchain | Rebuild native; c2, c3, c4, c5, c6, c7, c8 paired proof, c12; c13 fresh matching SHA. Also c1 if generator's Rust side changes and c14/c16 if relevant. |
| Python implementation (`memdio/`, `memdio_rs/`, encoder/loader) or native locator/helper | c3, c4, c5, c6, c7, c8, plus c9/c10/c11 as relevant; rebuild only if native build inputs/ABI changed; c13 fresh run. Reassess c1, c14, c16 when applicable. |
| Any parity test/helper, pytest config, pyproject/dependencies/lockfile | Every criterion consuming the changed test/config/dependency, typically c3–c8 and c13; regenerate affected cell evidence. Rebuild native only if build inputs or ABI changed. Reassess c1/c9–c11/c14/c16 based on actual dependency. |
| CI workflow/matrix/tool setup/artifact upload | c13 always; inspect actual matrix/artifacts and rerun workflow at reviewed SHA. Reassess c1–c8/c12 if their execution or proof changed. |
| Phase 4 fixture, round file, aggregator code/schema | c14 including exact fixture set/CLI contract; if reaggregation used, compare output accuracy block exactly to committed aggregate. Reassess c16. |
| `PARITY.md` or documented test-set filenames | c15 and c16; c13 only if workflow/test collection changed. |
| `decisions.md` or intentional exception | c16 and any criterion/evidence relying on that decision. |
| Rust formatting/lint/dependency policy config | c12 all five steps; do not count a prior partial run. |

If impact is uncertain, rerun the broader affected criterion set rather than infer independence. Preserve old logs; produce new versioned artifacts and update the index only after review.

## 10. Read-only versus state-changing actions; acceptance

Read-only: status/diff/hash review, version queries, fixture inspection, workflow/run metadata queries, and reading existing evidence. Test/build commands may populate caches/targets; maturin changes the active venv; package installs change environments; scratch copy/venv creation writes unique temp data; CI `gh run download` writes artifacts; evidence capture writes new evidence/index files. Obtain authorization for those actions and accurately list them in the run record. Do not state evidence is committed unless separately verified with `git ls-files`/repository history; presence on disk is not commitment.

Final acceptance requires: stable reviewed input snapshot; all required local commands with exact exits; c4–c7 tuple-level evidence with no fabricated cells; paired causal c8 negative plus c3 positive; c12 all five exit 0; c13 exact immutable SHA and all 16 unique successful jobs plus artifact proof; c14 valid JSON covering all four fixture/workload pairs and CLI contract; c16 completed review. Any missing evidence, skipped required test, stale/unmatched run, nonzero required exit, or incomplete metadata is FAIL/BLOCKED, not PASS.

## References

- `plans/phase5-exit-criteria.md`
- `plans/phase5-ci-evidence-plan.md`
- `plans/review-p5-rerun-checklist-s23.md`
- `.github/workflows/parity.yml`
- `tests/_parity_native.py`
- `memdio-rs/bench/run_repeats.py`

**Status:** Corrected rerun procedure; execution requires stable reviewed inputs and the applicable authorization.  
**Date:** 2026-12-17
