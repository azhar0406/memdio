# Phase 5 — criterion 4 evidence audit (session 23)

**Task:** audit the criterion-4 evidence requirements in `plans/phase5-exit-criteria.md` and the current
c4 evidence status after the source fixes; determine the exact missing/needed artifacts and commands.
**Mode:** read-only. No doc/source/evidence edits; no git-mutating command. The only file written is this
report. Test runs in §4 wrote only to `/tmp/opencode/c4audit/` (no repository cache or source writes).
**Date:** 2026-12-17 04:06–04:08Z · **Branch:** `phase5-parity` @ `64fae9b`.

## 0. Bottom line

| question | finding |
|---|---|
| Criterion-4 requirement as written | one local command, exit 0: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` (`plans/phase5-exit-criteria.md:8`), marked **Local-only** |
| Evidence plan expectation | 16 per-cell files `c4-codec-matrix-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt`, one per CI matrix cell (`plans/phase5-ci-evidence-plan.md:27,57`; `phase5-results/INDEX.md:14`) |
| c4 artifacts on disk | **0 of 16**; no `c4-*` file in `phase5-results/`; `phase5-results/ci/` does not exist |
| Current c4 evidence status | **MISSING / PENDING** — no local record, no CI record; `local-evidence.md` is not c4 evidence (see §3.2) |
| Post-fix source status (audit-only run) | **PASS**: literal command exit 0, `12 passed`, 0 failed, 0 skipped, 12.98 s; `USE_RUST=0` and `=1` also exit 0 with the same 12 tests (§4) |
| Functional blocker to local evidence | **none**: the criterion command is green on the current post-fix tree; evidence generation is an artifact/authorization step |
| Structural blockers | (a) naming: the plan's `<os>` tokens are `ubuntu`/`macos`, this host is Debian/Linux; (b) the 16-cell set needs CI or authorized hosts, and 14 cells are unavailable here; (c) a scope decision (local-only record vs 16-file requirement) is still open (§7) |
| Exact minimum needed now | 1 local evidence file (2 if the `USE_RUST` labels are retained) with a plan-S3 header and exit 0, from this post-fix source state (§5, §6) |

## 1. The criterion as written

`plans/phase5-exit-criteria.md:8`:

> 4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof:
> `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**

What this literally requires:

- **one** invocation of one test file; no cell/OS/Python/rust enumeration in the criterion text;
- `MEMDIO_PARITY_REQUIRE=1` set, from the repository root;
- exit code 0; no skips are mentioned, but the rerun policy requires recording skips and failing if
  required tests are skipped;
- the criterion is **local-only**, so CI is not the producer of record.

Executability note: on this host `python` and `pytest` are **not on `PATH`** (`command -v` fails), and
the repository virtualenv is not active in a fresh shell. The executable equivalent used by the current
evidence set (e.g. c3/c8) and by the rerun checklist is:

```bash
cd /home/node/work/memdio
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
```

The evidence file must state the effective interpreter (`.venv/bin/python`, Python 3.11.2 here) and note
that the literal `pytest` token in the criterion resolves to that venv only when activated.

## 2. What the evidence plan adds (and the open reconciliation)

- `plans/phase5-ci-evidence-plan.md:27` lists c4 as **Local-only** but prescribes
  `c4-codec-matrix-USE_RUST{0,1}-py3<minor>-<os>.txt`, “one file per matrix cell”; the naming block
  (`:52–71`) fixes 16 cells for c4 (`{ubuntu,macos}` × py3.11–3.14 × `USE_RUST{0,1}`), and `:68–70`
  requires every evidence file to begin with the exact command line, tool version, host OS and UTC
  timestamp. (The c4 table cell's wording “16 total across criteria 4/5/6/7” is ambiguous; the
  mapping and presence audits read it as 16 per criterion — 56 files across c4–c7 — which is what
  `INDEX.md` enumerates.)
- `phase5-results/INDEX.md:14` marks c4 **PENDING**, “Matrix cell files, shared run with 5/6/7. Needs
  rerun after source fixes land.”
- `plans/work-p5-evidence-presence-s23.md:17` already measured **0/16 present** (before the current
  reruns; c4 is unchanged).
- The contradiction was already raised in `plans/review-p5-c4-c7-mapping-s23.md` required change 2:
  criteria 4–7 are local-only, but the mapping proposes 56 files manufactured from a single CI
  four-module invocation. The reviewer requires either the required **local** outputs plus clearly
  labelled CI supplemental copies, or a documented authorized change of the requirement. That decision
  is still open and directly determines whether c4 can be closed with 1–2 local files or needs 16.
- `plans/work-p5-c4-c7-mapping-s23.md` §5 records that the latest observed CI parity run failed before
  the locator fix and that the locator is currently modified (uncommitted); no green CI run exists.
  `plans/work-p5-rerun-checklist-s23.md:§3` resolves the practical rule: one local invocation proves
  only that interpreter/host/environment tuple, matrix coverage needs matching CI jobs/artifacts or a
  separately authorized run, and filenames must not be manufactured for unrun cells.

So there are two distinct artifact models:

| model | producers | c4 files needed | state today |
|---|---|---|---|
| criterion-literal / local-only | local `.venv` on this host | 1 (2 if both `USE_RUST` labels are recorded) | producible now; not yet produced |
| plan/INDEX matrix model | 16 CI cells (or authorized hosts) | 16, including `ubuntu`/`macos` names | 0/16; 14 impossible on this host; CI blocked (no `gh`, no green run after the locator fix, 7-day artifact retention) |

## 3. Current status after the source fixes

### 3.1 Source/snapshot facts (measured 2026-12-17 04:06–04:08Z)

| object | value | note |
|---|---|---|
| HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (branch `phase5-parity`) | shared dirty worktree |
| c4 test file | `tests/test_codec_parity_matrix.py`, sha256 `32f66104e24a2f97901e640ae800f3ad3d89f563854cb48c97da6ca4f4ba3383`, git blob `0f4ba10f…`, **clean** (not modified) | 12 tests, §4 |
| golden book | `tests/parity_vectors/codec_vectors.json`, sha256 `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1`, blob `592649b5…`, clean | matches c3's recorded blob |
| signal sidecar | `tests/parity_vectors/signals.bin`, sha256 `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1`, clean | used by R3/R8 rows |
| locator fix | `tests/_parity_native.py`, sha256 `01aacb2c…`, blob `1915606…`, **modified** | c3's snapshot; sys.path locator fix |
| Rust sources | `memdio-rs/src/lib.rs` blob `28a8d760…`, `memdio-rs/src/dsp.rs` blob `bd836147…`, **modified** | match c3's recorded blobs |
| native extension | `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, sha256 `9db3e059…`, mtime 2026-12-17 03:38:16Z | built after the 03:30 source edits; hash equals c3's recorded extension; built by c3's `maturin develop --locked` step |
| interpreter / tools | `/home/node/work/memdio/.venv/bin/python` 3.11.2, pytest 9.2.0, numpy 2.4.6, reedsolo 1.7.0 | `.venv` has **no pip**; versions come from `importlib.metadata` |

The c4-relevant fixes are therefore in place and were exercised by the audit run: the locator
(`tests/_parity_native.py`) is the post-fix version, and the extension was rebuilt after the
`memdio-rs/src/{lib,dsp}.rs` edits. Source hashes still match c3's snapshot, so a c4 record made now
would pair with the c3/c8 evidence.

### 3.2 Existing c4 artifacts

- **No `phase5-results/c4-*` file exists** (`ls phase5-results/c4-*` → 0), and `phase5-results/ci/`
  does not exist.
- `phase5-results/local-evidence.md` (committed; dated 2026-12-13) is **not** c4 evidence: it is
  self-described as “the QA-of-action artifact, not the exit-gate artifact”, it predates the locator
  and source fixes, and it ran a combined five-file pytest (`80 passed`) rather than the criterion-4
  command. It cannot be renamed or cited as c4.
- `phase5-results/INDEX.md:14` still says PENDING; the measured presence is 0/16. The older presence audit
  (`plans/work-p5-evidence-presence-s23.md`) also says 0/16; its c3/c8 timestamp details are stale
  relative to the 2026-12-17 reruns, but its c4 count is still accurate.
- `.cao-tasks/` now contains only `verification/`; the older `20261212-phase5/` directory cited by
  `phase5-report.md` is absent, and there is no c4 narrative deliverable.

### 3.3 Downstream artifacts that depend on c4

- `phase5-results/INDEX.md` and `plans/phase5-ci-evidence-plan.md:34` say c11 needs “a pointer to c4”.
  `phase5-results/c11-no-conditional-ecc-grep.txt` contains no c4 pointer (9 lines, grep only), so
  c11 is incomplete until c4 evidence exists and is cross-referenced.
- Criterion 7 shares the `USE_RUST=0` matrix half (`plans/phase5-exit-criteria.md:11` runs matrix +
  determinism together). A c4 `USE_RUST=0` file alone is **not** c7; c7 needs its own combined run.
- The plan's c4/c5/c6 “shared run” wording means the c4 file set should be produced together with
  c5/c6 (and c7) under one source snapshot; producing only c4 is acceptable for criterion 4 but leaves
  the siblings open and the snapshot pairing to record.

## 4. Audit-only live verification (not saved as evidence)

These runs were executed for this audit only, with `PYTHONDONTWRITEBYTECODE=1` and
`-p no:cacheprovider` to avoid repository writes; outputs are in `/tmp/opencode/c4audit/` (not
`phase5-results/`). They are observations, not the evidence of record.

| run | command (from repo root) | result | UTC |
|---|---|---|---|
| literal criterion | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_codec_parity_matrix.py` | exit **0**, `12 passed in 12.98s`, 0 skipped | 04:06:00–04:06:14Z |
| `USE_RUST=0` (checklist cell form) | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_codec_parity_matrix.py` | exit **0**, `12 passed in 11.45s`, 0 skipped | 04:06:18–04:06:30Z |
| `USE_RUST=1` (checklist cell form) | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=1 .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_codec_parity_matrix.py` | exit **0**, `12 passed in 9.48s`, 0 skipped | 04:06:30–04:06:40Z |
| collect-only | same file | exit 0, 12 tests collected | 04:06Z |

Collected test IDs (12): `test_p_c01_c0_empty`, `test_p_c02_c1_single_byte`, `test_p_c03_c2_block_aligned`,
`test_p_c04_c3_random`, `test_p_c05_c4_clean`, `test_p_c06_c4_corruption`,
`test_p_c06_c4_malformed_rejected`, `test_p_c07_c5_unicode`, `test_p_c08_c6_1mib`,
`test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`,
`test_no_numeric_tolerance_predicates`. The 1 MiB test is included and passed; there were no skips or
errors. The only warning is the pre-existing pytest-asyncio deprecation warning.

**Important measurement:** `MEMDIO_USE_RUST` does **not** change this test. The test file contains no
`MEMDIO_` reference, and its `rust` fixture always calls `require_native()` (native mandatory); the
only `MEMDIO_USE_RUST` mention in `tests/_parity_native.py` is a docstring analogy for the truthy-flag
vocabulary. The `USE_RUST=0/1` runs above are therefore the **same 12 tests** under a different
environment label. This matters for §5 and §7: the two local “cells” are environment records, not
distinct coverage, and they do not prove opt-out/fallback behaviour (that is c7’s loader/determinism
contract).

Repository state after the runs: no new untracked files, `.pytest_cache` unchanged (pre-existing), no
source edits (§8).

## 5. Missing / needed artifacts

### 5.1 Required for criterion 4 under its literal, local-only text

| # | artifact | status |
|---|---|---|
| A1 | one local c4 evidence file with a plan-S3 header and exit 0 from the current post-fix snapshot | **MISSING** (needed) |
| A2 | second local file for the other explicit `USE_RUST` label, if the per-cell policy is retained | **MISSING** (optional under the criterion text; required by the checklist cell form) |
| A3 | `phase5-results/INDEX.md` row updated from PENDING after (A1/A2) exist | **MISSING** (owned by the evidence-inventory owner) |
| A4 | c11 pointer to the c4 evidence (`INDEX.md` and evidence-plan expect it) | **MISSING** |

Content requirements for A1/A2 (plan §3 + the c1/c2/c3 model):

- header: exact command, working directory, host OS/kernel/arch, UTC start/end, exit code;
- tool versions: `.venv/bin/python -VV`, pytest version, numpy and **reedsolo via
  `importlib.metadata.version`** (the package has no `__version__`; `.venv` has no pip);
- environment: `MEMDIO_PARITY_REQUIRE=1`, explicit `MEMDIO_USE_RUST=0` or `=1` (or “unset” for the
  literal run);
- source state: HEAD, `git status --short` (or an equivalent dirty list), and sha256/git-blob IDs for
  `tests/test_codec_parity_matrix.py`, `tests/parity_vectors/codec_vectors.json`,
  `tests/parity_vectors/signals.bin`, `tests/_parity_native.py`, `memdio-rs/src/lib.rs`,
  `memdio-rs/src/dsp.rs`;
- native identity: the loaded extension path + sha256 and its build provenance (`maturin develop
  --locked` from the same snapshot, interpreter ABI tag);
- body: the full pytest output, test summary (12 passed, 0 skipped, duration) and warnings as observed;
- no-clobber: write to a fresh file; do not overwrite existing evidence.

Naming is **not** covered by the plan for a non-CI host: the plan's `<os>` tokens are `ubuntu` and
`macos`, while this host is Debian GNU/Linux 12 on x86_64. A safe proposal that cannot be mistaken for
a CI cell is `phase5-results/c4-codec-matrix-local-USE_RUST{0,1}-py3.11-debian12-x86_64.txt`
(header carries the full tuple). This needs an owner decision because it extends the S3 naming source;
alternatively one file without a rust label, with `USE_RUST` recorded in the header.

### 5.2 Required for the plan/INDEX 16-file model

- **16 cell files** with the plan's exact names. Only **2** are even nominally producible on this host
  (Debian/Linux, Python 3.11.2, `USE_RUST` 0 and 1) and they are behaviourally identical (§4), and
  Debian is not the plan's `ubuntu` token; **14 cells are not producible here**:
  - Python 3.12, 3.13, 3.14 are absent (`/usr/bin` has only 3.11);
  - macOS is absent; a Mac Mini/hosted run would be a separately authorized tuple, and this audit does
    not authorize it;
  - CI is unavailable as a producer here: `gh` is not installed, there is no `phase5-results/ci/`
    directory, and the last observed parity run predates the locator fix (`work-p5-c4-c7-mapping-s23.md`
    §5). CI artifacts also retain only **7 days** (`parity.yml:208,218`, plan wants 90) and the
    workflow runs a single four-file invocation (`parity.yml:106–119`) rather than the literal c4
    command.
- **A scope decision is required** (`review-p5-c4-c7-mapping-s23.md` required change 2): if c4 acceptance
  is the criterion-literal local record, A1/A2 closes it and the 16 files are supplemental CI records;
  if 16 files are a hard requirement, c4 remains **BLOCKED** until a green CI run on the committed
  candidate (after the locator fix) or authorized multi-tuple runs exist — neither is available here.

Per the rerun checklist, **do not fabricate** `py3.12/3.13/3.14` or `macos` files from the local run;
label any CI-derived copies as supplemental and cite the run/job IDs.

## 6. Exact commands and capture recipe (for the evidence-producing chunk)

Prerequisites (read-only checks, then a rebuild only if the extension is older than the sources):

```bash
cd /home/node/work/memdio
.venv/bin/python -VV
.venv/bin/python -m pytest --version
.venv/bin/python -c "import importlib.metadata as m, platform, sys; print(sys.executable); print(platform.platform()); print('numpy', m.version('numpy'), 'reedsolo', m.version('reedsolo'), 'pytest', m.version('pytest'))"
.venv/bin/python -c "from tests._parity_native import find_extension; print(find_extension())"
sha256sum tests/test_codec_parity_matrix.py tests/parity_vectors/codec_vectors.json tests/parity_vectors/signals.bin tests/_parity_native.py memdio-rs/src/lib.rs memdio-rs/src/dsp.rs
git rev-parse HEAD; git status --short
# if needed: (cd memdio-rs && ../.venv/bin/maturin develop --locked)   # requires authorization if it changes the venv
```

Evidence capture (run the block under **bash** for `PIPESTATUS`; adjust the filename only after the
naming decision; `set -o noclobber` refuses to overwrite):

```bash
cd /home/node/work/memdio
OUT=phase5-results/c4-codec-matrix-local-USE_RUST0-py3.11-debian12-x86_64.txt
set -o noclobber
{
  echo "# criterion 4 — codec parity matrix (local evidence)"
  echo "# exact command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py"
  echo "# working dir: /home/node/work/memdio"
  echo "# host: $(uname -srm) ($( .venv/bin/python -c 'import platform; print(platform.platform())' ))"
  echo "# interpreter: $(.venv/bin/python -c 'import sys; print(sys.executable, sys.version.replace(chr(10)," "))')"
  echo "# pytest: $(.venv/bin/python -m pytest --version 2>&1 | head -1)"
  echo "# versions: $(.venv/bin/python -c "import importlib.metadata as m; print('numpy', m.version('numpy'), 'reedsolo', m.version('reedsolo'))")"
  echo "# UTC start: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "# HEAD: $(git rev-parse HEAD)"
  echo "# dirty: $(git status --short | tr '\n' ';')"
  echo "# extension: $(.venv/bin/python -c 'from tests._parity_native import find_extension; print(find_extension())')"
  echo "# extension sha256: $(sha256sum "$(.venv/bin/python -c 'from tests._parity_native import find_extension; print(find_extension())')" | cut -d' ' -f1)"
  sha256sum tests/test_codec_parity_matrix.py tests/parity_vectors/codec_vectors.json tests/parity_vectors/signals.bin tests/_parity_native.py memdio-rs/src/lib.rs memdio-rs/src/dsp.rs
} > "$OUT" || exit 1
set -o pipefail
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py 2>&1 | tee -a "$OUT"
rc=${PIPESTATUS[0]}
echo "# UTC end: $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$OUT"
echo "# exit: $rc" >> "$OUT"
```

Repeat with `MEMDIO_USE_RUST=1` and a second filename only if the per-cell policy is retained. The
literal criterion run omits `MEMDIO_USE_RUST`; record “unset” in the header if that form is used. Keep
the output path outside any existing evidence file and never clobber.

Acceptance check after writing: `grep -E "12 passed" "$OUT"`, `tail -1 "$OUT"` shows exit 0, and the
sha256/HEAD/dirty lines match the run that produced the body. Then update INDEX and the c11 pointer in
the owning task.

## 7. Decisions / blockers (not resolved by this read-only audit)

1. **Local naming extension.** The plan's `<os>` vocabulary has no Debian/`linux` token. Decide whether
   to file the local record as `c4-codec-matrix-local-USE_RUST{0,1}-py3.11-debian12-x86_64.txt` or to
   amend the naming source. Without a decision the run can be produced but not filed under a
   plan-conforming name.
2. **Scope: local-only record vs 16-file requirement.** `review-p5-c4-c7-mapping-s23.md` required
   change 2 remains open. Recommendation for the owner: treat the criterion-literal local file(s) as
   the c4 evidence of record (the exit criterion is explicitly local-only) and label CI cell captures
   as supplemental; if 16 files remain mandatory, mark c4 **BLOCKED** pending a green CI run or
   authorized multi-tuple runs.
3. **`MEMDIO_USE_RUST` is inert for c4.** Do not claim the two local mode files prove distinct
   coverage; record them as environment labels (the test always requires native). Criterion 7 is a
   separate combined matrix+determinism proof.
4. **Stable snapshot for final acceptance.** The worktree is shared and dirty (locator and Rust
   sources modified, extension rebuilt locally). The c4 evidence must record HEAD/dirty state/hashes
   and be regenerated if any input changes; final acceptance may require the committed candidate and
   extension build provenance, consistent with the C1–C3 reviews.
5. **CI cells unavailable here.** No `gh`, no `ci/<run-id>/` artifacts, last parity run predates the
   locator fix, and retention is 7 days. CI-produced c4 cells cannot be created or verified on this
   host.
6. **Downstream ownership.** INDEX update and the c11 c4-pointer are evidence/doc edits outside this
   audit's read-only scope; c7 and c5/c6 remain separately missing.

## 8. Verification appendix (audit evidence)

- Commands and outputs: `/tmp/opencode/c4audit/collect.txt` (12 tests), `c4_literal.txt`
  (sha256 `0bb6337b…`, exit 0), `c4_rust0.txt` (`108502db…`, exit 0), `c4_rust1.txt`
  (`047b3c7d…`, exit 0); timestamps in §4.
- Repository writes by the audit: none. Runs used `PYTHONDONTWRITEBYTECODE=1` and
  `-p no:cacheprovider`; `git status` after the runs showed only the pre-existing modified files
  (`tests/_parity_native.py`, `tests/test_codec_determinism.py`,
  `tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py`,
  `tests/test_parity_native_locator.py`, plus the Rust sources and plans), no new untracked files.
- Evidence-directory state: `ls phase5-results/c4-*` → no matches; `phase5-results/ci/` absent;
  `phase5-results/INDEX.md:14` reads PENDING; `phase5-results/c11-no-conditional-ecc-grep.txt` has no
  c4 pointer.
