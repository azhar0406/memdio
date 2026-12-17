# P5-C12 evidence header check — fix 2 (session 24)

**Task:** repair the two required changes in `plans/review-p5-c12-evidence-header-check-fix-s24.md`
(CHANGES_REQUESTED) against `plans/work-p5-c12-evidence-header-check-fix-s24.md`.
**Mode:** READ-ONLY. Only this report file was written. No evidence, source, plan or Git file was
modified; no build, no benchmark, no network, no commit. Version strings were read with
`--version` from `memdio-rs/` (so the `rust-toolchain.toml` pin resolves).
**Capture:** 2026-12-17T08:39Z–08:41Z, branch `phase5-parity`.
**HEAD at capture:** `b413cdf88b9412a5afdcad59d0c543b6a8515db1`; the evidence loop itself records
HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (dirty worktree).

**Verdict:** the recorded toolchain and exit facts still reproduce, but the prior report cited the
wrong raw directory for the 07:46 loop and overstated header/replayability conformance. Corrected:
the loop’s raw directory is `c12-raw-final-s24-fix2/`; the 07:47 `c12-raw-final-s24-toolchain-fix/`
is a **separate later capture**; neither has a `chain.log`; the S3 per-file “must begin with” header
contract is **not met by any file** (only collective coverage exists); and the loop’s working
directory claim conflicts with its root-relative pytest path, so exact bit-for-bit replay cannot be
claimed without contemporaneous provenance.

---

## 0. Review closure map

| Required change (review) | Closed in |
|---|---|
| 1. Correct citations and separate the two pinned-toolchain runs; no `chain.log` claim; individual exits vs independent chain exit; scope to recorded historical runs | **§1** |
| 2. Correct S3 header-conformance and replay claims: per-file “must begin with”, actual header contents, primary vs supporting files, 07:46 cwd/pytest inconsistency, no inferred failure, provenance requirement | **§2** |

---

## 1. The two pinned-toolchain runs, correctly separated

### 1.1 The 07:46 criterion-12 loop and its raw directory

`phase5-results/c12-rust-verification-loop.txt` (107 lines, `C12-VERDICT=PASS`) is the criterion-12
verification artifact. Its own “RAW LOGS (non-clobber)” block cites:

```
# RAW LOGS (non-clobber): phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log
#   plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC.
```
(loop L99–100)

`phase5-results/c12-raw-final-s24-fix2/` actually contains exactly that set (no `chain.log`), and its
`results.tsv` has **seven rows** that match the loop’s result block (L63–69) row for row:

| step | start | end | exit |
|---|---|---|---:|
| fmt | 07:46:04Z | 07:46:05Z | 0 |
| clippy | 07:46:05Z | 07:46:07Z | 0 |
| test | 07:46:07Z | 07:46:08Z | 0 |
| machete | 07:46:08Z | 07:46:08Z | 0 |
| deny | 07:46:08Z | 07:46:09Z | 0 |
| maturin | 07:46:09Z | 07:46:10Z | 0 |
| pytest | 07:46:10Z | 07:46:11Z | 0 |

`fix2/versions.txt` is the seven-line 1.85.0 set used by the loop header (L39–46); `fix2/start_utc.txt`
= `2026-12-17T07:45:57Z`, `fix2/end_utc.txt` = `2026-12-17T07:46:11Z`. That directory does **not**
carry host/OS or an explicit UTC field inside `versions.txt` — those exist only in the loop header
(host L48–51, versions L39–46, per-step UTC L62–69). The loop itself was generated 07:46:29Z
(L104).

### 1.2 The 07:47 toolchain-fix capture is a separate, later run

`phase5-results/c12-raw-final-s24-toolchain-fix/` is a **second capture**, not the loop’s raw log
directory:

- `start_utc.txt` = `2026-12-17T07:47:22Z`, `end_utc.txt` = `2026-12-17T07:47:48Z` — after the loop
  finished at 07:46:11Z.
- `results.tsv` has **six rows** (`fmt`, `clippy`, `test`, `machete`, `deny`, `pytest_native`) with a
  fifth **command** column, recorded 07:47:44–07:47:48Z.
- Its `versions.txt` is richer: `branch`, `head=64fae9b…`, `utc_start=07:47:22Z`, `host=…`,
  `os=Debian GNU/Linux 12`, **`pwd=/home/node/work/memdio`**, the full toolchain set and
  `toolchain=1.85.0-… (overridden by memdio-rs/rust-toolchain.toml)`.
- It also holds the native rebuild provenance used elsewhere (`maturin-build.log` 559 B,
  `maturin-build.rc` = `0`, `native-provenance.txt` with `utc=2026-12-17T07:47:38Z`).

**Relationship:** same repository, same pinned 1.85.0 toolchain and same HEAD `64fae9b`, but a
**different execution**: the loop ran 07:46:04–07:46:11Z from its own harness; the toolchain-fix
capture ran 07:47:44–07:47:48Z, rebuilt the extension, and recorded a root-relative pytest
invocation. They must not be described as one run or as “the loop and its raw dir”.

### 1.3 `chain.log`: only the 04:35 capture has one

Correction to the prior report’s “both raw directories contain `chain.log`”:

| directory | `chain.log`? | `chain_meta.txt`? | recorded exits |
|---|---|---|---|
| `c12-raw-final-s24-fix2/` (07:46 loop) | **no** | no | seven per-step exits in `results.tsv`; loop verdict |
| `c12-raw-final-s24-toolchain-fix/` (07:47) | **no** | no | six per-step exits in `results.tsv` |
| `c12-raw-final-s24/` (04:35, pre-fix) | **yes** (10,217 B) | **yes** | five steps + `chain_all_five`; `chain exit=0 start=… end=…` |

The 04:35 capture has an **independently recorded chain exit** (`chain_meta.txt`: `chain exit=0
start=2026-12-17T04:35:39Z end=2026-12-17T04:35:43Z`; `chain_all_five` row in `results.tsv`; raw
`chain.log` output). The 07:46 and 07:47 captures have **individual recorded zero exits only**; their
aggregate statements are the loop’s `C12-VERDICT=PASS` (a composite verdict) and, for 07:47, the
absence of any chain-exit record. The prior sentence “the criterion-12 gate (exit 0 for the
five-step chain) is satisfied” therefore conflated the 04:35 chain record with the later captures and
is corrected: the 1.85.0-pinned captures show per-step exit 0 for every recorded step; the only
separate chain-exit record belongs to the earlier 1.100.1 capture.

### 1.4 Historical scope

The loop header pins HEAD `64fae9b`, a **dirty worktree** with MSRV/lock/test-source edits (L2–3),
and 12 input hashes (L25–37). At this capture all 12 listed input hashes still match the current
tree, and live `--version` probes from `memdio-rs/` return the recorded 1.85.0 set — but **no run was
performed in this audit** and current HEAD is `b413cdf`. The pass is therefore scoped to the
**recorded historical runs and inputs**, not a current-tree validation.

---

## 2. S3 header conformance and replayability

### 2.1 The contract (exact text)

`plans/phase5-ci-evidence-plan.md` L73–75:

> “Every evidence file must begin with: the exact command line, the tool version
> (`python --version` / `cargo --version` / `rustc --version`), the host OS, and the UTC timestamp —
> so a later reader can re-run it bit-for-bit.”

This is a **per-file, at-the-beginning** requirement. Fields distributed across a set of files do not
satisfy it.

### 2.2 What each file actually contains

| file | begins with | command line | tool versions | host OS | UTC | verdict |
|---|---|---|---|---|---|---|
| `c12-rust-verification-loop.txt` (primary composite) | `# CRITERION-12 …` title | yes, L53–60 (mid-file) | yes, L39–46 | yes, L48–51 | yes, L62–69, generated L104 | contains all four fields, **not at the beginning**; closest to the intent but not literal conformance |
| `c12-raw-final-s24-fix2/versions.txt` | `rustc 1.85.0 …` | no | yes | no | **no** (start/end only in sibling files) | not conformant |
| `c12-raw-final-s24-fix2/results.tsv` | `fmt<TAB>…` data row (no header) | **no** (step names only) | no | no | per-row timestamps | not conformant; no commands |
| `c12-raw-final-s24-fix2/*.log` (7 files) | tool output (e.g. `   Compiling …`); `fmt.log` is empty | no | no | no | no | supporting raw output only |
| `c12-raw-final-s24-toolchain-fix/versions.txt` | `branch=phase5-parity` | no | yes | yes (`host=`, `os=`) | yes (`utc_start=`) | 3/4 fields, no command; begins with `branch=` |
| `c12-raw-final-s24-toolchain-fix/results.tsv` | `fmt<TAB>…` data row (no header) | yes, 5th column | no | no | per-row timestamps | commands + exits, no versions/host |
| `c12-raw-final-s24/versions.txt` (04:35) | `== host ==` | no | yes | yes | **no** | no command, no UTC |
| `c12-raw-final-s24/results.tsv` (04:35) | header row `step start_utc end_utc exit` | no | no | no | per-row timestamps | no commands/versions/host |
| `c12-raw-final-s24/chain.log` (04:35) | compiler/test output | no | no | no | no (chain_meta has times) | supporting raw output only |

**Finding:** the evidence **set collectively covers** the fields (commands and UTC in the loop /
07:47 `results.tsv`; versions in both `versions.txt`; host in the loop and 07:47 `versions.txt`; exits
in `results.tsv`), but **no individual file begins with all four fields**. The prior “collectively
satisfies the S3 header contract” is withdrawn: it is a coverage statement, not conformance.
Primary evidence (the loop; the two captures’ `results.tsv`/`versions.txt`) must be distinguished
from supporting raw files (per-step `.log`, `input-hashes.txt`, `native-provenance.txt`,
`chain.log`, `start/end_utc.txt`), which carry no header contract of their own.

### 2.3 The 07:46 working-directory / pytest inconsistency

- The loop states: “Working directory for cargo steps: `/home/node/work/memdio/memdio-rs`” (L4) and
  “COMMANDS (sequential, **from memdio-rs/**, all with the pinned 1.85.0 toolchain)” (L53).
- Its pytest command is:
  `MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`
  (L60).
- Under `memdio-rs/`, `tests/test_native_python_byte_parity.py` **does not exist**
  (`memdio-rs/tests/` holds `byte_parity.rs`, `codec_roundtrip.rs`, `dsp_parity_and_ecc.rs`,
  `dsp_roundtrip.rs`, `gen_parity_goldens.py`, `parity_goldens.rs`). The test file exists at the
  **repository root**: `tests/test_native_python_byte_parity.py` (17,529 B).
- The 07:47 capture records the root-relative form
  `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`
  with `pwd=/home/node/work/memdio` in `versions.txt` — i.e. it ran from the repo root, not
  `memdio-rs/`.

So the 07:46 loop’s “from memdio-rs/” statement cannot hold for its pytest step as written: either
the step changed directory to the repo root without recording it, or the command as documented would
not resolve. Both the fix2 `pytest-native-parity.log` and the toolchain-fix `pytest_native.log` show
`11 passed` — therefore the discrepancy is a **documentation/provenance inconsistency, not evidence
of a test failure**; no failure is inferred.

**Consequence for replayability:** the exact cwd and argv for the 07:46 pytest step are not
contemporaneously recorded. Until reliable provenance exists (a log capturing `pwd` and the exact
argv per step) or the evidence is corrected, the claim that a reader can “re-run it bit-for-bit” from
the loop cannot be made. What is supportable now: the seven recorded per-step exits are 0, the
`pytest` log records 11 passed, and the loop verdict is PASS — for the recorded inputs.

### 2.4 Corrected statement

- **Versions:** recorded 1.85.0 set (rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85,
  machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0) in the loop header and both 07:46/07:47
  `versions.txt`; live probes match. The 04:35 `versions.txt` records 1.100.1 (pre-fix).
- **Exits:** all recorded exits are 0 — seven per-step rows (07:46), six rows (07:47), five steps +
  `chain_all_five` + `chain exit=0` (04:35). The 1.85.0 captures have no separate chain-exit record.
- **Header contract:** collectively covered, individually not met; the loop is not a literal S3
  header-conformant file (fields are not at the beginning), and raw logs carry no header.
- **Replay:** exact bit-for-bit replay is **not** claimed; the 07:46 working-directory statement is
  inconsistent with its root-relative pytest path, and no contemporaneous cwd/argv record exists.
- **Scope:** recorded historical runs at HEAD `64fae9b` with the 12 listed hashes; all 12 hashes
  still match at 08:39Z, but no new run was executed.

---

## 3. Corrected summary block (replaces the fix’s §5)

```
P5-C12-EVIDENCE-HEADER-CHECK (s24 FIX 2)

Evidence inspected (exact paths):
  - phase5-results/c12-rust-verification-loop.txt (107 lines, C12-VERDICT=PASS;
    raw dir named at L99-100: c12-raw-final-s24-fix2/)
  - phase5-results/c12-raw-final-s24-fix2/{results.tsv,versions.txt,
    input-hashes.txt,native-provenance.txt,start_utc.txt,end_utc.txt,
    fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log
  - phase5-results/c12-raw-final-s24-toolchain-fix/{results.tsv,versions.txt,
    maturin-build.log,maturin-build.rc,native-provenance.txt,...}  (separate 07:47 run)
  - phase5-results/c12-raw-final-s24/{results.tsv,versions.txt,chain.log,
    chain_meta.txt}                                                (04:35 pre-fix run)

Runs:
  - 07:46 loop + fix2 raw dir: 7 steps (fmt/clippy/test/machete/deny/maturin/pytest),
    07:46:04-07:46:11Z, each recorded exit 0. No chain.log, no chain-exit record.
  - 07:47 toolchain-fix: separate later capture, 6 steps with command column,
    07:47:44-07:47:48Z, each 0; maturin rebuild rc=0; cwd=/home/node/work/memdio.
    No chain.log, no chain-exit record.
  - 04:35 pre-fix: 5 steps + chain_all_five, chain exit=0, chain.log present.

Toolchain: VERIFIED for the 1.85.0 set in loop and both 07:46/07:47 versions.txt;
          04:35 records floating stable=1.100.1 (different toolchain, explained).
Exits: every recorded exit is 0; only 04:35 has an independent chain exit.
S3 header: NOT per-file conformant. The loop contains command/version/host/UTC but not
          at the beginning; versions.txt files carry versions (and host/UTC only in the
          07:47 one); results.tsv carries exits (commands only in the 07:47 file);
          raw logs and chain.log carry no header. Collective coverage only.
Replay: not claimed bit-for-bit. The loop says commands ran "from memdio-rs/" but its
          pytest path tests/test_native_python_byte_parity.py exists only at repo
          root; the 07:47 capture records pwd=/home/node/work/memdio. Logs show
          11 passed, so this is a provenance inconsistency, not a test failure.
Scope: recorded historical runs at HEAD 64fae9b with the listed input hashes; all 12
          still match at 08:39Z, but no run was executed in this audit.
Read-only: version readouts only; no build, no benchmark, no Git mutation.
```

---

## 4. Preserved verified facts

- Both `versions.txt` files and their distinct toolchains match the prior report and the current
  read-only `--version` probes (07:47/fix2 = 1.85.0; 04:35 = 1.100.1); the pin is
  `memdio-rs/rust-toolchain.toml` `channel = "1.85.0"`.
- The 04:35, 07:46 and 07:47 recorded exits are zero (individual rows; plus the 04:35
  `chain_all_five` / `chain exit=0`).
- The 07:46 loop’s raw `results.tsv` matches the loop row for row.
- The self-reference was removed in the prior fix; this fix does not reintroduce it.
- `cargo deny check` exits 0 with three non-fatal license-not-encountered warnings
  (0BSD/Unlicense/Zlib), disclosed.

---

## 5. Change map and limitations

| Review change | Addressed |
|---|---|
| RC1 citations + separate runs + no `chain.log` in both + individual vs chain exit + historical scope | §1.1–§1.4, §3 |
| RC2 S3 per-file contract + actual headers + primary vs supporting + 07:46 cwd/pytest inconsistency + no inferred failure + provenance requirement | §2.1–§2.4, §3 |

**Limitations:** this audit read recorded files and ran `--version` readouts only; it did not re-run
the criterion-12 chain, rebuild, or benchmark. Exit/version statements are about the recorded
evidence, not a fresh build. The 07:46 pytest cwd remains unrecoverable from the current evidence and
is flagged for correction or contemporaneous re-capture before any bit-for-bit replay claim.

*Read-only fix 2 of the C12 evidence-header check; historical scope and provenance limits stated.*
