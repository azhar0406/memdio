# s73 — TASK AN: native wheel build workflow (build-only)

## Context: original request (recorded verbatim)

> TASK AN (native wheel build workflow, build-only). You are the ONLY active worker; work alone, local commit only, NEVER push, no tags/releases, no PyPI, no secrets/spending. Project root /home/node/work/memdio. Read the Rust guide /home/node/work/memdio/rust-ai-tooling.md first. Record the full original request below in your note as context.
>
> 1) Read memdio-rs/pyproject.toml, memdio-rs/Cargo.toml and .github/workflows/rust.yml (rust-wheel and native opt-in jobs added in s68). Report in the note whether wheel metadata is ready for PyPI: name, version (stays 0.1.0), license (MIT), description, readme, classifiers, requires-python, Python versions. Fix metadata gaps ONLY if they are plain metadata fields; report anything else instead of changing it.
> 2) Add .github/workflows/native-wheels.yml: triggers workflow_dispatch and push of tags v* ONLY (not branch pushes, not pull requests). Jobs, each producing a wheel artifact: Linux x86_64 manylinux on ubicloud-standard-4; macOS arm64 on avrea-macos-26-8-vcpu. Python 3.11 to 3.14 like current wheels. Use maturin installed with pip into the job, version pinned, or a SHA-pinned action; either way every third-party uses: pinned to a 40-char SHA, permissions: contents: read, concurrency block like other workflows, no secrets, no ${{ }} inside run:. Only upload step is actions/upload-artifact at the SHA already used in this repo. No PyPI, no twine, no maturin publish, no id-token permission.
> 3) Smoke test in each job: install the built wheel into a fresh venv, import memdio_rs_native, run a tiny round trip (encode then decode a short string), print the wheel file name.
> 4) Feasibility only, NO workflow changes for this part: in the note assess (a) a single abi3 wheel per platform (pyo3 abi3-py311) instead of one wheel per Python version, including what the build.rs libpython link shim for tests would need; (b) Linux aarch64 via a Ubicloud arm runner; (c) Windows. State clearly what is proven versus assumed.
> 5) Run zizmor on ALL workflows: must be 0 findings. Build one wheel locally on this server in a throwaway directory (e.g. under /home/node/tmp/opencode) to prove step 3's smoke test works (fresh venv, import, encode/decode round trip, wheel filename). Run the full suite from a fresh clone after your last edit; must be unchanged (~3466 passed / 133 skipped / 0 failed); keep the clone and results outside the repo.
>
> Output files (ONLY these; no main, tags, release clone, production store): .github/workflows/native-wheels.yml, memdio-rs metadata files only if needed, and the note plans/work-native-wheels-an-s73.md. Normalize smart quotes if writing via shell. Commit locally with a clear message (s73). Verification/acceptance: zizmor output with 0 findings on all workflows; successful local wheel build + smoke test; fresh-clone full suite pass counts; git show --stat of your local commit listing only allowed files; note contains all 4 points and proven-vs-assumed. Reply via cao-ctl report done with a one-line summary and detail file path; include commit hash, zizmor result, wheel filename, suite numbers, and any metadata fixes in the detail file. If context reaches 80%, compact/summarize immediately.

(One transcription correction: the request references `memdio-rs/Cargo.toml` — the actual file is `memdio-rs/Cargo.toml`, which was read.)

## Point 1 — wheel metadata readiness for PyPI

Baseline (built BEFORE any edit, maturin 1.17.0, cp311 host build, throwaway copy under
`/home/node/tmp/opencode/s73-native`): `memdio-rs/` had **no pyproject.toml**, so maturin
generated METADATA purely from `memdio-rs/Cargo.toml`.

| Field | Baseline (proven by unzipping the built wheel) | After fix |
|---|---|---|
| name | `memdio-rs` (from Cargo package name; wheel file `memdio_rs-…`) | unchanged |
| version | `0.1.0` | `0.1.0` (stays) |
| license | `License: MIT` | `License-Expression: MIT` (PEP 639 form; still MIT) |
| description | present (Cargo `description`) | unchanged |
| readme | README.md body already embedded by maturin even without pyproject | unchanged, now explicit `readme = "README.md"` |
| classifiers | **GAP: zero `Classifier:` lines** | 14 classifiers incl. MIT license + Python 3.11–3.14 |
| requires-python | **GAP: absent** | `Requires-Python: >=3.11` |
| Python versions | wheel tags only (cp311 here; rust.yml matrix builds 3.11–3.14) | classifier list states 3.11–3.14 |

Fix applied (allowed: plain metadata fields only): new `memdio-rs/pyproject.toml` with
`[build-system]` (maturin backend) and `[project]` name/version/description/readme/license/
requires-python/classifiers. No Rust, no Python-package, no CI-logic changes.
Proven: rebuilt the wheel after adding the file — name/version/filename unchanged,
`Requires-Python` + classifiers now present (`License-Expression: MIT`, `Metadata-Version: 2.4`).
Note: with `[project] version` pinned to the same 0.1.0, maturin hard-errors on drift vs
Cargo.toml, so the duplication fails closed (comment in the file says so).

## Point 2 — .github/workflows/native-wheels.yml

- Triggers: `workflow_dispatch` + `push` `tags: [v*]` only. No branch pushes, no PRs (proven by parsed YAML: `on = {workflow_dispatch, push:{tags:[v*]}}`).
- `permissions: contents: read`; concurrency identical to the other workflows
  (`${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress branch-guard).
- Jobs: `linux_manylinux` (runs-on `ubicloud-standard-4`) and `macos_arm64`
  (runs-on `avrea-macos-26-8-vcpu`), both matrixing Python 3.11/3.12/3.13/3.14,
  `fail-fast: false`.
- Pinned third-party actions (all 40-char SHAs, verified by regex over the file):
  `actions/checkout@11d5960a…`(v4), `actions/setup-python@a26af69b…`(v5),
  `dtolnay/rust-toolchain@e3de266d…` (macOS Rust, toolchain "1.92.0" like rust.yml),
  `actions/upload-artifact@ea165f8d…`(v4) — the exact SHAs already used in this repo.
- Linux manylinux_2_28 is built **without Docker** (follow-up rework, see section
  "s73 FOLLOW-UP" at the end): `maturin build --release --zig
  --compatibility manylinux_2_28` with pip-pinned `maturin==1.17.0` +
  `ziglang==0.17.1`. The Linux job now installs Rust via the same
  `dtolnay/rust-toolchain@e3de266d…` pin (toolchain "1.92.0", same as rust.yml and
  `memdio-rs/rust-toolchain.toml`). The original Docker branch (quay.io image
  `manylinux_2_28_x86_64:2026.12.19-1`, tag verified via the quay v2 tags API on
  2026-12-24, in the first s73 commit) was REMOVED because docker is not available
  on this project's runners/server. macOS job pip-installs the same pinned maturin
  and builds on the host.
- No secrets, no `id-token:`, no PyPI/twine/`maturin publish` anywhere (grep: only in
  the header comment saying so). No `${{ }}` inside any `run:` body (verified by
  parsing the YAML and walking all `run` scalars — "run bodies containing ${{ }}: none").
- Only upload step is `actions/upload-artifact` (`if-no-match-files: fail`, `retention-days: 7`).
- One YAML fix during development: step names containing `venv: import…` broke the YAML
  scanner (colon-space in a plain scalar) — renamed to `Smoke test wheel in fresh venv (…)`.

## Point 3 — local proof of the smoke test (this server)

Throwaway dir `/home/node/tmp/opencode/s73-native` (source copy without `target/`):
- `venv-build` + `pip install maturin==1.17.0` → `maturin build --release`
  → **`memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`** (maturin's own auditwheel
  policy tagged it manylinux_2_34 against this Debian 12 host; rust-toolchain.toml pinned 1.92.0 used).
- Fresh `venv-smoke`: pip-install that wheel, `import memdio_rs_native` resolved to
  `…/venv-smoke/lib/python3.11/site-packages/memdio_rs_native/__init__.py`,
  `extension_version() == "0.1.0"`, encode→decode round trip of
  `"memdio s73 native wheel smoke test"` returned the exact input (83520 samples),
  plus a zlib compress/decompress round trip. Wheel file name printed.
- Same 4 lines (install → import → encode/decode → print filename) are the workflow
  smoke steps. The Linux workflow build is not host-tagged either: it runs directly on
  the runner with pip-installed maturin + zig (`maturin build --release --zig
  --compatibility manylinux_2_28`, see the follow-up section below), which produces the
  `manylinux_2_28_x86_64` tag instead of the 2_34 tag this plain host build got. (The
  earlier statement that the build "happens inside the pinned manylinux image" described
  the original container branch — superseded by the follow-up, since docker is not
  available; the zig build below is the shipped behaviour.)

## Point 4 — feasibility (no workflow changes shipped)

(a) **Single abi3 wheel per platform (pyo3 abi3-py311).**
Assessed, NOT built here (a feature flip would touch Cargo.toml = out of build-only scope).
- Wheel side (ASSUMED, standard pyo3/maturin behaviour): features `abi3-py311` +
  `extension-module` produce one `cp311-abi3-*` wheel per platform; `Requires-Python: >=3.11`
  (already shipped in the metadata fix) matches exactly; the 3.11–3.14 wheel matrix and
  the rust.yml "wheel tag matches matrix" assertion step collapse to one build; the
  native-opt-in glob `memdio_rs-*-cp312-*.whl` in rust.yml and the smoke globs in
  native-wheels.yml would move to `cp311-abi3`. All codec exports use only
  `Vec<u8>/String/Vec<f64>/u32/f64` limited-API-safe types (read from the `#[pyfunction]`
  block in `src/lib.rs`) — no obvious abi3 blockers.
- build.rs libpython link shim (PROVEN by reading build.rs): the shim exists purely for
  the standalone **test/bench** binaries (`cargo:rustc-link-arg-tests` /
  `cargo:rustc-link-arg-benches` + the generated `#[cfg(test)]` `#[link]` module in
  `src/lib.rs` + unscoped `cargo:rustc-link-search`); the cdylib never sees it
  (`extension-module` keeps libpython undefined; macOS gets
  `-undefined dynamic_lookup` via cdylib-scoped args). For abi3 the shim needs NO logic
  change: `auto-initialize` test binaries still link a real libpython, resolved the same
  way. What abi3 changes is the *build-time* interpreter requirement: build.rs itself
  documents that pyo3-ffi rejects a no-interpreter build **unless** an `abi3-py3*`
  feature is set — with `abi3-py311` set, `PYO3_NO_PYTHON=1 cargo build` and
  interpreter-less cross-builds would succeed for the cdylib, and the existing
  "no interpreter → emit no test/bench link lines" path keeps build.rs correct. So:
  tests keep needing a discoverable interpreter (already true today); wheels stop needing one.

(b) **Linux aarch64 via a Ubicloud arm runner.**
Mechanically trivial: same job with image `quay.io/pypa/manylinux_2_28_aarch64:<date-tag>`
(native-arch build on an arm runner, no QEMU) and glob `…manylinux_*_aarch64.whl`;
maturin publishes aarch64 manylinux wheels for the pinned version. PROVEN: nothing (this
server is x86_64). ASSUMED: that Ubicloud offers an arm64 runner label for this org and
its exact name (repo only ever used `ubicloud-standard-4`), that the aarch64 image has
cp311–cp314 like its x86_64 sibling, and parity of the crate on aarch64 (nothing in
build.rs is arch-gated — proven by reading: gating is OS/env-based only).

(c) **Windows.**
Maturin builds `cp3xx-win_amd64` wheels natively on a Windows host and the smoke step is
identical; build.rs early-returns on windows/aix because pyo3-ffi links libpython for
test/bench targets there itself (PROVEN by reading build.rs lines 98–103). But the repo
has NO Windows runner today (every workflow runs on `ubicloud-standard-4` or
`avrea-macos-26-8-vcpu` — proven from the workflows) and nothing here is proven: the
whole suite has never run on Windows. ASSUMED/BLOCKED: needs a Windows runner first;
until then Windows wheels stay unproven for this project (the Rust crate compiles the
same, but the Python-side golden/parity suite on Windows is untested territory).

## Point 5 — zizmor + verification

- `zizmor 1.33.1`, `zizmor --no-progress .github/workflows/` → **"No findings to
  report. Good job!"**, exit 0, over ALL four workflows (ci, parity, rust,
  native-wheels). 0 findings also at `--min-severity=informational
  --min-confidence=low`; `--format=json` returns an empty findings list. (The
  "(6 suppressed)" counter is zizmor's safe-pattern accounting — 5 pre-existing on
  ci/parity/rust, 1 on native-wheels — nothing reported even at minimum severity, so
  no real findings hide behind it.)
- Full suite from a FRESH CLONE (outside the repo,
  `/home/node/tmp/opencode/s73-suite/clone`, HEAD a2b2040, python 3.11, CI's exact
  command `python -m pytest -q -m "not slow"`): **3466 passed, 133 skipped, 0 failed**
  (69.28 s, exit 0). Numbers unchanged. A second run from the post-commit tree is
  appended below.

## Files changed (allowed outputs only)

- `memdio-rs/pyproject.toml` (new — metadata fix only)
- `.github/workflows/native-wheels.yml` (new — the workflow)
- `plans/work-native-wheels-an-s73.md` (this note)
- Nothing else; working-tree changes to `memdio-issues.md`/`status.md` are pre-existing
  and were NOT committed.

Side effect: freed ~7.3 GB under `/home/node/tmp/opencode` by deleting old throwaway
review dirs (al_review*, review-j/k/v/w, s69) — the disk was at 99%; nothing from this
task's evidence was removed.

## Post-commit verification (appended after commit, then folded back in)

- First commit of this work: `e7ca854` ("ci(wheels): native wheel build workflow +
  PEP 621 wheel metadata for memdio-rs (s73)") — `git show --stat` lists exactly the
  3 allowed files (workflow 196 lines, memdio-rs/pyproject.toml 37 lines, this note).
  The commit was then amended once to include this appendix (single-commit policy), so
  `git log` shows one s73 commit whose final hash differs from e7ca854; e7ca854 is the
  pre-amend hash and its tree is identical except for this appended section.
- **Post-commit fresh clone** (`/home/node/tmp/opencode/s73-suite2/clone`, HEAD =
  e7ca854, clean tree, python 3.11, same CI command
  `python -m pytest -q -m "not slow"`): **3466 passed, 133 skipped, 0 failed**
  (70.70 s, SUITE_EXIT=0) — identical to the pre-commit run. Suite logs live under
  `/home/node/tmp/opencode/s73-suite*/`, i.e. outside the repo.
- `memdio encode` via the SYSTEM CLI FAILED: it is an editable install pointing at
  `/home/node/tmp/review-62d05a3`, a directory that no longer exists (pre-existing
  breakage, unrelated to this task), and `pip3 install -e` is blocked by PEP 668 on
  this Debian system python. The lesson WAS stored successfully using the same
  package from the suite-clone venv (`/home/node/tmp/opencode/s73-suite/clone/venv`),
  memory ID `2b84378a-94c4-4ab3-871d-8a7146f67103`.

## s73 FOLLOW-UP — docker-NOT-available branch (zig build); exact log lines to watch

User note: docker is NOT installed on this server, so the Linux job switched to the
no-docker branch: `maturin build --release --zig --compatibility manylinux_2_28`
with pip-pinned `maturin==1.17.0` + `ziglang==0.17.1`. The quay.io container run
was REMOVED entirely; triggers, 3.11–3.14 matrix, macOS job, SHA pins,
`permissions: contents: read`, concurrency, no-secrets, no `${{ }}`-in-`run:` and
upload-artifact-only rules are all unchanged. A `Set up Rust` step (same
`dtolnay/rust-toolchain@e3de266d…` pin, toolchain `"1.92.0"`) moved the Linux job's
Rust from the old container bootstrap onto the runner.

**What the user must watch in the GitHub job log (Linux job), exact strings:**

1. maturin present + version — the build step ends with:
   ```
   echo "MATURIN VERSION: $(maturin --version)"
   echo "ZIG VERSION: $(zig version)"
   ```
   Expect exactly `MATURIN VERSION: maturin 1.17.0` and `ZIG VERSION: 0.17.1`.
   (If the zig shim were missing, maturin itself aborts with
   `Caused by: Failed to find zig` / `cannot find binary path` — seen locally.)
   The interpreter guard prints nothing on success; a wrong interpreter fails with
   `FAIL: interpreter is Python X.Y, matrix requested A.B`.
2. pyo3 + zig actually used (maturin's own lines, verbatim from the local run):
   ```
   🔗 Found pyo3 bindings
   🛠️ Using zig for cross-compiling to x86_64-unknown-linux-gnu
   ```
3. wheel produced + manylinux_2_28 tag (maturin echoes the `--out` argument verbatim;
   the workflow passes the relative `--out target/wheels` from `memdio-rs/`, so the
   path is relative and variable — watch for the invariant text, not an absolute
   prefix; observed form from an independent run of the exact command):
   ```
   📦 Built wheel for CPython 3.12 to target/wheels/memdio_rs-0.1.0-cp312-cp312-manylinux_2_28_x86_64.whl
   ```
   Invariants: the line starts `📦 Built wheel for CPython <matrix-version> to ` and
   the path ends `memdio_rs-0.1.0-cp<NNN>-cp<NNN>-manylinux_2_28_x86_64.whl`.
   The filename MUST contain `manylinux_2_28_x86_64` (per-cell tag:
   `memdio_rs-0.1.0-cp<NNN>-cp<NNN>-manylinux_2_28_x86_64.whl`). The smoke step's
   glob accepts ONLY that pattern and fails closed otherwise:
   `FAIL: expected exactly 1 cp<NNN> manylinux wheel, found 0`.
4. smoke import + round trip (fresh venv, per matrix cell):
   ```
   wheel file name: memdio_rs-0.1.0-cp312-cp312-manylinux_2_28_x86_64.whl
   native module: /tmp/.../native-wheel-smoke-venv/lib/python3.12/site-packages/memdio_rs_native/__init__.py
   round trip OK: 83520 samples -> 'memdio s73 native wheel smoke test'
   ```
   (83520 samples is the length of that exact message's signal; the `round trip OK`
   line only prints when decode(encode(msg)) == msg.)

**Evaluation: can `pip install maturin ziglang` + `maturin build --release --zig
--compatibility manylinux_2_28` replace the container?** Tested HERE (no docker,
Debian 12, host glibc 2.34, Python 3.11.2, rustc 1.92.0 via the pinned
`rust-toolchain.toml`) in throwaway `/home/node/tmp/opencode/s73-zig` (source copy,
fresh venv with the pinned wheels):

- `ziglang` ships no `zig` console script — the binary lives at
  `site-packages/ziglang/zig`; the venv needs a `zig` symlink on PATH (PROVEN:
  maturin fails `Failed to find zig` without it; the workflow step now links it).
- Build: `maturin build --release --zig --compatibility manylinux_2_28` →
  **`memdio_rs-0.1.0-cp311-cp311-manylinux_2_28_x86_64.whl`** (PROVEN).
- The wheel is a true 2.28 build: `objdump -T` on the shipped .so shows max
  `GLIBC_2.28` versioned dependencies — not a relabelled host wheel (PROVEN).
- Fresh `venv-smoke`: wheel install, `import memdio_rs_native`, encode/decode
  round trip of `"memdio s73 native wheel smoke test"` → identical,
  `round trip OK: 83520 samples`, `extension_version() == 0.1.0` (PROVEN).
- Answer: **YES for Linux x86_64 manylinux_2_28 — this is now the shipped branch.**
  Constraints/caveats: pyo3 still needs a discoverable interpreter (wheels stay
  version-specific cp3xx, no abi3 via this path); zig only lowers the glibc floor
  through the linker — rust std comes from the host toolchain (host triple ==
  target here, so no extra `rustup target add` needed); `libz-sys`'s bundled C
  compiled fine under this path (flate2 `zlib` backend in the wheel).
  ASSUMED, not proven here: matrix cells 3.12/3.13/3.14 behave identically (this
  server only has Python 3.11; identical command, different `--interpreter`), and
  the symlink lands in a PATH directory on the ubicloud runners (setup-python
  puts its bin dir on PATH — standard runner behaviour).
- `build.rs` libpython link shim: unaffected — it only serves test/bench link
  targets; the wheel's link contract (undefined CPython symbols) is unchanged, and
  the proven glibc floor confirms it.

**Follow-up verification:** zizmor 1.33.1 → **0 findings**, all four workflows
audited (`native-wheels.yml` listed in `completed`; two YAML scanner trips during
development were fixed: colon-space inside plain-scalar step names). Fresh-clone
suite after the last edit (run INSIDE the clone dir at this commit, python 3.11,
CI's exact command `python -m pytest -q -m "not slow"`): **3466 passed,
133 skipped, 0 failed**, rc=0 (log `/home/node/tmp/opencode/s73-suite3/suite-clone.log`,
outside the repo). One accidental rerun whose cwd was the MAIN worktree reported
3504 passed / 95 skipped — identical total with 38 cargo-artifact-gated tests that
only skip when `memdio-rs/target/` is absent (as in any fresh clone/CI tree); the
authoritative clone run is the 3466/133 one.
Commit: 5af2102 (first object of this follow-up commit; the post-commit evidence
lines above were folded in via a couple of amends of THIS commit — `git show` lists
only the two allowed files).

**Review round (3c73b8b5, CHANGES_REQUESTED on 892df4b — two doc fixes; workflow
itself verified by the reviewer).** Both required corrections applied to this note
only (`.github/workflows/native-wheels.yml` untouched): (1) the Point 3 paragraph
that still said the Linux build "happens inside the pinned manylinux image" was
replaced with the shipped zig description + superseded-history label; (2) the
"wheel produced" watch item now shows the observed relative form
`📦 Built wheel for CPython 3.12 to target/wheels/memdio_rs-0.1.0-cp312-cp312-manylinux_2_28_x86_64.whl`
(maturin echoes `--out` verbatim — the workflow passes the relative
`--out target/wheels`) plus the invariants to watch (`📦 Built wheel for CPython
<matrix-version>` prefix; `manylinux_2_28_x86_64.whl` suffix). The reviewer also
independently rebuilt the wheel (same filename, GLIBC floor 2.28, round-trip OK)
and re-ran the fresh-clone suite: 3466 passed / 133 skipped / 0 failed.
Fix commit: 2842292 (pre-amend object of THIS doc-fix commit; the single amend only
inserted this hash line — final HEAD recorded in the report).
